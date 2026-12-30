// SUARA: bunyi kecil dibuat langsung oleh browser, musik lofi dari GNFX, dan sapaan pagi.

const BUNYI = (() => {
  let c = null, g = null; const siap = () => { try { if (!c) { c = new AudioContext(); g = c.createGain(); g.gain.value = .5; const k = c.createDynamicsCompressor(); g.connect(k).connect(c.destination); } if (c.state === 'suspended') c.resume(); return S.profil.efek !== false; } catch { return false; } };
  // petikan lembut: nada dasar, oktaf di atasnya, lalu hilang pelan
  const petik = (f, t = 0, lama = .9, kuat = .16) => { const a = c.currentTime + t; [[1, 1], [2, .28], [3, .07]].forEach(([m, v]) => { const o = c.createOscillator(), q = c.createGain(); o.type = 'sine'; o.frequency.value = f * m; q.gain.setValueAtTime(.0001, a); q.gain.exponentialRampToValueAtTime(kuat * v, a + .008); q.gain.exponentialRampToValueAtTime(.0001, a + lama / m); o.connect(q).connect(g); o.start(a); o.stop(a + lama + .05); }); };
  const tetes = (f, t = 0) => { const a = c.currentTime + t, o = c.createOscillator(), q = c.createGain(); o.frequency.setValueAtTime(f, a); o.frequency.exponentialRampToValueAtTime(f * 1.9, a + .09); q.gain.setValueAtTime(.0001, a); q.gain.exponentialRampToValueAtTime(.2, a + .01); q.gain.exponentialRampToValueAtTime(.0001, a + .16); o.connect(q).connect(g); o.start(a); o.stop(a + .2); };
  // jeli: nada yang tertekan, memantul naik, lalu bergoyang. Tiap kotak punya nadanya sendiri
  const jeli = (f, on, t = 0) => { const a = c.currentTime + t, o = c.createOscillator(), o2 = c.createOscillator(), q = c.createGain(), lp = c.createBiquadFilter(), l = c.createOscillator(), lg = c.createGain(); o.type = 'sine'; o2.type = 'triangle'; const F = on ? [[0, f * .95], [.035, f * .56], [.12, f * 1.22], [.21, f * .97], [.34, f]] : [[0, f * .9], [.05, f * 1.05], [.20, f * .46]]; [[o, 1], [o2, .5]].forEach(([z, m]) => { z.frequency.setValueAtTime(F[0][1] * m, a); F.slice(1).forEach(([s, h]) => z.frequency.exponentialRampToValueAtTime(h * m, a + s)); z.connect(q); z.start(a); z.stop(a + .6); }); l.frequency.value = 17; lg.gain.setValueAtTime(f * .07, a + .1); lg.gain.exponentialRampToValueAtTime(.5, a + .5); l.connect(lg).connect(o.frequency); l.start(a + .1); l.stop(a + .6); lp.type = 'lowpass'; lp.Q.value = 5; lp.frequency.setValueAtTime(420, a); lp.frequency.exponentialRampToValueAtTime(on ? 3400 : 700, a + .11); lp.frequency.exponentialRampToValueAtTime(600, a + .5); q.gain.setValueAtTime(.0001, a); q.gain.exponentialRampToValueAtTime(on ? .34 : .2, a + .012); q.gain.exponentialRampToValueAtTime(on ? .15 : .03, a + .13); q.gain.exponentialRampToValueAtTime(.0001, a + (on ? .52 : .26)); q.connect(lp).connect(g); };
  let ds = null; const desir = (f1, f2, lama, kuat, t = 0, q = .8) => { if (!ds) { ds = c.createBuffer(1, c.sampleRate, c.sampleRate); const d = ds.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } const a = c.currentTime + t, s = c.createBufferSource(), b = c.createBiquadFilter(), v = c.createGain(); s.buffer = ds; s.loop = true; b.type = 'bandpass'; b.Q.value = q; b.frequency.setValueAtTime(f1, a); b.frequency.exponentialRampToValueAtTime(f2, a + lama); v.gain.setValueAtTime(.0001, a); v.gain.exponentialRampToValueAtTime(kuat, a + lama * .3); v.gain.exponentialRampToValueAtTime(.0001, a + lama); s.connect(b).connect(v).connect(g); s.start(a); s.stop(a + lama + .05); };
  // satu bentuk bunyi serbaguna: titik nada, lama, goyangan, dan saringan
  const lentur = (P, {j = 'sine', kuat = .3, lama = .4, gy = 0, gl = 14, q = 1, lp = 4000, lp2 = 0, t = 0} = {}) => { const a = c.currentTime + t, o = c.createOscillator(), v = c.createGain(), f = c.createBiquadFilter(); o.type = j; o.frequency.setValueAtTime(P[0][1], a); P.slice(1).forEach(([s, h]) => o.frequency.exponentialRampToValueAtTime(h, a + s)); if (gy) { const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = gl; lg.gain.setValueAtTime(P[P.length - 1][1] * gy, a); lg.gain.exponentialRampToValueAtTime(.5, a + lama); l.connect(lg).connect(o.frequency); l.start(a); l.stop(a + lama); } f.type = 'lowpass'; f.Q.value = q; f.frequency.setValueAtTime(lp, a); if (lp2) f.frequency.exponentialRampToValueAtTime(lp2, a + lama * .7); v.gain.setValueAtTime(.0001, a); v.gain.exponentialRampToValueAtTime(kuat, a + .010); v.gain.exponentialRampToValueAtTime(kuat * .42, a + lama * .34); v.gain.exponentialRampToValueAtTime(.0001, a + lama); o.connect(f).connect(v).connect(g); o.start(a); o.stop(a + lama + .03); };
  // dua belas jeli, dua belas watak: bukan nada yang sama di tinggi berbeda
  const JELI = [
    () => jeli(262, true), // blup: tertekan lalu memantul
    () => { lentur([[0, 260], [.05, 980], [.09, 1250]], {lama: .13, kuat: .34}); lentur([[0, 520], [.05, 1500]], {lama: .10, kuat: .10, t: .10}); }, // pop gelembung
    () => { desir(320, 1500, .16, .30, 0, 2.2); lentur([[0, 150], [.10, 92], [.24, 128]], {lama: .34, kuat: .40}); }, // kecipak basah
    () => { tetes(440); tetes(587, .09); tetes(784, .17); }, // tiga gelembung naik
    () => { petik(329.6, 0, .55, .26); lentur([[0, 1318], [.06, 1290]], {lama: .09, kuat: .12}); lentur([[0, 340], [.12, 322], [.30, 330]], {lama: .5, kuat: .12, j: 'triangle'}); }, // marimba kenyal
    () => lentur([[0, 150], [.04, 330], [.5, 294]], {lama: .62, kuat: .32, gy: .20, gl: 21, j: 'triangle', lp: 2600}), // pegas
    () => { lentur([[0, 1400], [.03, 700], [.10, 1650]], {lama: .20, kuat: .20}); petik(523.3, .06, .7, .10); }, // tetes jatuh ke air
    () => lentur([[0, 196], [.10, 220], [.34, 196]], {j: 'sawtooth', lama: .40, kuat: .16, q: 13, lp: 260, lp2: 2500}), // karet yang ditarik
    () => { petik(880, 0, .8, .12); petik(1318.5, .05, .9, .09); lentur([[0, 220], [.06, 175], [.2, 220]], {lama: .28, kuat: .24}); }, // kaca lembut
    () => { lentur([[0, 700], [.018, 210]], {lama: .07, kuat: .42}); lentur([[0, 700], [.018, 280]], {lama: .07, kuat: .34, t: .085}); jeli(392, true, .15); }, // tok tok blup
    () => lentur([[0, 784], [.09, 262], [.20, 466], [.32, 392]], {lama: .46, kuat: .28, gy: .05, gl: 16}), // meluncur turun lalu naik
    () => [392, 523.3, 659.3].forEach((f, i) => { petik(f, i * .055, .6, .13); lentur([[0, f * .6], [.05, f]], {lama: .16, kuat: .10, t: i * .055}); }) // kalimba bertiga
  ];
  const N = [392, 440, 523.25, 587.33, 659.25, 783.99, 880, 1046.5]; let naik = 0, terakhir = 0;
  const M = {
    klik: () => petik(880, 0, .12, .05), centang: () => { const n = performance.now(); naik = n - terakhir < 9000 ? Math.min(naik + 1, 5) : 0; terakhir = n; petik(N[naik]); petik(N[naik + 2], .09); }, batal: () => petik(330, 0, .3, .09),
    air: () => { tetes(420); tetes(560, .11); }, langkah: () => { petik(196, 0, .18, .2); petik(196, .14, .18, .16); }, tuntas: () => [0, 2, 4, 5, 7].forEach((i, k) => petik(N[i], k * .1, 1.6)), naik: () => { [0, 2, 4, 7].forEach((i, k) => petik(N[i], k * .13, 2)); [N[2], N[4], N[7]].forEach((f) => petik(f, .62, 2.8, .14)); }
  };
  // kartu yang hidup
  Object.assign(M, {
    aura: () => { desir(90, 4200, 1.5, .36); lentur([[0, 48], [.9, 98], [1.8, 65]], {lama: 2.2, kuat: .5, j: 'triangle', lp: 700}); [0, 2, 4, 7].forEach((i, k) => petik(N[i] * (k > 2 ? 2 : 1), .55 + k * .07, 3, .12)); [98, 147].forEach((f) => petik(f, .5, 2.6, .28)); desir(6000, 1200, 2, .07, .7, .5); },
    guntur: () => { desir(5200, 700, .10, .5, 0, .5); desir(420, 60, 1.5, .55, .05, .5); lentur([[0, 120], [.3, 38]], {lama: 1.1, kuat: .55, t: .04}); desir(200, 70, 1.3, .30, .35, .6); }, debur: () => { desir(160, 1500, .7, .34, 0, .5); desir(1900, 240, 1.7, .30, .42, .45); lentur([[0, 74], [.6, 40]], {lama: 1, kuat: .34, t: .3}); tetes(760, .9); tetes(560, 1.12); },
    nyala: () => { desir(200, 2400, .42, .38, 0, .6); desir(1200, 300, .9, .18, .28, .5); petik(98, .02, .8, .3); }, percikK: () => { desir(380, 2600, .26, .26, 0, .7); [440, 620, 520, 760].forEach((f, i) => tetes(f, .08 + i * .09)); lentur([[0, 92], [.3, 56]], {lama: .6, kuat: .3}); }
  });
  Object.assign(M, {
    jeli: (i, on) => on ? JELI[((i % 12) + 12) % 12]() : jeli([392, 330, 294, 262][i % 4], false), pling: () => { petik(1568, 0, 1.3, .13); petik(2093, .07, 1.5, .10); petik(1046.5, .0, .9, .07); }, geser: () => desir(900, 2100, .10, .05), jeliPenuh: () => { [0, 2, 4, 5, 7].forEach((i, k) => jeli([196, 261.6, 329.6, 392, 523.3][k], true, k * .075)); [N[2], N[4], N[7]].forEach((f) => petik(f, .42, 2.2, .1)); },
    api: () => { desir(180, 2600, .75, .34); desir(900, 300, 1.6, .10, .45, .5); petik(98, .05, 1.1, .34); [N[0], N[2], N[4]].forEach((f, k) => petik(f, .42 + k * .1, 2.2, .12)); }, warna: () => { desir(240, 5200, 1.1, .30); [0, 2, 4, 5, 7].forEach((i, k) => petik(N[i], .30 + k * .085, 2.4, .13)); [N[2] * 2, N[4] * 2].forEach((f) => petik(f, .95, 2.6, .06)); petik(98, .05, 1.4, .36); },
    rank: () => { desir(120, 3600, .95, .34); [0, 1, 2, 3, 4].forEach((i) => petik(98 * 2 ** (i / 5), i * .16, .5, .08)); petik(65.4, .95, 2.2, .5); petik(98, .95, 2, .3); [N[0], N[2], N[4], N[7]].forEach((f, k) => petik(f, .97 + k * .05, 2.8, .15)); [N[4] * 2, N[7] * 2].forEach((f, k) => petik(f, 1.35 + k * .14, 2.4, .06)); desir(5200, 900, 1.6, .09, .95, .5); }, padam: () => { desir(900, 160, 1.0, .16); petik(220, .1, 1.4, .10); petik(174.6, .4, 1.8, .10); }, skin: () => { desir(500, 3800, .28, .16); petik(N[4], .10, .8, .10); petik(N[7], .18, 1.2, .10); }, detik: () => petik(1046, 0, .05, .025), ketuk: () => jeli(330, true),
    ketukCek: () => { petik(1046.5, 0, .22, .10); petik(1568, .05, .4, .07); }, sobek: () => { for (let i = 0; i < 9; i++) desir(2200 + i * 260, 5200, .07, .16, i * .034, 1.4); desir(1400, 7200, .42, .18, .28); [N[2], N[4], N[7]].forEach((f, k) => petik(f, .52 + k * .09, 1.8, .09)); }, balik: () => { desir(700, 3000, .16, .14); petik(220, .02, .16, .12); },
    percik: () => { desir(420, 5200, .30, .34, 0, .6); desir(3800, 380, 1.5, .24, .16, .5); [820, 640, 980, 540, 1120, 700, 880].forEach((f, i) => tetes(f, .34 + i * .16 + Math.random() * .05)); petik(130, 0, .7, .22); }, bangun: () => { desir(260, 2400, .34, .16); jeli(196, true, .05); jeli(294, true, .16); [N[0], N[2], N[4], N[7]].forEach((f, k) => petik(f, .34 + k * .08, 2.2, .12)); },
    pepak: () => { desir(500, 2600, .22, .12); petik(N[1], .08, .7, .08); }, sayap: () => { [0, 1, 2, 3, 4, 5].forEach((i) => petik(N[(i * 2) % 8] * 2, i * .10, 1.4, .05)); desir(1800, 5200, .8, .05); }, klik2: () => { lentur([[0, 1900], [.02, 700]], {lama: .06, kuat: .34}); lentur([[0, 900], [.03, 300]], {lama: .09, kuat: .30, t: .07}); }, rantai: () => { for (let i = 0; i < 12; i++) lentur([[0, 2400 + Math.random() * 1800], [.03, 1500]], {lama: .09, kuat: .09 + Math.random() * .06, t: i * .055 + Math.random() * .03, j: 'triangle'}); }, gedebuk: () => { lentur([[0, 150], [.12, 46]], {lama: .42, kuat: .60}); desir(260, 90, .34, .26); }, gema: () => { petik(N[0], 0, 2.6, .10); petik(N[4], .12, 2.6, .08); petik(N[7], .24, 2.8, .06); }});
  // ---------- sorak warga (warga.js) ----------
  // suara orang kecil dari gelombang gergaji yang disaring di tiga titik, seperti rongga mulut. Vokalnya bisa berpindah, jadi terdengar seperti "ho-re"
  const VK = {a: [980, 1560, 3000], e: [560, 2350, 3100], i: [360, 2800, 3500], o: [560, 960, 2950], u: [390, 920, 2800]}, tepuk = (t, kuat = .16) => { for (let i = 0; i < 4; i++) desir(1500 + Math.random() * 900, 900, .055, kuat, t + Math.random() * .035, 1.1); };
  const teriak = (t, lama, f0, V, kuat, gl) => { const a = c.currentTime + t, o = c.createOscillator(), v = c.createGain(), L = V.length; o.type = 'sawtooth'; o.frequency.setValueAtTime(f0 * .86, a); o.frequency.exponentialRampToValueAtTime(f0 * gl, a + lama * .35); o.frequency.exponentialRampToValueAtTime(f0 * (gl > 1.3 ? gl * .8 : .92), a + lama); const l = c.createOscillator(), lg = c.createGain(); l.frequency.value = 5.5 + Math.random() * 2; lg.gain.value = f0 * .018; l.connect(lg).connect(o.frequency); l.start(a); l.stop(a + lama + .05); v.gain.setValueAtTime(.0001, a); v.gain.exponentialRampToValueAtTime(kuat, a + .035); v.gain.setValueAtTime(kuat, a + lama * .55); v.gain.exponentialRampToValueAtTime(.0001, a + lama); [1, .62, .22].forEach((k, n) => { const b = c.createBiquadFilter(), w = c.createGain(); b.type = 'bandpass'; b.Q.value = [6, 9, 9][n]; b.frequency.setValueAtTime(VK[V[0]][n], a); V.forEach((q, i) => { if (i) b.frequency.linearRampToValueAtTime(VK[q][n], a + lama * i / L + .06); }); w.gain.value = k * 2.2; o.connect(b).connect(w).connect(v); }); v.connect(g); o.start(a); o.stop(a + lama + .05); };
  const ramai = (t, lama, V, kuat = .05, gl = 1.12, n = 6) => { for (let i = 0; i < n; i++) teriak(t + Math.random() * .05, lama * (.88 + Math.random() * .2), [262, 311, 349, 415, 466, 523][i % 6] * (1 + Math.random() * .05), V, kuat * (.75 + Math.random() * .5), gl); };
  const SORAK_B = [
    () => { for (let k = 0; k < 6; k++) { ramai(k * .62 + .04, .26, k === 5 ? ['e', 'i'] : ['e'], .05, 1.18, 5); tepuk(k * .62 + .33); lentur([[0, 130], [.09, 52]], {lama: .2, kuat: .3, t: k * .62 + .58}); } }, // hei! hei! hei! di setiap lompatan
    () => { [0, .92, 1.84, 2.76].forEach((t, k) => { ramai(t, 1, ['u', 'o', 'a'], .058, 1.5 + k * .08, 6); desir(400, 2600, .85, .07, t, .6); }); tepuk(3.55, .2); }, // gelombang suara yang naik turun
    () => { for (let k = 0; k < 9; k++) { lentur([[0, 140], [.08, 54]], {lama: .19, kuat: .36, t: k * .42}); tepuk(k * .42 + .21, .12); petik([N[0], N[2], N[4], N[2], N[5], N[4], N[2], N[1], N[4]][k] * 2, k * .42, .5, .09); petik([N[2], N[4], N[5], N[4], N[7], N[5], N[4], N[2], N[7]][k], k * .42 + .21, .4, .07); } ramai(1.26, .3, ['o', 'i'], .045); ramai(2.94, .5, ['e', 'i'], .05, 1.2); }, // gendang dan marimba
    () => { [0, 1.16, 2.32].forEach((t, k) => { ramai(t, .2, ['a'], .055, 1.1, 5); desir(500, 2400, .42, .13, t + .08, .8); lentur([[0, 240 + k * 60], [.45, 620 + k * 120], [.95, 230 + k * 50]], {lama: 1, kuat: .11, t: t + .08, j: 'triangle'}); lentur([[0, 120], [.1, 48]], {lama: .24, kuat: .34, t: t + 1.1}); }); ramai(3.2, .85, ['o', 'e'], .06, 1.25, 6); tepuk(3.3, .2); tepuk(3.55, .2); }, // hap! melayang, lalu hore
    () => { for (let k = 0; k < 18; k++) desir(6200, 5200, .05, k % 3 ? .045 : .11, k * .21, 2); [N[0], N[2], N[4], N[5], N[4], N[2], N[1], N[4], N[7]].forEach((f, k) => { petik(f, k * .42, .9, .12); petik(f / 2, k * .42, .7, .07); }); [0, .84, 1.68, 2.52].forEach((t) => ramai(t, .36, ['a'], .032, 1.06, 5)); ramai(3.36, .6, ['e', 'i'], .045, 1.2, 5); } // tamborin dan nyanyian
  ];
  Object.assign(M, {
    sorak: (i) => SORAK_B[((i % 5) + 5) % 5](), kaca: (maju) => { const f = maju ? [1174.7, 1568] : [1568, 1174.7]; petik(f[0], 0, .7, .09); petik(f[1], .07, 1, .08); lentur([[0, maju ? 420 : 640], [.12, maju ? 760 : 380]], {lama: .2, kuat: .10}); desir(maju ? 1200 : 3400, maju ? 3600 : 1100, .22, .05); },
    beri: (j) => { const pop = (f, t) => lentur([[0, f], [.05, f * 2.6]], {lama: .12, kuat: .24, t}); if (j === 'uang') for (let i = 0; i < 12; i++) { const t = i * .075 + Math.random() * .03; petik(2093 + Math.random() * 1400, t, .35, .06); petik(2637 + Math.random() * 1200, t + .03, .5, .04); } else if (j === 'lentera' || j === 'bunga') [0, 2, 4, 5, 7].forEach((i, k) => petik(N[i] * 2, k * .11, 1.6, .06)); else if (j === 'buku') for (let i = 0; i < 6; i++) { desir(1800 + i * 200, 3600, .08, .10, i * .11, 1.2); petik(N[i % 5], i * .11 + .03, .5, .07); } else for (let i = 0; i < 8; i++) pop([220, 262, 330, 294, 392, 349, 440, 523][i], i * .085); }
  });
  return {main: (n, ...a) => { if (siap()) try { M[n](...a); } catch {} }, siap};
})();

