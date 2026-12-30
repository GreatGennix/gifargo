// SUASANA: jadwal kota yang mengikuti jam dan tanggal sungguhan. Tidak menyentuh layar, jadi bisa diuji dengan node.
// Malam: 18.00 sampai 05.30, garis langitnya bergantian tiap malam. Hujan: satu atau dua kali sehari. Karnaval: lima macam tiap minggu. Hari nasional: parade.
const LANGIT_K = [['jakarta', 'Jakarta'], ['newyork', 'New York'], ['tokyo', 'Tokyo']];
// hari 0 Minggu. jam dalam menit
const KARNAVAL = {
  pasar: {n: 'Pasar Malam', s: 'Komidi putar, bianglala, dan jajanan', h: 3, a: 1110, b: 1350}, lampion: {n: 'Festival Lampion', s: 'Lampion naik pelan ke langit', h: 5, a: 1095, b: 1380},
  balon: {n: 'Festival Balon Udara', s: 'Balon warna-warni di atas kota', h: 6, a: 390, b: 690}, sirkus: {n: 'Sirkus Keliling', s: 'Tenda besar, kapal ayun, lampu sorot', h: 6, a: 990, b: 1350}, bunga: {n: 'Karnaval Bunga', s: 'Mobil hias dan kelopak yang jatuh', h: 0, a: 480, b: 780}
};
// Hari libur nasional 2027 dari SKB 3 Menteri (setneg.go.id), ditambah hari nasional yang tanggalnya tetap. Idulfitri dan Iduladha masih menunggu sidang isbat.
// j: parade, lampion, cahaya, bunga, atau sunyi (Nyepi: lampu kota padam, bintangnya yang menyala)
const NASIONAL = {
  '01-01': ['Tahun Baru 2027', 'parade'], '01-05': ['Isra Mikraj', 'cahaya'], '02-06': ['Tahun Baru Imlek', 'lampion'], '03-08': ['Hari Suci Nyepi', 'sunyi'], '03-10': ['Idulfitri', 'cahaya'], '03-11': ['Idulfitri', 'cahaya'], '03-26': ['Wafat Yesus Kristus', 'cahaya'], '03-28': ['Paskah', 'bunga'], '04-21': ['Hari Kartini', 'parade'], '05-01': ['Hari Buruh', 'parade'], '05-02': ['Hari Pendidikan Nasional', 'parade'], '05-06': ['Kenaikan Yesus Kristus', 'cahaya'], '05-17': ['Iduladha', 'cahaya'], '05-20': ['Hari Raya Waisak', 'lampion'], '06-01': ['Hari Lahir Pancasila', 'parade'], '06-06': ['Tahun Baru Islam', 'cahaya'], '08-15': ['Maulid Nabi', 'cahaya'], '08-17': ['Hari Kemerdekaan', 'parade'], '10-28': ['Hari Sumpah Pemuda', 'parade'], '11-10': ['Hari Pahlawan', 'parade'], '12-22': ['Hari Ibu', 'bunga'], '12-25': ['Hari Natal', 'cahaya'], '12-26': ['Isra Mikraj', 'cahaya'], '12-31': ['Malam Tahun Baru', 'kembang']
};
const WAKTU_N = {parade: [[360, 1350]], lampion: [[1080, 1380]], cahaya: [[1080, 1380]], bunga: [[450, 1050]], sunyi: [[0, 1440]], kembang: [[1080, 1440]]};
const benihTgl = (t, n) => { let h = 2166136261 ^ n; for (const c of t) h = Math.imul(h ^ c.charCodeAt(0), 16777619); h = Math.imul(h ^ (h >>> 15), 2246822507); return ((h ^ (h >>> 13)) >>> 0) / 4294967296; };
// nama hari nasional pada satu tanggal
const nasional = (t) => { const x = NASIONAL[t.slice(5)]; return x && (t.startsWith('2027') || t === '2026-12-31' || /^(04-21|05-01|05-02|06-01|08-17|10-28|11-10|12-22|12-25|12-31|01-01)$/.test(t.slice(5))) ? {n: x[0].replace(' 2027', t.startsWith('2027') ? ' 2027' : ''), j: x[1]} : null; };
// semua acara dalam sehari: [mulai, selesai, jenis, kunci, nama]
function acaraHari(t) {
  const N = nasional(t), d = new Date(...t.split('-').map((x, i) => i === 1 ? x - 1 : +x), 12).getDay(), L = []; if (N) WAKTU_N[N.j].forEach(([a, b]) => L.push({a, b, j: N.j, n: N.n, nas: true}));
  Object.entries(KARNAVAL).forEach(([k, K]) => { if (K.h === d && !L.some((x) => x.a < K.b && K.a < x.b)) L.push({a: K.a, b: K.b, j: k, n: K.n, s: K.s}); }); return L.sort((x, y) => x.a - y.a);
}
function hujanHari(t) {
  const A = acaraHari(t), bl = +t.slice(5, 7), n = bl >= 11 || bl <= 3 ? 2 : 1, C = [[330, 420], [540, 625], [790, 900], [930, 1040], [1170, 1290], [1310, 1430]].filter(([a, b]) => !A.some((x) => x.a < b + 25 && a < x.b + 25)), L = [];
  for (let i = 0; i < n && C.length; i++) { const [a, b] = C.splice(Math.floor(benihTgl(t, i + 1) * C.length), 1)[0], g = Math.round(benihTgl(t, i + 9) * 24); L.push({a: a + g, b: b + g - 10, k: .7 + .3 * benihTgl(t, i + 5)}); } return L.sort((x, y) => x.a - y.a);
}
const NAMA_S = {parade: 'Parade', lampion: 'Festival Lampion', cahaya: 'Malam Cahaya', bunga: 'Karnaval Bunga', sunyi: 'Kota beristirahat', kembang: 'Kembang api'};
const langitMalam = (t, m) => { const [y, b, d] = t.split('-').map(Number), n = Math.floor(Date.UTC(y, b - 1, d) / 864e5) - (m < 720 ? 1 : 0); return LANGIT_K[((n % 3) + 3) % 3]; };
const gelapKota = (m) => m >= 1065 || m < 345;
// keadaan kota pada satu tanggal dan menit
function suasana(t, m) {
  const A = acaraHari(t).find((x) => m >= x.a && m < x.b) || null, H = hujanHari(t); let hujan = 0, pelangi = 0;
  H.forEach((x) => { if (m >= x.a && m <= x.b) hujan = Math.max(hujan, x.k * Math.min(1, (m - x.a + 2) / 8, (x.b - m + 2) / 10)); if (m > x.b && m < x.b + 25 && !gelapKota(m)) pelangi = Math.min(1, (m - x.b) / 3, (x.b + 25 - m) / 6); });
  return {acara: A ? A.j : '', nama: A ? A.n : '', nas: !!(A && A.nas), hujan: Math.round(hujan * 10) / 10, pelangi: Math.round(pelangi * 10) / 10, langit: A && A.j === 'sunyi' ? '' : langitMalam(t, m)[0], arak: !!A && (A.j === 'parade' ? (m >= 420 && m < 660) || (m >= 900 && m < 1090) : A.j === 'bunga'), kembang: !!A && ((A.j === 'parade' && m >= 1140 && m < 1320) || (A.j === 'kembang' && m >= 1110) || (A.j === 'parade' && t.slice(5) === '01-01' && m < 60))};
}
// jadwal hari ini untuk dibaca orang
function jadwalKota(t) {
  const N = nasional(t), L = [...acaraHari(t).map((x) => ({a: x.a, b: x.b, j: x.j, n: x.n, s: x.s || NAMA_S[x.j]})), ...hujanHari(t).map((x) => ({a: x.a, b: x.b, j: 'hujan', n: x.a >= 1065 ? 'Hujan malam' : x.a < 660 ? 'Hujan pagi' : x.a < 900 ? 'Hujan siang' : 'Hujan sore', s: 'Pelan, lalu reda'}))];
  if (!N || N.j !== 'sunyi') L.push({a: 1080, b: 1770, j: 'malam', n: `Lampu kota ${langitMalam(t, 1200)[1]}`, s: 'Sampai matahari terbit'}); return L.sort((x, y) => x.a - y.a);
}
if (typeof module !== 'undefined') module.exports = {KARNAVAL, NASIONAL, suasana, acaraHari, hujanHari, jadwalKota, nasional, langitMalam, benihTgl};
