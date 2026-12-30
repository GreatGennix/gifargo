// MESIN: semua hitungan GIFARGO. Tidak menyentuh layar, jadi bisa diuji dengan node (uji/mesin.js).
// Semua XP dihitung ulang dari catatan harian. Membatalkan centang otomatis mengembalikan angkanya.

const HARI = ['Minggu', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];
const BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
const TAHUN = 2027;

// delapan bidang hidup. s: fokusnya, k: contoh isinya
const BIDANG = {
  tubuh: {n: 'Tubuh', s: 'Fisik', k: 'Olahraga, air, langkah, tidur'},
  kerja: {n: 'Kerja', s: 'Profesional', k: 'Rapat, laporan, tugas kantor'},
  karya: {n: 'Karya', s: 'Kreativitas', k: 'Konten, desain, menulis, musik'},
  belajar: {n: 'Belajar', s: 'Pengetahuan', k: 'Membaca, kursus, latihan'},
  relasi: {n: 'Relasi', s: 'Sosial', k: 'Keluarga, teman, komunitas'},
  finansial: {n: 'Finansial', s: 'Ekonomi', k: 'Mencatat uang, menabung, tagihan'},
  mental: {n: 'Mental', s: 'Psikologis', k: 'Jurnal, jeda napas, istirahat pikiran'},
  spiritual: {n: 'Spiritualitas', s: 'Batin', k: 'Ibadah, doa, syukur'}
};
const nolBidang = () => Object.fromEntries(Object.keys(BIDANG).map((k) => [k, 0]));

const WUJUD = [{lv: 1, n: 'Perintis'}, {lv: 5, n: 'Penjelajah'}, {lv: 12, n: 'Navigator'}, {lv: 22, n: 'Kapten'}, {lv: 35, n: 'Komandan'}, {lv: 50, n: 'Legenda'}];

// ---------- tanggal ----------
const dua = (n) => String(n).padStart(2, '0');
const iso = (d) => `${d.getFullYear()}-${dua(d.getMonth() + 1)}-${dua(d.getDate())}`;
const keTgl = (s) => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d, 12); };
const geser = (s, n) => { const d = keTgl(s); d.setDate(d.getDate() + n); return iso(d); };
const hariKe = (s) => keTgl(s).getDay();
const selisih = (a, b) => Math.round((keTgl(b) - keTgl(a)) / 864e5);
const tglPanjang = (s) => { const d = keTgl(s); return `${d.getDate()} ${BULAN[d.getMonth()]} ${d.getFullYear()}`; };
const keMenit = (j) => { const [a, b] = j.split(':').map(Number); return a * 60 + b; };
const keJam = (m) => `${dua(Math.floor(m / 60) % 24)}:${dua(Math.round(m) % 60)}`;
const titik = (j) => typeof bahasaKu === 'function' && bahasaKu() === 'en' ? j : j.replace(':', '.');

// ---------- target badan ----------
// Energi istirahat Mifflin-St Jeor, dikali aktivitas, 1 ml per kkal, lalu 80% karena sebagian air datang dari makanan.
function targetAir(p) {
  if (p.air) return p.air;
  if (!p.berat || !p.tinggi || !p.umur) return 2000;
  const bmr = 10 * p.berat + 6.25 * p.tinggi - 5 * p.umur + (p.jk === 'p' ? -161 : 5);
  const aktif = Math.min(1.7, Math.max(1.3, 1.3 + .03 * (p.langkah || 10000) / 1000));
  return Math.min(3000, Math.max(1500, Math.round(bmr * aktif * .8 / 100) * 100));
}

