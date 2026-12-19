// Light or dark? Static site plus one endpoint: POST /e records a menu search or a pick (see worker/schema.sql).
const KINDS = new Set(['search', 'pick']), VIA = new Set(['guide', 'style', 'similar']);
const cut = (v, n) => (typeof v === 'string' ? v.trim().slice(0, n) : null) || null;

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    // the map, fusion and chart pages started as concepts; keep their first addresses working
    const moved = /^\/concepts\/(map|fusion|chart)\/?$/.exec(url.pathname);
    if (moved) return Response.redirect(url.origin + '/' + moved[1] + '/' + url.search, 301);
    if (/^\/concepts\/spectrum\/?$/.test(url.pathname)) return Response.redirect(url.origin + '/scale/', 301);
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