// sembilan lagu lofi asli GNFX. L: panjang putaran supaya menyambung tanpa jeda
const LAGU = [
  {id: 'london', n: 'Hujan London', s: 'Piano lembut, suara hujan', L: 7680 / 72, w: ['#6E8FA3', '#0E1C26']}, {id: 'tokyo', n: 'Pagi Tokyo', s: 'Senar petik, kicau burung', L: 7680 / 78, w: ['#F6B88A', '#3A1E2B']}, {id: 'newyork', n: 'Malam New York', s: 'Vibrafon dan bas, rasa jazz', L: 6720 / 66, w: ['#5A55A8', '#0B0A20']},
  {id: 'bandung', n: 'Gerimis Bandung', s: 'Vibrafon, gerimis tipis', L: 7680 / 68, w: ['#9FC7B4', '#17342F']}, {id: 'jakarta', n: 'Subuh Jakarta', s: 'Suling, gong kecil, jangkrik', L: 7680 / 70, w: ['#E9B98A', '#182246']}, {id: 'bali', n: 'Ombak Bali', s: 'Gamelan, suling, ombak', L: 7680 / 74, w: ['#FFC48A', '#123E5A']},
  {id: 'kyoto', n: 'Kereta Kyoto', s: 'Koto, rel kereta dari jauh', L: 7680 / 84, w: ['#F7B7C4', '#3A1430']}, {id: 'zurich', n: 'Salju Zurich', s: 'Kotak musik, angin salju', L: 5760 / 60, w: ['#DDEBFA', '#1C2E4C']}, {id: 'dubai', n: 'Cakrawala Dubai', s: 'Senar petik, bas yang dalam', L: 7680 / 80, w: ['#F2B661', '#1A0F2C']},
  // dua lagu abad pertengahan dari kartu Epic (alat/kidung.py). k: terkunci sampai kartunya ditemukan
  {id: 'kidung', n: 'Kidung Kecapi', s: 'Kecapi dan suling kayu, pelan', L: 72.7273, k: 1, w: ['#D9A86A', '#2A1230']}, {id: 'obor', n: 'Tarian Obor', s: 'Suling, kecapi, gendang bingkai', L: 72.576, k: 1, w: ['#F08A4A', '#3A0A20']}
];
const MUSIK = (() => {
  let c = null, g = null, src = null, isi = {}, main = false, memuat = false, pelan = 1; const vol = () => ((S.profil.keras ?? .4) ** 1.6) * 1.4 * pelan;
  const atur = (l = .6) => { if (!c) return; const t = c.currentTime; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(g.gain.value, t); g.gain.linearRampToValueAtTime(main ? vol() : 0, t + l); };
  const lepas = () => { if (src) { const s = src; src = null; try { s.stop(c.currentTime + .5); } catch {} } };
  async function putar(id = S.profil.lagu || 'london') {
    const l = LAGU.find((x) => x.id === id) || LAGU[0]; memuat = true; gambar();
    try { if (!c) { c = new AudioContext(); g = c.createGain(); g.gain.value = 0; g.connect(c.destination); } if (c.state === 'suspended') await c.resume();
      if (!isi[l.id]) { const r = await fetch(`musik/${l.id}.mp3`); if (!r.ok) throw 0; isi = {[l.id]: await c.decodeAudioData(await r.arrayBuffer())}; }
      lepas(); src = c.createBufferSource(); src.buffer = isi[l.id]; src.loop = true; src.loopStart = .4; src.loopEnd = .4 + l.L; src.connect(g); src.start(0, .4); main = true; memuat = false; atur(1.4);
    } catch { memuat = false; main = false; kabari('Musik belum bisa diputar. Coba lagi sebentar.'); }
    gambar();
  }
  const henti = () => { main = false; atur(.4); setTimeout(() => { if (!main) lepas(); }, 450); gambar(); };
  return {putar, henti, saklar: () => main || memuat ? henti() : putar(), atur, redup: (y) => { pelan = y ? .22 : 1; atur(.5); }, get main() { return main; }, get memuat() { return memuat; }};
})();