// ---------- hari ----------
const kapanDari = (t, kini) => t === kini ? true : t > kini ? 'depan' : false;
const xpTugas = (t) => t.menit <= 15 ? 10 : t.menit <= 45 ? 20 : t.menit <= 90 ? 30 : 40;
function nilaiHari(h, p) {
  if (!h) return {n: 0, ok: 0, p: 0, ada: false};
  const airOk = (h.air || 0) >= targetAir(p), kakiOk = (h.langkah || 0) >= (p.langkah || 10000), t = h.tugas || [];
  const n = t.length + 2, ok = t.filter((x) => x.ok).length + airOk + kakiOk;
  return {n, ok, p: ok / n, airOk, kakiOk, ada: t.length > 0 || !!h.air || !!h.langkah};
}
// hijau 80% ke atas, kuning 40% ke atas, merah di bawahnya, biru istirahat. Hari yang tidak pernah dibuka tetap kosong, bukan merah.
// kapan: true untuk hari ini (belum bisa merah), 'depan' untuk hari yang belum terjadi (hanya istirahat yang berwarna)
function warnaHari(h, p, kapan) {
  if (!h) return '';
  if (kapan === 'depan') return h.istirahat ? 'biru' : '';
  if (h.warna) return h.warna;
  if (h.istirahat) return 'biru';
  const v = nilaiHari(h, p); if (!v.ada) return '';
  if (v.p >= .8) return 'hijau';
  if (v.p >= .4) return 'kuning';
  return kapan ? '' : 'merah';
}
function xpHari(h, p) {
  const b = nolBidang(); let bonus = 0; if (!h) return {b, bonus, total: 0};
  (h.tugas || []).forEach((t) => { if (t.ok) b[t.kat in b ? t.kat : 'kerja'] += xpTugas(t); });
  const v = nilaiHari(h, p);
  if (v.airOk) b.tubuh += 15;
  b.tubuh += Math.min(24, Math.floor((h.langkah || 0) / 1000) * 2);
  if (h.tidur) b.tubuh += 5;
  if (h.uang && typeof xpUangHari === 'function') b.finansial += xpUangHari(h);
  if (h.mood) bonus += 5;
  if (h.bersih) bonus += 15;
  const kb = (h.tugas || []).filter((t) => t.rid); if (kb.length > 2 && kb.every((t) => t.ok)) bonus += 20;
  if (h.istirahat) bonus += 20; else if (v.ada && v.p >= .8) bonus += v.p >= 1 ? 70 : 40;
  return {b, bonus, total: Object.values(b).reduce((x, y) => x + y, 0) + bonus};
}

// ---------- hari bersih ----------
// Jawabannya tersimpan di tiap hari: h.bersih = 1 (bersih) atau 0 (kepleset). Hari yang lupa diisi dilewati, bukan dianggap gagal.
const jamBersih = (p) => { if (p.bersih && p.bersih.jam) return p.bersih.jam; const t = keMenit(p.tidur || '23:00'); return t < 300 ? '22:00' : keJam(Math.max(1080, t - 120)); };
function hitungBersih(semua, p, kini, menit, beres) {
  const b = p.bersih, r = {aktif: !!(b && b.mulai && !b.mati), n: 0, terbaik: 0, total: 0, jatuh: 0, tJatuh: '', belum: [], jam: jamBersih(p), kini: undefined}; if (!r.aktif) return r;
  let jalan = 0, akhir = geser(b.mulai, -1);
  Object.keys(semua).filter((t) => t >= b.mulai && t <= kini && semua[t].bersih !== undefined).sort().forEach((t) => { akhir = t; if (semua[t].bersih) { jalan++; r.total++; r.terbaik = Math.max(r.terbaik, jalan); } else { jalan = 0; r.jatuh++; r.tJatuh = t; } });
  if (b.lewat > akhir) akhir = b.lewat; r.n = jalan; r.kini = (semua[kini] || {}).bersih; for (let t = geser(akhir, 1); t < kini && r.belum.length < 60; t = geser(t, 1)) r.belum.push(t);
  r.bangkit = r.jatuh - (r.jatuh && !jalan ? 1 : 0); r.status = r.kini === 1 ? 'sudah' : r.kini === 0 ? 'jatuh' : menit >= keMenit(r.jam) || (beres && menit >= 1080) ? 'buka' : 'kunci'; return r;
}
const tingkatApi = (n) => Math.max(0, Math.min(12, Math.floor(n / 10)));

// ---------- karakter ----------
const XP_MIMPI = 150; // satu mimpi yang tercapai
const butuh = (lv) => 100 + 30 * (lv - 1);
function levelDari(xp) { let lv = 1, sisa = xp; while (sisa >= butuh(lv)) { sisa -= butuh(lv); lv++; } return {lv, isi: sisa, perlu: butuh(lv), p: sisa / butuh(lv)}; }
const wujudDari = (lv) => { let i = 0; WUJUD.forEach((w, k) => { if (lv >= w.lv) i = k; }); return i; };
const levelSifat = (xp) => { const lv = Math.floor(Math.sqrt(xp / 40)) + 1, a = 40 * (lv - 1) ** 2, b = 40 * lv ** 2; return {lv, p: (xp - a) / (b - a), sisa: b - xp}; };
function karakter(semua, p) {
  const b = nolBidang(); let xp = 0;
  Object.values(semua).forEach((h) => { const x = xpHari(h, p); xp += x.total; for (const k in b) b[k] += x.b[k]; });
  (p.mimpi || []).forEach((m) => { if (m.ok) { xp += XP_MIMPI; b[m.kat in b ? m.kat : 'karya'] += XP_MIMPI; } });
  if (p.uang && typeof xpUangCapai === 'function') { const u = xpUangCapai(p.uang); xp += u; b.finansial += u; }
  const L = levelDari(xp); return {xp, ...L, wujud: wujudDari(L.lv), b};
}

