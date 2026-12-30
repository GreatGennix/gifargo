// API: nyala api digambar langsung di <canvas class="api" data-t="tingkat warna" data-k="besar nyala 0 sampai 1">.
const NYALA = (() => {
  const ST = new WeakMap(), {sin, cos, PI, min, max, pow, sqrt} = Math, tenang = matchMedia('(prefers-reduced-motion:reduce)'); let daftar = [], jalan = 0, lalu = 0;
  const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16)), campur = (a, b, t) => a.map((x, i) => x + (b[i] - x) * t), css = (c, a = 1) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
  const PAL = API.map((a) => a.w.map(rgb)), lebar = (h) => h < .3 ? sqrt(max(0, 1 - (1 - h / .3) ** 2)) : pow(1 - (h - .3) / .7, 1.12) * (1 + .42 * (h - .3) / .7);
  function lidah(x, cx, dasar, w, T, t, f) { // satu lidah api: tetes air yang ujungnya melambai
    const n = 17, P = []; for (let s = -1; s < 2; s += 2) for (let k = 0; k <= n; k++) { const h = pow(s < 0 ? k / n : 1 - k / n, 1.55), g = w * (.40 * pow(h, 1.45) * sin(h * 5 - t * 4.3 + f) + .15 * h * sin(h * 9.5 - t * 7.4 + f * 2.3)); P.push([cx + g + s * w * lebar(h) * (1 + .10 * h * sin(h * 9 - t * 8 + s * 1.7 + f)), dasar - h * T]); }
    x.beginPath(); x.moveTo((P[0][0] + P[P.length - 1][0]) / 2, dasar); for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; x.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); } x.closePath();
  }
  function lukis(c, s, t) {
    const d = min(2, devicePixelRatio || 1), W = c.clientWidth, H = c.clientHeight; if (!W) return; if (c.width !== (W * d | 0)) { c.width = W * d; c.height = H * d; } const x = c.getContext('2d'); x.setTransform(d, 0, 0, d, 0, 0); x.clearRect(0, 0, W, H);
    let p = s.p; if (s.t === 12) { const q = (t * .35) % 12, i = q | 0; p = p.map((z, l) => l === 3 ? z : campur(PAL[(i + l * 3) % 11][l], PAL[(i + 1 + l * 3) % 11][l], q - i)); }
    const k = s.k, dasar = H * .93, T = H * .86 * (.16 + .84 * k) * (1 + .025 * sin(t * 6)), w = W * .30 * (.42 + .58 * k), cx = W / 2, besar = H > 110;
    const g = x.createRadialGradient(cx, H * .62, 0, cx, H * .62, W * .52); g.addColorStop(0, css(p[1], .42 * (.35 + k * .65))); g.addColorStop(1, css(p[0], 0)); x.fillStyle = g; x.fillRect(0, 0, W, H);
    if (k > .3) for (const z of [-1, 1]) { lidah(x, cx + z * w * .60, dasar - H * .012, w * .46, T * (.54 + .06 * sin(t * 5 + z)), t * 1.1 + z, 2 + z * 1.4); x.fillStyle = css(p[0], .9); x.fill(); }
    [[1, 1, 0], [.76, .74, 1], [.52, .50, 2], [.29, .29, 3]].forEach(([a, b, l]) => { lidah(x, cx, dasar - l * H * .008, w * a, T * b, t + l * .35, l * .8); const q = x.createLinearGradient(0, dasar, 0, dasar - T * b); q.addColorStop(0, css(campur(p[l], p[min(3, l + 1)], .55))); q.addColorStop(1, css(p[l])); x.fillStyle = q; x.fill(); });
    const n = besar ? 16 : 5; for (let i = 0; i < n; i++) { const r = (i * .618) % 1, f = (r + t * (.28 + .22 * ((i * .37) % 1))) % 1, X = cx + sin(i * 9.1) * w * (.9 - f * .4) + sin(t * 3 + i) * W * .02, Y = dasar - T * .3 - f * T * 1.0, z = (besar ? 3 : 1.5) * (1 - f) * k; if (z > .25 && Y > 2) { x.fillStyle = css(p[2 + i % 2], (1 - f) * .9); x.beginPath(); x.arc(X, Y, z, 0, 7); x.fill(); } }
  }
  function putar(ts) {
    jalan = 0; const t = ts / 1000, dt = min(.05, t - lalu); lalu = t; if (!document.hidden) daftar.forEach((c) => {
      if (!c.isConnected) return; let s = ST.get(c); const T = min(12, max(0, +c.dataset.t || 0)), K = +(c.dataset.k ?? 1); if (!s) { s = {t: T, p: PAL[T].map((z) => [...z]), k: c.dataset.k0 !== undefined ? +c.dataset.k0 : K, v: 0}; ST.set(c, s); }
      s.t = T; s.p = s.p.map((z, i) => campur(z, PAL[T][i], min(1, dt * 4))); s.v += ((K - s.k) * 46 - s.v * 7.5) * dt; s.k = max(.02, s.k + s.v * dt); const b = c.getBoundingClientRect(); if (b.bottom < -20 || b.top > innerHeight + 20 || (tenang.matches && s.sudah === T + '|' + K + b.width)) return; s.sudah = T + '|' + K + b.width; if (tenang.matches) { s.k = K; s.p = PAL[T]; } lukis(c, s, tenang.matches ? 1.3 : t);
    }); if (daftar.length) jalan = requestAnimationFrame(putar);
  }
  return {cari: () => { daftar = [...document.querySelectorAll('canvas.api')]; if (daftar.length && !jalan) jalan = requestAnimationFrame(putar); }};
})();