// ---------- sapaan pagi ----------
const SEMANGAT = [
  'Kamu orang yang pintar. Kerjakan satu per satu, sampai selesai.', 'Kamu orang yang baik, dan hari ini layak dijalani dengan tenang.', 'Kamu keren, dan kamu tidak perlu sempurna untuk mulai.',
  'Kamu sudah pernah melewati hari yang lebih berat dari ini.', 'Satu tugas kecil yang selesai lebih berharga dari sepuluh rencana.', 'Kamu bisa dipercaya, terutama oleh dirimu sendiri.',
  'Pelan tidak apa-apa. Yang penting jalan.', 'Ide kamu bagus. Hari ini waktunya diwujudkan.', 'Kamu memimpin harimu, bukan sebaliknya.', 'Kalau terasa berat, kecilkan langkahnya, bukan mimpinya.'
];
const waktuSapa = (j) => j < 11 ? 'pagi' : j < 15 ? 'siang' : j < 18 ? 'sore' : 'malam';
function teksSapaan() {
  if (bahasaKu() === 'en') { const d = kini(), t = tugasHari(S.hari, S.profil, tglKini(), tglKini()).filter((x) => !x.ok), J = t.filter((x) => x.jam), B = t.filter((x) => !x.jam), w = d.getHours(), jm = (j) => { const [a, b] = j.split(':').map(Number); return `At ${a % 12 || 12}${b ? `:${String(b).padStart(2, '0')}` : ''} ${a < 12 ? 'a.m.' : 'p.m.'}`; }; return {buka: `Hi ${S.profil.nama || 'there'}, good ${w < 12 ? 'morning' : w < 18 ? 'afternoon' : 'evening'}.`, isi: t.length ? `You have ${t.length} ${t.length === 1 ? 'thing' : 'things'} today. ${J.slice(0, 5).map((x) => `${jm(x.jam)}, ${x.n}.`).join(' ')} ${B.length ? `${J.length ? 'Then, any time: ' : ''}${B.slice(0, 4).map((x) => x.n).join(', ')}.` : ''} Take them one by one.` : 'Today is still empty. Pick just one thing to begin.', tutup: TR(SEMANGAT[Math.abs(selisih('2026-01-01', tglKini())) % SEMANGAT.length])}; }
  const d = kini(), t = tugasHari(S.hari, S.profil, tglKini(), tglKini()).filter((x) => !x.ok), J = t.filter((x) => x.jam), B = t.filter((x) => !x.jam);
  const ucap = (j) => { const [a, b] = j.split(':').map(Number); const k = (x) => x % 12 || 12; return `Jam ${b === 30 ? `setengah ${k(a + 1)}` : k(a) + (b ? ` lewat ${b}` : '')} ${waktuSapa(a)}`; };
  return {buka: `Halo ${S.profil.nama || 'kamu'}, selamat ${waktuSapa(d.getHours())}.`,
    isi: t.length ? `Hari ini ada ${t.length} hal. ${J.slice(0, 5).map((x) => `${ucap(x.jam)}, ${x.n}.`).join(' ')} ${B.length ? `${J.length ? 'Lalu tanpa jam: ' : ''}${B.slice(0, 4).map((x) => x.n).join(', ')}.` : ''} Pastikan dikerjakan satu per satu, jangan sampai lewat.` : 'Hari ini masih kosong. Pilih satu hal saja untuk dimulai.',
    tutup: SEMANGAT[Math.abs(selisih('2026-01-01', tglKini())) % SEMANGAT.length]};
}
const SAPA = (() => {
  let jalan = false, tts, rek = null, batal = () => {};
  const klip = (u) => new Promise((ok) => { const a = new Audio(u); batal = () => { a.pause(); ok(); }; a.onended = a.onerror = ok; a.play().catch(ok); });
  const suaraHp = (s) => new Promise((ok) => { if (!window.speechSynthesis) { ok(false); return; } const u = new SpeechSynthesisUtterance(s), en = bahasaKu() === 'en', v = speechSynthesis.getVoices().find((x) => (en ? /^en/i : /^id/i).test(x.lang)); u.lang = en ? 'en-US' : 'id-ID'; if (v) u.voice = v; u.rate = .98; const jam = setTimeout(() => { if (!speechSynthesis.speaking) ok(false); }, 2500); batal = () => { speechSynthesis.cancel(); ok(true); }; u.onend = () => { clearTimeout(jam); ok(true); }; u.onerror = () => { clearTimeout(jam); ok(false); }; speechSynthesis.cancel(); speechSynthesis.speak(u); });
  async function ucap(s) { if (tts === undefined) { try { tts = window.claude && claude.use ? await Promise.race([claude.use('tts'), new Promise((r) => setTimeout(() => r(null), 6000))]) : null; } catch { tts = null; } } if (tts) { try { batal = () => tts.stop(); await tts.speak(s); return true; } catch (e) { if (!jalan) return true; } } return suaraHp(s); }
  async function mulai() {
    if (jalan) { henti(); return; } jalan = true; MUSIK.redup(true); gambar(); const t = teksSapaan();
    try { if (!rek) rek = await SIMPAN.suara.semua(); } catch { rek = []; }
    const acak = (j) => { const a = rek.filter((r) => r.jenis === j); return a[Math.floor(Math.random() * a.length)]; }, a = acak('sapaan'), z = acak('semangat'); let bisa = true;
    const urutan = a ? [() => klip(a.data)] : []; urutan.push(() => ucap(a ? t.isi : `${t.buka} ${t.isi}${z ? '' : ` ${t.tutup}`}`)); if (z) urutan.push(() => klip(z.data));
    for (const f of urutan) { if (!jalan) break; if (await f() === false) bisa = false; }
    if (!bisa) kabari('Suara tidak tersedia di sini. Bacaannya ada di kartu sapaan.'); selesai();
    const h = hariTulis(); if (!h.dengar) { h.dengar = true; catat(); }
  }
  const selesai = () => { jalan = false; MUSIK.redup(false); gambar(); }, henti = () => { const b = batal; jalan = false; b(); selesai(); };
  return {mulai, henti, lupa: () => { rek = null; }, get jalan() { return jalan; }};
})();