// ---------- kota Tujuan Hidup ----------
// Tiga hal menghias kota: ide yang ditulis menumbuhkan bunga, tugas yang selesai menambah pohon, lampu, dan pondok, mimpi yang tercapai menjadi bangunan.
const BANGUNAN = {tubuh: ['kincir', 'rumah_pohon', 'kolam'], kerja: ['bengkel', 'menara_jam', 'menara_taman'], karya: ['studio', 'panggung', 'galeri'], belajar: ['perpustakaan', 'observatorium', 'mercusuar'], relasi: ['kafe', 'air_mancur', 'bianglala'], finansial: ['roti', 'pasar', 'vila'], mental: ['rumah_kaca', 'gazebo', 'pemandian'], spiritual: ['pohon_harapan', 'pendopo', 'gerbang']};
const NAMA_B = {kincir: 'Kincir Angin', rumah_pohon: 'Rumah Pohon', kolam: 'Kolam Biru', bengkel: 'Bengkel Kerja', menara_jam: 'Menara Jam', menara_taman: 'Menara Taman', studio: 'Studio Lukis', panggung: 'Panggung Senja', galeri: 'Galeri Kubah', perpustakaan: 'Perpustakaan', observatorium: 'Observatorium', mercusuar: 'Mercusuar', kafe: 'Kafe Teman', air_mancur: 'Air Mancur', bianglala: 'Bianglala', roti: 'Toko Roti', pasar: 'Pasar Pagi', vila: 'Rumah Impian', rumah_kaca: 'Rumah Kaca', gazebo: 'Taman Hening', pemandian: 'Pemandian Hangat', pohon_harapan: 'Pohon Harapan', pendopo: 'Pendopo Sunyi', gerbang: 'Gerbang Cahaya'};
// bangunan untuk mimpi baru: sesuai bidangnya dulu, lalu bidang lain yang petaknya masih kosong
function pilihBangunan(mimpi, kat) { const pakai = new Set(mimpi.map((m) => m.g).filter(Boolean)); for (const k of [kat, ...Object.keys(BANGUNAN)]) for (const g of BANGUNAN[k] || []) if (!pakai.has(g)) return g; return ''; }
const butuhHias = (i) => Math.round(Math.pow(i + 1, 1.42)); // tugas ke berapa yang memunculkan hiasan ke-i
function isiKota(semua, p) {
  const m = p.mimpi || [], tugas = Object.values(semua).reduce((a, h) => a + (h.tugas || []).filter((x) => x.ok).length, 0), jadi = m.filter((x) => x.ok); let hias = 0; while (hias < 66 && butuhHias(hias) <= tugas) hias++;
  return {ide: m.length, tugas, jadi: jadi.length, hias, bunga: Math.min(40, m.length * 2), bangunan: jadi.map((x) => x.g).filter(Boolean), berikut: butuhHias(hias) - tugas, ramai: Math.min(1, jadi.length / 12 + hias / 160)};
}

// ---------- kartu harian ----------
// Satu kartu per hari dari 50, dengan tujuh tingkat. Peluangnya ditulis di sini dan ditampilkan apa adanya di aplikasi.
// Jaminan: paling lama 10 bungkus untuk Super Rare ke atas, 60 untuk Mythos ke atas, 150 untuk Beyond.
const TINGKAT = [null, {k: 'C', n: 'Common', p: 42}, {k: 'R', n: 'Rare', p: 27}, {k: 'SR', n: 'Super Rare', p: 16}, {k: 'E', n: 'Epic', p: 8.5}, {k: 'L', n: 'Legendary', p: 4}, {k: 'M', n: 'Mythos', p: 1.8}, {k: 'B', n: 'Beyond', p: .7}];
const JAMIN = [[7, 150], [6, 60], [3, 10]];
// kartu yang sudah ada tidak boleh berpindah nomor: yang tersimpan di tiap hari adalah nomornya. Kartu baru selalu di belakang
const TK_KARTU = Array(21).fill(2).concat(Array(16).fill(1), Array(6).fill(4), [5, 5, 5, 6, 6, 7, 7], Array(11).fill(1), Array(9).fill(2), Array(6).fill(3), Array(5).fill(4), Array(4).fill(5), [6, 6, 6, 7, 7]);
[2, 4, 8, 14, 15, 16, 18, 19, 20].forEach((i) => { TK_KARTU[i] = 3; });
const KARTU_K = 89; // tidak pernah keluar dari bungkus: hanya untuk yang menamatkan 30 Hari Ditempa di level Penuh
const koleksi = (semua) => { const r = {}; Object.keys(semua).sort().forEach((t) => { [semua[t].kartu, ...(semua[t].kartu2 || [])].forEach((k) => { if (k !== undefined) (r[k] = r[k] || []).push(t); }); }); return r; };
// berapa bungkus sejak terakhir mendapat tingkat tertentu ke atas
function sejak(semua, kini, tk) { let n = 0; for (const t of Object.keys(semua).filter((x) => x < kini && semua[x].kartu !== undefined).sort().reverse()) { if ([semua[t].kartu, ...(semua[t].kartu2 || [])].some((k) => TK_KARTU[k] >= tk)) break; n++; } return n; }
function ambilKartu(semua, kini, {acak = Math.random, min = 1} = {}) {
  const P = koleksi(semua), L = (tk) => TK_KARTU.map((x, i) => x === tk && i !== KARTU_K ? i : -1).filter((i) => i >= 0), baru = (tk) => L(tk).filter((i) => !P[i]); if (min === 1) for (const [tk, n] of JAMIN) if (sejak(semua, kini, tk) >= n - 1) { min = tk; break; }
  const W = TINGKAT.map((T, tk) => !T || tk < min ? 0 : T.p), total = W.reduce((a, b) => a + b, 0); let r = acak() * total, tk = W.findIndex((w) => (r -= w) < 0); if (tk < 1) tk = 7;
  const lalu = new Set(Array.from({length: 7}, (_, i) => (semua[geser(kini, -i - 1)] || {}).kartu)); let C = baru(tk); // kartu yang belum dimiliki didahulukan
  if (!C.length) C = L(tk).filter((i) => !lalu.has(i)); if (!C.length) C = L(tk); return C[Math.floor(acak() * C.length)];
}

