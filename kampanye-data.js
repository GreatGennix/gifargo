// KAMPANYE: dua tantangan besar. Semua hitungannya dibaca dari catatan harian, jadi bisa diuji dengan node (uji/mesin.js).
// Nama, cerita, dan gambarnya dibuat untuk GIFARGO.
const LEVEL_T = {
  pemula: {n: 'Pemula', s: 'Mulai 10 repetisi dan 1 km, naik pelan sampai 50 repetisi dan 5 km', r: [10, 50], k: [1, 5]},
  pejuang: {n: 'Pejuang', s: 'Mulai 30 repetisi dan 3 km, sampai 100 repetisi dan 10 km', r: [30, 100], k: [3, 10]},
  penuh: {n: 'Penuh', s: '100 repetisi dan 10 km sejak hari pertama', r: [100, 100], k: [10, 10]}
};
const HARI_T = 30, NYAWA = 3;
// empat quest untuk hari ke-n. Tiap hari ketujuh adalah hari pulih, supaya otot sempat memperbaiki diri
function questTempa(n, lv) {
  if (n % 7 === 0) return [{q: 'pulih1', n: 'Jalan santai 20 menit', menit: 20}, {q: 'pulih2', n: 'Peregangan 10 menit', menit: 10}, {q: 'pulih3', n: 'Minum air sampai target', menit: 5}, {q: 'pulih4', n: 'Tidur paling lambat jam 23.00', menit: 5}];
  const L = LEVEL_T[lv] || LEVEL_T.pemula, u = Math.min(1, (n - 1) / (HARI_T - 1)), r = Math.round((L.r[0] + (L.r[1] - L.r[0]) * u) / 5) * 5, k = Math.round((L.k[0] + (L.k[1] - L.k[0]) * u) * 2) / 2, set = r <= 20 ? 2 : r <= 50 ? 4 : 5, m = Math.max(5, Math.round(r / 8 / 5) * 5);
  return [{q: 'dorong', n: `Push-up ${r} kali`, menit: m, set, tiap: Math.ceil(r / set)}, {q: 'perut', n: `Sit-up ${r} kali`, menit: m, set, tiap: Math.ceil(r / set)}, {q: 'jongkok', n: `Squat ${r} kali`, menit: m, set, tiap: Math.ceil(r / set)}, {q: 'lari', n: `Lari atau jalan cepat ${String(k).replace('.', ',')} km`, menit: Math.max(10, Math.round(k * 9 / 5) * 5), km: k}];
}
// membaca semua hari sejak campaign dimulai. Nyawa berkurang untuk tiap hari yang terlewat; terlewat lagi saat nyawanya habis mengulang hitungan
function hitungTempa(semua, C, kini, geserHari) {
  const r = {aktif: !!(C && C.mulai && !C.berhenti), hari: 0, nyawa: NYAWA, ulang: 0, usai: '', kini: 0, dari: C ? C.mulai : '', peta: []}; if (!r.aktif || kini < C.mulai) return {...r, n: 1};
  for (let t = C.mulai, i = 0; t <= kini && i < 800; t = geserHari(t, 1), i++) {
    const Q = ((semua[t] || {}).tugas || []).filter((x) => x.camp === 'tempa'), ok = Q.length >= 4 && Q.every((x) => x.ok); if (r.usai) break;
    if (ok) { r.hari++; r.peta.push(1); if (r.hari >= HARI_T) r.usai = t; } else if (t < kini) { if (r.nyawa > 0) { r.nyawa--; r.peta.push(0); } else { r.ulang++; r.hari = 0; r.nyawa = NYAWA; r.peta = []; r.dari = geserHari(t, 1); } }
    if (t === kini) r.kini = Q.length ? Q.filter((x) => x.ok).length / Q.length : 0;
  }
  r.n = Math.min(HARI_T, r.hari + (r.kini === 1 ? 0 : 1)); return r;
}
// ---------- Big Brain Time ----------
const BUKU_T = 100, TONGGAK = [[25, 4], [50, 5], [75, 6], [100, 7]];
const JENIS_B = {buku: 'Buku', komik: 'Komik', audio: 'Audiobook'};
const kalimatN = (s) => (s.match(/[^.!?\n]+[.!?]*/g) || []).filter((x) => (x.match(/[\p{L}\p{N}]+/gu) || []).length >= 3).length;
const kunciBuku = (b) => `${b.j}|${b.p}`.toLowerCase().replace(/[^\p{L}\p{N}|]+/gu, '');
// memeriksa satu buku. Mengembalikan alasan kalau belum sah, atau teks kosong kalau sah
function periksaBuku(b, ada, kini) {
  if (!(b.j || '').trim()) return 'Tulis judulnya dulu.'; if (!(b.p || '').trim()) return 'Tulis nama penulisnya.'; if (kini.slice(0, 4) !== '2027') return 'Hitungannya dibuka 1 Januari 2027.';
  if (b.t === 'audio' ? !(b.m >= 180) : !(b.h >= 100)) return b.t === 'audio' ? 'Audiobook dihitung mulai 3 jam, setara 100 halaman.' : 'Bukunya dihitung mulai 100 halaman.';
  const n = kalimatN(b.r || ''); if (n < 3) return `Ringkasannya baru ${n} kalimat. Butuh 3 kalimat, masing-masing minimal 3 kata.`; if (ada.some((x) => x.id !== b.id && kunciBuku(x) === kunciBuku(b))) return 'Buku ini sudah kamu catat.'; if (ada.filter((x) => x.id !== b.id && x.tgl === kini).length >= 3) return 'Paling banyak 3 buku sehari. Simpan yang ini untuk besok.'; return '';
}
const lajuBuku = (jml, kini, sel) => { const sisaH = Math.max(1, sel(kini < '2027-01-01' ? '2027-01-01' : kini, '2028-01-01')), sisa = Math.max(0, BUKU_T - jml); return {sisa, sisaH, pekan: Math.ceil(sisa / (sisaH / 7) * 10) / 10}; };
if (typeof module !== 'undefined') module.exports = {LEVEL_T, HARI_T, NYAWA, questTempa, hitungTempa, BUKU_T, TONGGAK, JENIS_B, kalimatN, periksaBuku, lajuBuku, kunciBuku};
