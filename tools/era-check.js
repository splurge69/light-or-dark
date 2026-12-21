// Era axis check: run in a page served from the site root. Loads every guide in an iframe
// at desktop (era axis) and phone width and reports tick-label spacing, dot crowding and phone height.
window.eraCheck = async (names) => {
  const one = (name, w, h) => new Promise(res => {
    const f = document.createElement('iframe'); f.style.cssText = `width:${w}px;height:${h}px;position:fixed;left:-9999px;top:0`;
    f.src = `/${name}/?axis=era`; document.body.append(f);
    f.onload = () => {
      const d = f.contentDocument, s = d.createElement('style'); s.textContent = '*{transition:none!important;animation:none!important}'; d.head.append(s);
      try { f.contentWindow.localStorage.setItem('axis2', 'era') } catch (e) {}
      setTimeout(() => {
        const r = { };
        if (w > 800) {
          const labs = [...d.querySelectorAll('#grid .ab')].filter(e => /top:752px/.test(e.getAttribute('style'))).map(e => e.getBoundingClientRect()).sort((a, b) => a.left - b.left);
          let gap = 1e9; for (let i = 1; i < labs.length; i++) gap = Math.min(gap, labs[i].left - labs[i - 1].right);
          const dots = [...d.querySelectorAll('#pts .g .dot')].map(e => { const b = e.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2] });
          const xs = dots.map(p => p[0]).sort((a, b) => a - b), x0 = xs[0], x1 = xs[xs.length - 1];
          // share of the plot width holding the middle half of the dots: low = bunched up
          const q = (p) => xs[Math.floor(p * (xs.length - 1))];
          let close = 0; for (let i = 0; i < dots.length; i++) for (let j = i + 1; j < dots.length; j++) if (Math.hypot(dots[i][0] - dots[j][0], dots[i][1] - dots[j][1]) < 14) close++;
          const gold = [...d.querySelectorAll('#grid .ab')].filter(e => /background:rgba\(194/.test(e.getAttribute('style'))).map(e => Math.round(e.getBoundingClientRect().width));
          Object.assign(r, { ticks: labs.length, tickGap: Math.round(gap), mid: +((q(.75) - q(.25)) / (x1 - x0)).toFixed(2), close, gold: Math.min(...gold, 999), labels: labs.map(() => 0).length && [...d.querySelectorAll('#grid .ab')].filter(e => /top:752px/.test(e.getAttribute('style'))).map(e => e.textContent).join(' ') });
        } else {
          const mt = [...d.querySelectorAll('#mplot .mt')].map(e => e.getBoundingClientRect()).sort((a, b) => a.top - b.top);
          let gap = 1e9; for (let i = 1; i < mt.length; i++) gap = Math.min(gap, mt[i].top - mt[i - 1].bottom);
          const gs = [...d.querySelectorAll('#mplot .g')].map(g => [+(g.querySelector('.rg') || {}).textContent, parseFloat(g.style.top)]).sort((a, b) => a[1] - b[1]);
          let bad = 0; for (let i = 1; i < gs.length; i++) if (gs[i][0] < gs[i - 1][0]) bad++;
          const pl = d.querySelector('#mplot');
          Object.assign(r, { h: pl ? pl.offsetHeight : 0, ticks: mt.length, tickGap: Math.round(gap), bad });
        }
        f.remove(); res(r);
      }, 900);
    };
  });
  const out = {};
  for (const n of names) out[n] = { desk: await one(n, 1440, 950), phone: await one(n, 375, 812) };
  return out;
};