const MEDALI = [
  {id: 'awal', k: 'perunggu', n: 'Langkah pertama', d: 'Selesaikan 1 tugas', t: 1, v: (r) => r.tugas},
  {id: 'hijau1', k: 'perunggu', n: 'Hari hijau', d: 'Satu hari berwarna hijau', t: 1, v: (r) => r.hijau},
  {id: 'hijau7', k: 'perak', n: 'Tujuh hijau', d: '7 hari hijau, tidak harus berurutan', t: 7, v: (r) => r.hijau},
  {id: 'hijau30', k: 'emas', n: 'Sebulan hijau', d: '30 hari hijau', t: 30, v: (r) => r.hijau},
  {id: 'tugas100', k: 'emas', n: 'Seratus beres', d: '100 tugas selesai', t: 100, v: (r) => r.tugas},
  {id: 'kaki', k: 'perak', n: 'Kaki kuat', d: 'Capai target langkah 7 kali', t: 7, v: (r) => r.kaki},
  {id: 'air', k: 'perak', n: 'Gelas penuh', d: 'Capai target air 7 kali', t: 7, v: (r) => r.air},
  {id: 'tidur', k: 'emas', n: 'Tidur nyenyak', d: 'Tidur 7 jam atau lebih, 7 malam', t: 7, v: (r) => r.tidur},
  {id: 'bangkit', k: 'rubi', n: 'Bangkit lagi', d: 'Hari hijau tepat sesudah hari merah', t: 1, v: (r) => r.bangkit},
  {id: 'biru', k: 'perak', n: 'Berani istirahat', d: 'Tandai 1 hari istirahat', t: 1, v: (r) => r.biru},
  {id: 'fokus', k: 'emas', n: 'Tenggelam', d: '300 menit di mode Fokus', t: 300, v: (r) => r.fokus},
  {id: 'naga', k: 'rubi', n: 'Sisik Naga', d: 'Temukan kartu Mythos Naga Fajar', t: 1, v: (r) => +!!r.P[46]},
  {id: 'phoenix', k: 'rubi', n: 'Bulu Phoenix', d: 'Temukan kartu Mythos Phoenix', t: 1, v: (r) => +!!r.P[47]},
  {id: 'semesta', k: 'pelangi', n: 'Inti Semesta', d: 'Temukan kartu Beyond Gifargo Semesta', t: 1, v: (r) => +!!r.P[48]},
  {id: 'waktu', k: 'pelangi', n: 'Penjaga Waktu', d: 'Temukan kartu Beyond Gerbang Waktu', t: 1, v: (r) => +!!r.P[49]},
  {id: 'tempa', k: 'pelangi', n: 'Ditempa', d: 'Selesaikan campaign 30 Hari Ditempa', t: 1, v: (r) => +r.tempa},
  {id: 'otak', k: 'pelangi', n: 'Seratus Buku', d: 'Selesaikan campaign Big Brain Time', t: 100, v: (r) => r.buku},
  {id: 'ombak', k: 'limited', n: 'Penakluk Ombak', d: 'Selesaikan 30 Hari Ditempa di level Penuh, dari hari pertama sampai terakhir', t: 1, v: (r) => +r.penuh},
  {id: 'utuh', k: 'pelangi', n: 'Manusia utuh', d: 'Kedelapan bidang mencapai level 3', t: 8, v: (r) => r.utuh}
];
function rekap(semua, p, kini) {
  const r = {tugas: 0, hijau: 0, kuning: 0, merah: 0, biru: 0, kaki: 0, air: 0, tidur: 0, bangkit: 0, fokus: 0, utuh: 0};
  const k = Object.keys(semua).sort(); let lalu = '', tLalu = '';
  k.forEach((t) => {
    const h = semua[t], v = nilaiHari(h, p), w = warnaHari(h, p, kapanDari(t, kini));
    r.tugas += (h.tugas || []).filter((x) => x.ok).length; r.kaki += +!!v.kakiOk; r.air += +!!v.airOk; r.tidur += +((h.tidur || 0) >= 7); r.fokus += h.fokus || 0;
    if (w) r[w]++;
    if (w === 'hijau' && lalu === 'merah' && geser(tLalu, 1) === t) r.bangkit++;
    lalu = w; tLalu = t;
  });
  r.P = koleksi(semua); const T0 = (p.camp || {}).tempa0, T1 = (p.camp || {}).tempa || {}; r.tempa = !!(T1.selesai || T0); r.penuh = !!((T1.selesai && T1.lv === 'penuh') || (T0 && T0.lv === 'penuh')); r.buku = (((p.camp || {}).otak || {}).buku || []).length;
  const c = karakter(semua, p); r.utuh = Object.values(c.b).filter((x) => levelSifat(x).lv >= 3).length;
  return r;
}

