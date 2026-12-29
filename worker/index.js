// Light or dark? Static site plus two endpoints (see worker/schema.sql):
//   POST /e records a menu search or a pick; GET /api/similar?q= returns Deezer's similar artists, cached in D1;
//   GET /api/lastfm?u=&p= returns a Last.fm user's top 50 artists for /me/ (key in the LASTFM_KEY secret; usernames are never stored).
const KINDS = new Set(['search', 'pick']), VIA = new Set(['guide', 'style', 'similar']);
const cut = (v, n) => (typeof v === 'string' ? v.trim().slice(0, n) : null) || null;

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    // the map, fusion and chart pages started as concepts; keep their first addresses working
    const moved = /^\/concepts\/(map|fusion|chart)\/?$/.exec(url.pathname);
    if (moved) return Response.redirect(url.origin + '/' + moved[1] + '/' + url.search, 301);
    // the guitar, drums, voice and bass pages moved out of concepts on 29 Dec; ?who= and photos come along
    const inst = /^\/concepts\/((?:guitar|drums|singers|bass)(?:\/.*)?|players\.(?:js|css))$/.exec(url.pathname);
    if (inst) return Response.redirect(url.origin + '/' + inst[1] + (/[./]/.test(inst[1]) ? '' : '/') + url.search, 301);
    // the menu's trial versions (29 Dec); the last one became the menu
    if (/^\/concepts\/menu(-2)?(\/|$)/.test(url.pathname)) return Response.redirect(url.origin + '/menu/', 301);
    if (/^\/concepts\/spectrum\/?$/.test(url.pathname)) return Response.redirect(url.origin + '/scale/', 301);
    if (url.pathname === '/api/similar') return similar(url, env);
    if (url.pathname === '/api/lastfm') return lastfm(url, env, ctx);
    if (url.pathname !== '/e') return env.ASSETS.fetch(req);
    if (req.method !== 'POST') return new Response(null, { status: 405 });
    try {
      const b = JSON.parse((await req.text()).slice(0, 2000));
      if (!KINDS.has(b.k)) return new Response(null, { status: 400 });
      await env.DB.prepare('INSERT INTO events (ts,sid,kind,q,artist,guide,style,via,n,dev,country) VALUES (?,?,?,?,?,?,?,?,?,?,?)')
        .bind(Math.floor(Date.now() / 1000), cut(b.sid, 16), b.k, cut(b.q, 80)?.toLowerCase() ?? null, cut(b.a, 80),
          cut(b.g, 24), cut(b.s, 60), VIA.has(b.v) ? b.v : null, Number.isFinite(b.n) ? Math.min(99, b.n | 0) : null,
          b.d === 'phone' ? 'phone' : 'desktop', cut(req.cf?.country, 2))
        .run();
    } catch (e) { return new Response(null, { status: 400 }); }
    return new Response(null, { status: 204 });
  },
};

const DAY = 86400, FRESH = 60 * DAY, MISS = 7 * DAY;
const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: {
  'content-type': 'application/json', 'cache-control': s === 200 ? 'public, max-age=86400' : 'no-store' } });
const dz = async path => {
  const r = await fetch('https://api.deezer.com/' + path, { headers: { 'user-agent': 'lightordark.co.uk' } });
  const d = await r.json();
  if (!r.ok || d.error) throw new Error('deezer ' + (d.error?.code ?? r.status));
  return d;
};

async function similar(url, env) {
  const q = (url.searchParams.get('q') || '').trim().toLowerCase().replace(/\s+/g, ' ').slice(0, 80);
  if (!q) return json({ error: 'q' }, 400);
  const now = Math.floor(Date.now() / 1000);
  const row = await env.DB.prepare('SELECT id,name,rel,radio,ts FROM similar WHERE q=?').bind(q).first().catch(() => null);
  if (row && now - row.ts < (row.id ? FRESH : MISS)) {
    await env.DB.prepare('UPDATE similar SET hits=hits+1 WHERE q=?').bind(q).run().catch(() => {});
    return json({ id: row.id, name: row.name, rel: JSON.parse(row.rel || '[]'), radio: JSON.parse(row.radio || '[]'), cached: true });
  }
  let out;
  try {
    const ar = (await dz('search/artist?limit=1&q=' + encodeURIComponent(q))).data?.[0];
    if (!ar) out = { id: null, name: null, rel: [], radio: [] };
    else {
      const [rel, rd] = await Promise.all([dz('artist/' + ar.id + '/related?limit=30'), dz('artist/' + ar.id + '/radio?limit=60')]);
      const self = ar.name.toLowerCase(), c = new Map();
      (rd.data || []).forEach(t => { const n = t.artist?.name; if (n && n.toLowerCase() !== self) c.set(n, (c.get(n) || 0) + 1); });
      out = { id: ar.id, name: ar.name, rel: (rel.data || []).map(x => x.name), radio: [...c].sort((a, b) => b[1] - a[1]).map(e => e[0]) };
    }
  } catch (e) {
    // Deezer down or over quota: serve a stale copy if there is one, otherwise let the page ask Deezer itself
    if (row) return json({ id: row.id, name: row.name, rel: JSON.parse(row.rel || '[]'), radio: JSON.parse(row.radio || '[]'), cached: true, stale: true });
    return json({ error: 'upstream' }, 502);
  }
  await env.DB.prepare('INSERT INTO similar (q,id,name,rel,radio,ts,hits) VALUES (?,?,?,?,?,?,1) ON CONFLICT(q) DO UPDATE SET id=excluded.id,name=excluded.name,rel=excluded.rel,radio=excluded.radio,ts=excluded.ts,hits=hits+1')
    .bind(q, out.id, out.name, JSON.stringify(out.rel), JSON.stringify(out.radio), now).run().catch(() => {});
  return json({ ...out, cached: false });
}

const PERIODS = new Set(['7day', '1month', '3month', '6month', '12month', 'overall']);
async function lastfm(url, env, ctx) {
  const u = (url.searchParams.get('u') || '').trim(), p = url.searchParams.get('p') || '6month';
  if (!/^[A-Za-z][\w-]{1,14}$/.test(u) || !PERIODS.has(p)) return json({ error: 'bad' }, 400);
  if (!env.LASTFM_KEY) return json({ error: 'nokey' }, 503);
  // an hour's cache at the edge, keyed without the API key
  const key = new Request(url.origin + '/api/lastfm?u=' + u.toLowerCase() + '&p=' + p), cache = caches.default;
  const hit = await cache.match(key);
  if (hit) return hit;
  const r = await fetch('https://ws.audioscrobbler.com/2.0/?method=user.gettopartists&format=json&limit=50&user=' + encodeURIComponent(u)
    + '&period=' + p + '&api_key=' + env.LASTFM_KEY, { headers: { 'user-agent': 'lightordark.co.uk' } });
  const d = await r.json().catch(() => ({}));
  if (d.error === 6) return json({ error: 'nouser' }, 404);
  if (d.error === 17) return json({ error: 'private' }, 403);
  if (!d.topartists) return json({ error: 'upstream' }, 502);
  const res = json({ user: d.topartists['@attr']?.user || u, period: p,
    artists: (d.topartists.artist || []).map(a => ({ name: a.name, plays: +a.playcount || 0 })) });
  res.headers.set('cache-control', 'public, max-age=3600');
  ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}