// merekam suara sendiri: paling lama 15 detik, disimpan kecil
const REKAM = (() => {
  let r = null, jam = 0; const bisa = () => !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
  async function mulai(jenis, usai) {
    if (r) { r.stop(); return; } let al; try { al = await navigator.mediaDevices.getUserMedia({audio: true}); } catch { kabari('Mikrofon belum diizinkan atau tidak tersedia di sini. Kamu bisa unggah berkas suara.'); return; }
    const p = []; r = new MediaRecorder(al, {audioBitsPerSecond: 32000}); r.jenis = jenis; r.ondataavailable = (e) => p.push(e.data);
    r.onstop = () => { clearTimeout(jam); al.getTracks().forEach((t) => t.stop()); const b = new Blob(p, {type: r.mimeType}); r = null; simpanBerkas(b, jenis, usai); }; r.start(); jam = setTimeout(() => r && r.stop(), 15000); gambar();
  }
  function simpanBerkas(b, jenis, usai) { if (b.size > 180000) { kabari('Berkasnya terlalu besar. Pakai rekaman di bawah 15 detik.'); gambar(); return; } const f = new FileReader(); f.onload = async () => { try { await SIMPAN.suara.tambah({jenis, data: f.result, pada: iso(new Date())}); SAPA.lupa(); usai(); } catch { kabari('Rekaman belum tersimpan. Coba lagi.'); } gambar(); }; f.readAsDataURL(b); }
  return {mulai, simpanBerkas, bisa, get jenis() { return r && r.jenis; }};
})();
