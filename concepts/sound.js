/* Light or dark? shared sound kit for the concept pages and the homepages.
   Web Audio only, no files. Music is set up on load and sounds as soon as the browser allows: at once if it already permits sound, otherwise on the first real tap or key anywhere. A visitor's mute is remembered (localStorage lod-mute).
   LODSound.button({start, mute})  draws the small play / mute control (top right).
   LODSound.kit()                  makes the AudioContext (call inside start) and returns synth helpers.
   LODSound.state()                test hook: {on, muted, ctx, rms}. */
window.LODSound = (() => {
  let A = null, master, bus, wet, rv, comp, an, NB, muted = false, on = false, btn, userMute = null;
  const mtof = n => 440 * Math.pow(2, (n - 69) / 12);

  // iOS: play through the silent switch, and wake the audio session with a silent <audio>
  const unlockIOS = () => {
    try { navigator.audioSession && (navigator.audioSession.type = 'playback') } catch (e) {}
    try {
      const n = 800, b = new ArrayBuffer(44 + n), v = new DataView(b), s = (o, t) => [...t].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0)));
      s(0, 'RIFF'); v.setUint32(4, 36 + n, true); s(8, 'WAVEfmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
      v.setUint32(24, 8000, true); v.setUint32(28, 8000, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true); s(36, 'data'); v.setUint32(40, n, true);
      for (let i = 0; i < n; i++) v.setUint8(44 + i, 128);
      const el = new Audio(URL.createObjectURL(new Blob([b], { type: 'audio/wav' }))); el.playsInline = true; el.play().catch(() => {});
    } catch (e) {}
  };

  const verbBuf = (ctx, secs, decay) => {
    const len = Math.floor(ctx.sampleRate * secs), b = ctx.createBuffer(2, len, ctx.sampleRate);
    for (let ch = 0; ch < 2; ch++) { const d = b.getChannelData(ch); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, decay) }
    return b;
  };
  const noiseBuf = ctx => { const b = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; return b };

  // helpers bound to any context (live, or an OfflineAudioContext for pre-rendered loops)
  const helpers = (ctx, noise) => {
    const g = v => { const n = ctx.createGain(); n.gain.value = v; return n };
    const filt = (type, f, q) => { const n = ctx.createBiquadFilter(); n.type = type; n.frequency.value = f; if (q) n.Q.value = q; return n };
    const shaper = curve => { const n = ctx.createWaveShaper(); n.curve = curve; n.oversample = '2x'; return n };
    const distCurve = k => { const c = new Float32Array(1024); for (let i = 0; i < 1024; i++) { const x = i / 512 - 1; c[i] = (1 + k) * x / (1 + k * Math.abs(x)) } return c };
    const crushCurve = steps => { const c = new Float32Array(1024); for (let i = 0; i < 1024; i++) { const x = i / 512 - 1; c[i] = Math.round(x * steps) / steps } return c };
    return {
      ctx, mtof, g, filt,
      dist: k => shaper(distCurve(k)), distCurve, crush: s => shaper(crushCurve(s)), crushCurve,
      // one enveloped oscillator note
      tone(t, o) {
        const { f, type = 'triangle', dur = .4, gain = .1, dest, cut = 9000, att = .006, det = 0 } = o;
        const os = ctx.createOscillator(), v = ctx.createGain(), fl = filt('lowpass', cut);
        os.type = type; os.frequency.value = f; os.detune.value = det;
        v.gain.setValueAtTime(0, t); v.gain.linearRampToValueAtTime(gain, t + att); v.gain.exponentialRampToValueAtTime(.0001, t + dur);
        os.connect(fl); fl.connect(v); v.connect(dest); os.start(t); os.stop(t + dur + .05);
      },
      // soft bell: sine plus a quiet inharmonic partial
      bell(t, f, gain, dest, dur = 2.4) {
        [[1, 1], [2.76, .25], [5.4, .08]].forEach(([m, a]) => this.tone(t, { f: f * m, type: 'sine', dur: dur / m ** .5, gain: gain * a, dest, att: .003 }));
      },
      kick(t, gain, dest, f0 = 120, f1 = 40, dec = .45) {
        const os = ctx.createOscillator(), v = ctx.createGain();
        os.frequency.setValueAtTime(f0, t); os.frequency.exponentialRampToValueAtTime(f1, t + dec * .7);
        v.gain.setValueAtTime(gain, t); v.gain.exponentialRampToValueAtTime(.0001, t + dec);
        os.connect(v); v.connect(dest); os.start(t); os.stop(t + dec + .05);
      },
      hiss(t, gain, dest, { type = 'highpass', f = 7000, dec = .06, q = 0 } = {}) {
        const n = ctx.createBufferSource(), fl = filt(type, f, q), v = ctx.createGain();
        n.buffer = noise; n.playbackRate.value = .8 + Math.random() * .4;
        v.gain.setValueAtTime(gain, t); v.gain.exponentialRampToValueAtTime(.0001, t + dec);
        n.connect(fl); fl.connect(v); v.connect(dest); n.start(t, Math.random() * .5); n.stop(t + dec + .05);
      },
      snare(t, gain, dest, dec = .18) {
        this.hiss(t, gain, dest, { type: 'bandpass', f: 1800, dec, q: .7 });
        this.tone(t, { f: 190, type: 'triangle', dur: .1, gain: gain * .6, dest });
      },
      // sustained chord; returns {set(notes), gain, stop()}
      pad(notes, type, gain, dest, detune = 8) {
        const out = g(gain); out.connect(dest);
        let oscs = notes.map(n => { const o = ctx.createOscillator(); o.type = type; o.frequency.value = mtof(n); o.detune.value = detune * (Math.random() - .5) * 2; o.connect(out); o.start(); return o });
        return {
          gain: out.gain,
          set(ns, t, glide = .4) { ns.forEach((n, i) => oscs[i] && oscs[i].frequency.setTargetAtTime(mtof(n), t, glide)) },
          stop(t) { oscs.forEach(o => o.stop(t)) }
        };
      }
    };
  };

  const kit = () => {
    if (A) return K;
    unlockIOS();
    A = new (window.AudioContext || window.webkitAudioContext)();
    A.resume && A.resume();
    NB = noiseBuf(A);
    master = A.createGain(); master.gain.value = 0;
    comp = A.createDynamicsCompressor(); comp.threshold.value = -16; comp.ratio.value = 4; comp.attack.value = .004; comp.release.value = .2;
    an = A.createAnalyser(); an.fftSize = 1024;
    master.connect(comp); comp.connect(an); an.connect(A.destination);
    bus = A.createGain(); bus.connect(master);
    rv = A.createConvolver(); rv.buffer = verbBuf(A, 3.2, 2.6); wet = A.createGain(); wet.gain.value = .5; rv.connect(wet); wet.connect(master);
    master.gain.setTargetAtTime(.85, A.currentTime, .15);
    K = Object.assign(helpers(A, NB), {
      A, out: bus, verb: rv, wet, noise: NB,
      send(node, amt) { const s = A.createGain(); s.gain.value = amt; node.connect(s); s.connect(rv); return s },
      // lookahead scheduler; stepDur() can change every step (tempo follows the page)
      seq(stepDur, onStep) {
        let next = A.currentTime + .06, i = 0;
        const run = () => { while (next < A.currentTime + .12) { onStep(next, i); next += stepDur(i); i++ } };
        run(); return setInterval(run, 25);
      },
      offline: (secs, ch = 2) => { const o = new OfflineAudioContext(ch, Math.ceil(44100 * secs), 44100); return Object.assign(helpers(o, noiseBuf(o)), { out: o.destination }) }
    });
    document.addEventListener('visibilitychange', () => { if (!A) return; document.hidden ? A.suspend() : A.resume() });
    return K;
  };
  let K = null;

  const ICON = {
    play: '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z" fill="currentColor"/></svg>',
    on: '<svg viewBox="0 0 12 12" aria-hidden="true"><g fill="currentColor"><rect class="b1" x="1" y="4" width="2" height="7" rx="1"/><rect class="b2" x="5" y="1" width="2" height="10" rx="1"/><rect class="b3" x="9" y="5" width="2" height="6" rx="1"/></g></svg>',
    off: '<svg viewBox="0 0 12 12" aria-hidden="true"><g fill="currentColor"><rect x="1" y="9" width="2" height="2" rx="1"/><rect x="5" y="9" width="2" height="2" rx="1"/><rect x="9" y="9" width="2" height="2" rx="1"/></g></svg>'
  };
  const css = `.snd{position:fixed;z-index:20;top:max(14px,env(safe-area-inset-top));right:max(14px,env(safe-area-inset-right));min-height:44px;display:flex;align-items:center;gap:8px;
padding:0 15px 0 13px;border:1.5px solid currentColor;border-radius:99px;background:transparent;color:#fff;mix-blend-mode:difference;cursor:pointer;
font:500 11px/1 'DM Mono',ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
.snd svg{width:12px;height:12px;flex:none}.snd:focus-visible{outline:2px solid #fff;outline-offset:3px}
.snd.idle::after{content:'';position:absolute;inset:-1.5px;border-radius:inherit;border:1.5px solid currentColor;animation:sndp 2.2s ease-out infinite;pointer-events:none}
@keyframes sndp{from{opacity:.7;transform:scale(1)}to{opacity:0;transform:scale(1.35)}}
.snd.on rect{transform-box:fill-box;transform-origin:bottom;animation:sndb .9s ease-in-out infinite alternate}.snd.on .b2{animation-delay:-.3s}.snd.on .b3{animation-delay:-.6s}
@keyframes sndb{from{transform:scaleY(.35)}to{transform:scaleY(1)}}
.snd .w{display:inline}@media (max-width:600px){.snd .long{display:none}}
@media (prefers-reduced-motion:reduce){.snd.idle::after,.snd.on rect{animation:none!important}}`;

  const paint = s => {
    if (!btn) return;
    btn.className = 'snd ' + s;
    const lab = { idle: ['Play<span class="long"> sound</span>', 'Play music'], on: ['Mute', 'Mute music'], off: ['Unmute', 'Unmute music'] }[s];
    btn.innerHTML = ICON[s === 'idle' ? 'play' : s] + '<span class="w">' + lab[0] + '</span>';
    btn.setAttribute('aria-label', lab[1]); btn.title = lab[1];
    btn.setAttribute('aria-pressed', s === 'off' ? 'true' : 'false');
  };
  const setMute = m => {
    muted = m;
    if (userMute) userMute(m);
    else if (master) master.gain.setTargetAtTime(m ? 0 : .85, A.currentTime, .06);
    paint(m ? 'off' : 'on');
  };

  const button = ({ start, mute } = {}) => {
    userMute = mute || null;
    const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    btn = document.createElement('button'); btn.type = 'button'; paint('idle');
    // keep presses from reaching the page's own click / drag handlers (they navigate)
    ['pointerdown', 'pointerup', 'touchstart', 'mousedown'].forEach(t => btn.addEventListener(t, e => e.stopPropagation(), { passive: true }));
    const go = () => { if (on) return; on = true; try { start && start() } catch (err) { console.error(err) } if (A && A.state !== 'running') A.resume() };
    btn.addEventListener('click', e => {
      e.preventDefault(); e.stopPropagation();
      if (!on || waiting) { go(); waiting = false; paint('on'); store(false); return }
      if (A && A.state === 'suspended' && !document.hidden) A.resume();
      setMute(!muted); store(muted);
    });
    document.body.appendChild(btn);
    // Autoplay: browsers only let sound start after a real tap, click or key press, and a script cannot fake one.
    // So the music is set up straight away; if the browser already allows sound (a returning visitor in Chrome)
    // it plays at once, otherwise the first real tap or key anywhere on the page starts it. Visitors who muted stay muted.
    let waiting = false;
    const store = m => { try { localStorage.setItem('lod-mute', m ? '1' : '0') } catch (e) {} };
    let pref = null; try { pref = localStorage.getItem('lod-mute') } catch (e) {}
    if (pref !== '1' && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      go();
      if (A && A.state === 'running') paint('on');
      else {
        waiting = true;
        const wake = () => {
          ['pointerdown', 'keydown', 'touchend'].forEach(t => document.removeEventListener(t, wake, true));
          if (!waiting) return; waiting = false; unlockIOS();
          if (A) A.resume(); paint('on');
        };
        ['pointerdown', 'keydown', 'touchend'].forEach(t => document.addEventListener(t, wake, true));
      }
    }
    return btn;
  };

  const state = () => {
    let rms = 0;
    if (an) { const d = new Float32Array(an.fftSize); an.getFloatTimeDomainData(d); for (const v of d) rms += v * v; rms = Math.sqrt(rms / d.length) }
    return { on, muted, ctx: A ? A.state : null, rms: +rms.toFixed(4) };
  };

  return { button, kit, state, mtof, get on() { return on }, get muted() { return muted } };
})();