// ---------- tugas ----------
const idBaru = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
const cocokRutin = (r, tgl) => r.hari.includes(hariKe(tgl)) && !(r.mulai && tgl < r.mulai);
const dariRutin = (r) => ({id: idBaru(), rid: r.id, n: r.n, kat: r.kat, jam: r.jam || '', menit: r.menit || 25, ok: false, ...(r.cek ? {cat: {t: r.ct || '', cek: r.cek.map((n, i) => ({i: 'c' + i, n, ok: false}))}} : {})});
// tugas pada satu tanggal, ditambah rutinitas yang belum dituliskan ke hari itu
function tugasHari(semua, p, tgl, kini) {
  const h = semua[tgl] || {}, t = [...(h.tugas || [])];
  if (tgl >= kini && !h.mulai) (p.rutin || []).forEach((r) => { if (cocokRutin(r, tgl) && !t.some((x) => x.rid === r.id) && !(h.lewati || []).includes(r.id)) t.push({...dariRutin(r), id: 'r:' + r.id, bayang: true}); });
  return urut(t);
}
const urut = (t) => [...t].sort((a, b) => (a.jam || '99') < (b.jam || '99') ? -1 : (a.jam || '99') > (b.jam || '99') ? 1 : 0);
// satu tugas berikutnya: yang jamnya sudah dekat dulu, lalu yang tanpa jam, lalu yang masih jauh
function berikutnya(t, menitKini) {
  const s = t.filter((x) => !x.ok), J = urut(s.filter((x) => x.jam)), B = s.filter((x) => !x.jam);
  if (J.length && keMenit(J[0].jam) <= menitKini + 30) return J[0];
  return B[0] || J[0] || null;
}
function kelebihan(t, menitKini, tidur) {
  let akhir = keMenit(tidur); if (akhir < 300) akhir += 1440;
  const sisa = Math.max(0, akhir - menitKini), perlu = t.filter((x) => !x.ok).reduce((a, x) => a + x.menit, 0);
  if (perlu <= sisa) return null;
  const geserkan = t.filter((x) => !x.ok && !x.jam && !x.rid).sort((a, b) => b.menit - a.menit)[0];
  return geserkan ? {perlu, sisa, t: geserkan} : null;
}

