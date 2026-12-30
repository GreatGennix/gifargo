// Membuka hampir semua layar, pop-up, dan perayaan dalam bahasa Inggris, lalu mengumpulkan kalimat yang belum punya terjemahan. Dipakai uji/bahasa.py.
window.JELAJAH = async () => {
  const aman = () => { try { lukis(); } catch (e) { console.warn('JELAJAH ' + S.lihat + ' ' + JSON.stringify(S.dlg) + ' ' + e.stack.slice(0, 220)); } }, D = (d) => { S.dlg = d; aman(); }, L = (k, x = {}) => { S.dlg = null; S.raya = null; Object.assign(S, {lihat: k, atur: false, sifat: ''}, x); aman(); }, coba = (f) => { try { const r = f(); lukis(); return r; } catch (e) { console.warn('JELAJAH ' + e.message); } }, diam = (ms) => new Promise((r) => setTimeout(r, ms));
  S.profil.bahasa = 'en'; TERJEMAH.lupa(); const T = () => tglKini();
  // perkenalan
  const asli = {mulai: S.mulai}; for (const l of [0, 1, 2, 3]) { S.mulai = {l, pilih: {}}; aman(); } S.mulai = asli.mulai; S.mulai = null;
  for (const mode of ['kosong', 'contoh']) {
    if (mode === 'contoh') { AKSI.contoh(); } else { S.contoh = false; S.pemilik = true; S.memuat = false; S.profil = {...AWAL, siap: true, nama: 'Zzz', bahasa: 'en', berat: 65, tinggi: 170, umur: 29, rutin: []}; S.hari = {[T()]: {mulai: true, tugas: []}}; } S.profil.bahasa = 'en';
    const rapi = () => { S.gacha = null; S.raya = null; S.dlg = null; antreRaya.length = 0; sedangRaya = false; S.fokus = null; S.napas = null; S.metafora = null; }; rapi();
    for (const k of ['hari', 'tujuan', 'kalender', 'badan', 'tahun', 'karakter', 'bersih', 'setelan']) { L(k); L(k, {atur: true}); }
    for (const b of Object.keys(BIDANG)) { L('tahun', {bdT: b, bidangT: b}); L('karakter', {sifat: b}); coba(() => AKSI.pilBid && 0); }
    for (const m of ['skin', 'r', 'h', 'b', 'a', 'k']) for (const j of [false, true]) { L('karakter', {lm: m, jelajah: j}); } S.jelajah = false;
    for (const f of [0, 1, 2, 3, 4, 5, 6, 7]) L('karakter', {kkf: f}); S.kkf = 0;
    for (const o of Object.keys(OTOT)) L('badan', {lab: 'otot', otot: o}); for (const o of Object.keys(LANGKAH_D)) L('badan', {lab: 'langkah', orgL: o}); for (const o of Object.keys(AIR_D)) L('badan', {lab: 'air', orgA: o});
    L('hari'); for (const k of ['bahasa', 'tema', 'kota']) coba(() => { S.dlg = {j: 'set', k}; });
    document.querySelectorAll('.stl [data-k]').length; L('setelan'); for (const b of [...document.querySelectorAll('.stl [data-a=setB]')].map((x) => x.dataset.k)) { D({j: 'set', k: b}); } D(null);
    for (const i of KARTU.keys()) D({j: 'kartu', i, t: T()}); for (const m of MEDALI) D({j: 'medali', id: m.id}); for (const j of ['jawab', 'lebih', 'mood', 'peluang', 'suasana', 'target', 'ting']) coba(() => { S.dlg = {j}; });
    for (const k of ['tempa', 'otak']) { for (const lv of ['pemula', 'pejuang', 'penuh']) D({j: 'camp', k, lv}); for (const b of ['syarat', 'hadiah']) { S.buka = b; aman(); } S.buka = ''; S.tawar = 'camp'; aman(); S.tawar = ''; }
    for (const t of ['buku', 'komik', 'audio']) coba(() => { AKSI.campaign({k: 'otak'}); AKSI.bukuTulis({}); AKSI.bukuJenis && AKSI.bukuJenis({k: t}, document.body); aman(); for (const x of [{}, {j: 'A'}, {j: 'A', p: 'B'}, {j: 'A', p: 'B', t: 'audio'}, {j: 'A', p: 'B', t: 'buku', h: 120, r: 'Satu saja ini.'}]) TR(periksaBuku(x, [], '2027-03-01')); TR(periksaBuku({j: 'A'}, [], '2026-12-30')); });
    const t1 = (S.hari[T()].tugas || [])[0]; if (t1) for (const b of ['', 'jam', 'ulang', 'bidang', 'atur', 'catatan', 'cek']) coba(() => { AKSI.ubah({id: (S.hari[T()].tugas.find((x) => x.cat) || t1).id, t: T()}); S.buka = b; }); coba(() => { AKSI.ubah({id: t1.id, t: T()}); });
    coba(() => { S.dlg = {j: 'rutin', n: '', kat: 'kerja', jam: '', menit: 25, hari: [1]}; }); if ((S.profil.rutin || [])[0]) coba(() => { S.dlg = {j: 'rutin', ...S.profil.rutin[0]}; }); coba(() => { S.dlg = {j: 'rutin', n: '', kat: 'kerja', jam: '', menit: 25, hari: [1], ulang: false}; });
    for (const m of (S.profil.mimpi || []).slice(0, 9)) D({j: 'mimpi', id: m.id}); rapi();
    for (let n = 0; n <= 130; n++) { S.raya = {j: 'bersih', n: n || 1, k: 'x'}; aman(); } for (const lv of [2, 5, 9, 12, 20, 30, 50]) { S.raya = {j: 'naik', lv, baru: null, k: 'x'}; aman(); S.raya = {j: 'naik', lv, baru: wujudDari(lv), k: 'x'}; aman(); } S.raya = {j: 'hijau', k: 'x'}; aman(); for (const s of SKIN) { S.raya = {j: 'skin', id: s.id, k: 'x'}; aman(); } for (const id of ['tempa', 'otak']) { S.raya = {j: 'camp', id, k: 'x'}; aman(); } rapi();
    for (const t of ['pak', 'sobek', 'punggung', 'depan']) for (const b of ['', 'otak25']) { S.gacha = {t, i: 46, h: T(), b, min: b ? 5 : 1}; aman(); } for (const i of KARTU.keys()) { S.gacha = {t: 'depan', i, h: T(), b: '', min: 1}; aman(); } rapi();
    for (const x of COBA_S) { S.suaCoba = {i: x[0], n: x[1], s: x[2], m: x[3]}; aman(); } S.suaCoba = null; const jc = S.jamC; for (const [t, j] of [['2027-01-01', 9], ['2027-01-01', 20], ['2027-02-17', 19], ['2027-03-08', 12], ['2027-05-28', 20], ['2027-06-05', 8], ['2027-06-05', 19], ['2027-06-06', 9], ['2027-06-08', 13], ['2027-08-17', 9], ['2027-08-17', 20], ['2027-10-28', 21], ['2027-12-25', 19], ['2027-12-31', 23]]) { S.jamC = +new Date(...t.split('-').map((x, i) => i === 1 ? x - 1 : +x), j, 5); S.hari[t] = S.hari[t] || {tugas: []}; L('tujuan'); L('hari'); D({j: 'suasana'}); } S.jamC = jc; S.dlg = null;
    for (const t of [...Object.keys(S.hari).slice(0, 3), T(), geser(T(), 1), geser(T(), 9)]) D({t}); D(null);
    // hari bersih: mulai, menunggu, terbuka, jatuh, bangkit
    const br = S.profil.bersih; S.profil.bersih = null; L('bersih'); S.profil.bersih = br || {mulai: T(), dari: 'Rokok atau vape', rencana: {}}; for (const f of [() => { S.hari[T()].bersih = 0; }, () => { S.hari[T()].pemicu = 'Stres'; }, () => { delete S.hari[T()].bersih; }]) { f(); L('bersih'); L('hari'); D({j: 'jawab'}); D(null); }
    for (const p of PEMICU) { S.hari[T()].bersih = 0; S.hari[T()].pemicu = p[0]; L('bersih'); } delete S.hari[T()].bersih; delete S.hari[T()].pemicu; for (let i = 1; i <= 12; i++) L('bersih', {rk: i, titik: 1}); for (const n of [1, 9, 10, 30, 124, 125]) L('bersih', {titik: n}); S.titik = 0; S.rk = 0;
    // fokus dan napas
    if (t1) { coba(() => AKSI.fokus && AKSI.fokus({id: t1.id, t: T()})); for (const u of [{jalan: true}, {jalan: false}, {habis: true, sisa: 0, jalan: false}]) if (S.fokus) { Object.assign(S.fokus, u); aman(); } } rapi(); S.napas = {t: Date.now()}; aman(); S.napas = {t: Date.now() - 5000}; aman(); S.napas = {t: Date.now() - 200000}; aman(); rapi();
    for (const m of METAFORA) { TR(m.q); } aman();
  }
  [...SEMANGAT, ...JATUH.flat(), ...BANGKIT, ...PEMICU.flat(), ...DARI, ...UMUM, ...PILIHAN.map((x) => x[0]), ...LAGU.flatMap((l) => [l.n, l.s]), ...HARI, ...BULAN, ...Object.values(NAMA_B), ...Object.values(NAMA_S)].forEach((x) => TR(x));
  for (let i = 0; i < 366; i++) { const t = geser('2027-01-01', i), n = nasional(t); if (n) TR(n.n); }
  for (let n = 1; n <= 30; n++) for (const lv of ['pemula', 'pejuang', 'penuh']) questTempa(n, lv).forEach((q) => { TR(q.n); if (q.set) TR(`Bagi menjadi ${q.set} set, masing-masing ${q.tiap} kali.`); });
  const campur = [...TERJEMAH.ingat].filter(([a, b]) => a !== b && /\b(yang|dan|kamu|tidak|belum|sudah|hari|tugas|lagi|dari|untuk|jam|semua|ini|itu|atau|kalau|bisa|tanpa|masih|dengan|menit|kali|langkah|buku|kartu|bersih|ke-\d+|terkunci)\b/i.test(b)).map(([a, b]) => `CAMPUR ${a} => ${b}`);
  const EN = new Set(Object.values(KAMUS_EN)); return [...[...TERJEMAH.kosong.keys()].filter((x) => !EN.has(x)), ...campur];
};