// ---------- membaca kalimat ----------
const KATA = {nol: 0, satu: 1, dua: 2, tiga: 3, empat: 4, lima: 5, enam: 6, tujuh: 7, delapan: 8, sembilan: 9, sepuluh: 10, sebelas: 11};
const TEBAK = {
  tubuh: /\b(gym|lari|jalan kaki|jalan pagi|jalan sore|jalan santai|jogging|olahraga|sepeda|renang|yoga|pilates|futsal|basket|badminton|stretching|peregangan|dokter|vitamin|obat|tidur|makan|sarapan|mandi|run|running|walk|walking|jog|workout|exercise|swim|swimming|bike|cycling|stretch|doctor|vitamins?|medicine|sleep|eat|breakfast|lunch|dinner|shower|push-ups?|sit-ups?|squats?)\b/,
  karya: /\b(edit|editing|konten|reels?|desain|design|gambar|naskah|script|skrip|nulis|menulis|shooting|syuting|foto|video|lagu|musik|komik|carousel|podcast|caption|posting|upload|rekam|kasting|casting|novel|content|write a script|film|filming|photos?|song|music|comic|post|upload|record|drawing|draw|paint|publish)\b/,
  belajar: /\b(belajar|baca|membaca|buku|kursus|kelas|latihan|kuliah|riset|hafal|inggris|english|chart|learn|study|read|reading|books?|course|class|practice|lecture|research|memorize)\b/,
  spiritual: /\b(sholat|salat|shalat|ngaji|mengaji|ibadah|gereja|misa|pura|vihara|doa|berdoa|dzikir|zikir|tahajud|sedekah|syukur|bersyukur|puasa|pray|prayer|worship|church|mosque|temple|quran|bible|fasting|gratitude|charity)\b/,
  finansial: /\b(tabung|nabung|menabung|tabungan|investasi|tagihan|bayar|cicilan|anggaran|budget|keuangan|uang|gaji|pajak|asuransi|invoice|dana darurat|savings?|save money|invest|investment|bills?|pay|installment|finance|money|salary|tax|taxes|insurance|expenses|emergency fund)\b/,
  mental: /\b(jurnal|journaling|terapi|konseling|psikolog|meditasi|napas|healing|me time|detoks|relaksasi|afirmasi|journal|therapy|counseling|psychologist|meditate|meditation|breathe|breathing|detox|relax|affirmations?)\b/,
  relasi: /\b(mama|papa|ibu|ayah|bapak|keluarga|adik|kakak|pacar|istri|suami|anak|teman|nongkrong|telepon|telpon|ulang tahun|kondangan|jenguk|mom|mum|dad|mother|father|family|sister|brother|girlfriend|boyfriend|wife|husband|kids?|child|friends?|call|birthday|wedding|visit)\b/
};
const tebakBidang = (s) => { s = s.toLowerCase(); for (const k in TEBAK) if (TEBAK[k].test(s)) return k; return 'kerja'; };
// kalimat Inggris: penanda waktunya diganti dulu ke bentuk Indonesia, lalu dibaca dengan aturan yang sama
const HARI_EN = {sunday: 'minggu', monday: 'senin', tuesday: 'selasa', wednesday: 'rabu', thursday: 'kamis', friday: 'jumat', saturday: 'sabtu', sun: 'minggu', mon: 'senin', tue: 'selasa', tues: 'selasa', wed: 'rabu', thu: 'kamis', thur: 'kamis', thurs: 'kamis', fri: 'jumat', sat: 'sabtu'}, BLN_EN = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december'];
const ANGKA_EN = {one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12};
function bacaEn(t) {
  const h = Object.keys(HARI_EN).sort((a, b) => b.length - a.length).join('|'), b = BLN_EN.map((x) => `${x}|${x.slice(0, 3)}`).join('|') + '|sept', bl = (x) => BULAN[BLN_EN.findIndex((y) => y.startsWith(x.toLowerCase().slice(0, 3)))], jam = (j, m, w) => { j = +j; w = w.toLowerCase()[0]; if (w === 'p' && j < 12) j += 12; if (w === 'a' && j === 12) j = 0; return ` ${dua(j)}:${m || '00'} `; };
  let s = ` ${t.trim()} `; s = s.replace(new RegExp(`\\b(at)\\s+(${Object.keys(ANGKA_EN).join('|')})\\b|\\b(${Object.keys(ANGKA_EN).join('|')})\\b(?=\\s*(?:am|pm|a\\.m|p\\.m|min|hour|o'clock))`, 'gi'), (x, a, c, d) => c ? `at ${ANGKA_EN[c.toLowerCase()]}` : ANGKA_EN[d.toLowerCase()]);
  s = s.replace(/\b(?:at\s+)?noon\b/gi, ' 12:00 ').replace(/\b(?:at\s+)?midnight\b/gi, ' 00:00 ').replace(/\b(?:at\s+)?half\s+past\s+(\d{1,2})\b/gi, 'at $1:30').replace(/\b(?:at\s+|by\s+)?(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm|a\.m\.?|p\.m\.?)(?![a-z])/gi, (x, j, m, w) => jam(j, m, w)).replace(/\b(?:at\s+)?(\d{1,2})(?:[:.](\d{2}))?\s*(?:o'clock\s*)?in the (morning|afternoon|evening)\b/gi, (x, j, m, w) => jam(j, m, /morning/i.test(w) ? 'a' : 'p')).replace(/\bat\s+(\d{1,2})(?:[:.](\d{2}))?(?:\s*o'clock)?(?:\s+tonight)?(?!\s*(?:min|hour|\d))\b/gi, (x, j, m) => /tonight/i.test(x) ? jam(j, m, 'p') : m || +j > 6 || +j === 0 || /\b(morning|breakfast)\b/i.test(t) ? jam(j, m, +j < 12 && /\b(night|evening|dinner)\b/i.test(t) ? 'p' : 'x') : jam(j, m, 'p'));
  s = s.replace(/\bhalf an hour\b/gi, '30 menit').replace(/\b(\d+)\s*(?:minutes?|mins?)\b/gi, '$1 menit').replace(/\b(?:an?|1)\s+hour\b/gi, '60 menit').replace(/\b(\d+)(?:\.(\d))?\s*(?:hours?|hrs?)\b/gi, (x, a, c) => `${Math.round((+a + (c ? +c / 10 : 0)) * 60)} menit`).replace(/\bfor\s+(?=\d+ menit)/gi, ' ');
  s = s.replace(/\b(?:every\s+week\s*days?|on\s+weekdays|weekdays)\b/gi, 'setiap hari kerja').replace(/\b(?:every\s*day|daily|every\s+(?:morning|night|evening))\b/gi, 'setiap hari').replace(new RegExp(`\\bevery\\s+((?:${h})s?(?:\\s*(?:,|and|&)?\\s*(?:${h})s?)*)\\b`, 'gi'), (x, a) => 'setiap ' + a.replace(new RegExp(`\\b(${h})s?\\b`, 'gi'), (y, z) => HARI_EN[z.toLowerCase()]).replace(/\band\b/gi, 'dan'));
  s = s.replace(/\b(?:the\s+)?day after tomorrow\b/gi, 'lusa').replace(/\btomorrow\b/gi, 'besok').replace(/\bnext week\b/gi, 'minggu depan').replace(/\b(?:today|now|later|tonight|this (?:morning|afternoon|evening))\b/gi, ' ').replace(new RegExp(`\\b(?:on\\s+)?(?:the\\s+)?(\\d{1,2})(?:st|nd|rd|th)?\\s+(?:of\\s+)?(${b})\\b`, 'gi'), (x, d, a) => ` ${d} ${bl(a)} `).replace(new RegExp(`\\b(?:on\\s+)?(${b})\\s+(\\d{1,2})(?:st|nd|rd|th)?\\b(?![:.]\\d)`, 'gi'), (x, a, d) => ` ${d} ${bl(a)} `).replace(new RegExp(`\\b(?:on\\s+|next\\s+|this\\s+)?(${h})\\b`, 'gi'), (x, a) => /^(sun|sat|wed|mon)$/i.test(a) && !/^\s*(on|next|this)/i.test(x) ? x : ` ${HARI_EN[a.toLowerCase()]} `);
  return s.replace(/\b(?:please|remind me to|i (?:need|have|want) to|i must|i should|don't forget to)\b/gi, ' ').replace(/\s+(?:at|on|for|by)\s*$/i, ' ');
}
function baca(teks, kini, en = typeof bahasaKu === 'function' && bahasaKu() === 'en') {
  let s = ` ${(en ? bacaEn(teks) : teks).trim()} `, L; const r = {tgl: kini, jam: '', menit: 25, ulang: null};
  s = s.replace(/\bdua belas\b/gi, '12'); s = s.replace(new RegExp(`\\b(${Object.keys(KATA).join('|')})\\b(?=\\s*(jam|menit|pagi|siang|sore|malam))|(?<=\\b(?:jam|pukul|setengah)\\s)(${Object.keys(KATA).join('|')})\\b`, 'gi'), (m) => KATA[m.toLowerCase()]);
  const ambil = (re, f) => { const m = re.exec(s); if (m) { s = s.slice(0, m.index) + ' ' + s.slice(m.index + m[0].length); f(m); return true; } return false; };
  const setJam = (j, m, w) => { j = +j; m = +(m || 0); w = (w || '').toLowerCase(); if (j > 24 || m > 59) return; if (w === 'pagi') { if (j === 12) j = 0; } else if (w === 'siang') { if (j < 6) j += 12; } else if (w === 'sore') { if (j < 12) j += 12; } else if (w === 'malam') { if (j === 12) j = 0; else if (j > 4 && j < 12) j += 12; } else if (!w && j >= 1 && j <= 6 && !/\b(pagi|subuh|sarapan|morning|breakfast)\b/i.test(teks)) j += 12; else if (!w && j >= 7 && j <= 11 && /\b(malam|night|evening|tonight|dinner)\b/i.test(teks)) j += 12; r.jam = `${dua(j % 24)}:${dua(m)}`; };
  ambil(/\b(?:jam|pukul)?\s*setengah\s+(\d{1,2})\s*(pagi|siang|sore|malam)?\b/i, (m) => { const j = +m[1] - 1; setJam(j < 1 ? 12 : j, 30, m[2]); })
  || ambil(/\b(?:jam|pukul|pk\.?)\s*(\d{1,2})(?:[.:](\d{2}))?(?:\s*(pagi|siang|sore|malam))?\b/i, (m) => setJam(m[1], m[2], m[3] || (m[1].length === 2 && m[1][0] === '0' ? 'pagi' : '')))
  || ambil(/(?<![\d.,])(\d{1,2})[.:](\d{2})(?![\d.,])(?:\s*(pagi|siang|sore|malam))?/i, (m) => setJam(m[1], m[2], m[3] || (+m[1] === 12 ? 'tetap' : 'pagi')));
  ambil(/\b(\d+)\s*(?:menit|mnt)\b/i, (m) => { r.menit = Math.min(600, Math.max(5, +m[1])); }) || ambil(/\b(\d+)(?:[.,](\d))?\s*jam\b/i, (m) => { r.menit = Math.min(600, Math.round((+m[1] + (m[2] ? +m[2] / 10 : 0)) * 60)); }) || ambil(/\bsejam\b/i, () => { r.menit = 60; });
  const nh = "(senin|selasa|rabu|kamis|jum'?at|sabtu|minggu|ahad)", keHari = (x) => { x = x.toLowerCase().replace("'", ''); if (x === 'ahad') return 0; return HARI.findIndex((y) => y.toLowerCase() === x); };
  if (!ambil(/\b(?:tiap|setiap)\s+hari\s+kerja\b/i, () => { r.ulang = [1, 2, 3, 4, 5]; }) && !ambil(new RegExp(`\\b(?:tiap|setiap)\\s+(?:hari\\s+)?(${nh}(?:\\s*(?:,|dan|&)?\\s*${nh})*)\\b`, 'i'), (m) => { r.ulang = [...new Set((m[1].match(new RegExp(nh, 'gi')) || []).map(keHari))].sort(); }) && !ambil(/\b(?:(?:tiap|setiap)\s+hari|tiap\s+pagi|setiap\s+pagi|tiap\s+malam|setiap\s+malam)\b/i, () => { r.ulang = [0, 1, 2, 3, 4, 5, 6]; })) {
    const [y, bl] = kini.split('-').map(Number), depan = (d) => { let t = iso(d); if (t < kini) { d.setFullYear(d.getFullYear() + 1); t = iso(d); } return t; };
    ambil(/\b(?:hari\s+ini|sekarang|nanti)\b/i, () => {}) || ambil(/\bbesok\b/i, () => { r.tgl = geser(kini, 1); }) || ambil(/\blusa\b/i, () => { r.tgl = geser(kini, 2); })
    || ambil(/\bminggu\s+depan\b/i, () => { r.tgl = geser(kini, 7); })
    || ambil(new RegExp(`\\b(?:tanggal\\s+|tgl\\.?\\s+)?(\\d{1,2})\\s+(${BULAN.map((b) => `${b}|${b.slice(0, 3)}`).join('|')}|agt|ags)\\b(?:\\s+(20\\d{2}))?`, 'i'), (m) => { const b = m[2].toLowerCase(), i = /^ag/.test(b) ? 7 : BULAN.findIndex((x) => x.toLowerCase().startsWith(b.slice(0, 3))); r.tgl = m[3] ? iso(new Date(+m[3], i, +m[1], 12)) : depan(new Date(y, i, +m[1], 12)); })
    || ambil(/\b(?:tanggal|tgl\.?)\s+(\d{1,2})\b/i, (m) => { let d = new Date(y, bl - 1, +m[1], 12); if (iso(d) < kini) d = new Date(y, bl, +m[1], 12); r.tgl = iso(d); })
    || ambil(new RegExp(`\\b(?:hari\\s+)?${nh}\\b`, 'i'), (m) => { r.tgl = geser(kini, (keHari(m[1]) - hariKe(kini) + 7) % 7); });
  }
  s = s.replace(/\b(ingatkan aku|ingetin aku|tolong|aku harus|aku mau|saya harus|harus)\b/gi, ' ').replace(/\s+/g, ' ').replace(/^[\s,.;:-]+|[\s,.;:-]+$/g, '').replace(/^(?:untuk|buat|ada)\s+(?=\S)/i, '').replace(/\s+(?:di|pada|untuk|selama|dan)$/i, '');
  r.n = s ? s[0].toUpperCase() + s.slice(1) : ''; r.kat = tebakBidang(teks); return r;
}

if (typeof module !== 'undefined') module.exports = {BANGUNAN, NAMA_B, pilihBangunan, isiKota, butuhHias, TINGKAT, TK_KARTU, KARTU_K, sejak, ambilKartu, koleksi, XP_MIMPI, hitungBersih, jamBersih, tingkatApi, HARI, BULAN, BIDANG, WUJUD, MEDALI, iso, keTgl, geser, hariKe, selisih, keMenit, keJam, targetAir, kapanDari, xpTugas, nilaiHari, warnaHari, xpHari, butuh, levelDari, wujudDari, levelSifat, karakter, rekap, tugasHari, berikutnya, kelebihan, baca, tebakBidang, cocokRutin, dariRutin, urut};
