// node uji/mesin.js
const M = require('../mesin.js'); let gagal = 0; const cek = (n, a, b) => { const x = JSON.stringify(a), y = JSON.stringify(b); if (x !== y) { gagal++; console.log('GAGAL', n, 'dapat', x, 'harusnya', y); } };
const K = '2026-12-29'; // Selasa
const B = (t) => { const r = M.baca(t, K); return [r.n, r.tgl, r.jam, r.menit, r.ulang, r.kat]; };
cek('kamis', B('rapat Kamis jam 3'), ['Rapat', '2026-12-31', '15:00', 25, null, 'kerja']);
cek('besok', B('besok jam 9 edit reels 45 menit'), ['Edit reels', '2026-12-30', '09:00', 45, null, 'karya']);
cek('tiap hari', B('jalan kaki tiap hari jam 6 pagi 30 menit'), ['Jalan kaki', K, '06:00', 30, [0,1,2,3,4,5,6], 'tubuh']);
cek('tiap senin', B('gym setiap senin, rabu dan jumat jam 18.30 1 jam'), ['Gym', K, '18:30', 60, [1,3,5], 'tubuh']);
cek('setengah', B('jam setengah delapan malam telepon mama'), ['Telepon mama', K, '19:30', 25, null, 'relasi']);
cek('kata', B('aku harus baca buku besok jam tujuh malam selama dua jam'), ['Baca buku', '2026-12-30', '19:00', 120, null, 'belajar']);
cek('tanggal', B('dokter 5 Januari jam 10'), ['Dokter', '2027-01-05', '10:00', 25, null, 'tubuh']);
cek('tgl', B('bayar listrik tanggal 3'), ['Bayar listrik', '2027-01-03', '', 25, null, 'finansial']);
cek('14.30', B('meeting tim 14.30'), ['Meeting tim', K, '14:30', 25, null, 'kerja']);
cek('hari sama', B('selasa kirim laporan'), ['Kirim laporan', K, '', 25, null, 'kerja']);
cek('polos', B('beli kopi'), ['Beli kopi', K, '', 25, null, 'kerja']);
cek('12 malam', B('upload video jam 12 malam'), ['Upload video', K, '00:00', 25, null, 'karya']);
cek('hari kerja', B('cek email setiap hari kerja jam 9'), ['Cek email', K, '09:00', 25, [1,2,3,4,5], 'kerja']);
cek('kosong', B('besok jam 9')[0], '');
cek('minggu depan', B('review proposal minggu depan').slice(0,2), ['Review proposal', '2027-01-05']);
// badan
cek('air contoh', M.targetAir({berat: 60, tinggi: 168, umur: 30, jk: 'l', langkah: 10000}), 1900);
cek('air kosong', M.targetAir({}), 2000); cek('air batas', M.targetAir({berat: 150, tinggi: 190, umur: 20, langkah: 20000}), 3000);
// warna
const P = {langkah: 10000}, T = (n, ok) => Array.from({length: n}, (_, i) => ({id: i, n: 'x', kat: 'kerja', menit: 25, ok: i < ok}));
cek('hijau', M.warnaHari({tugas: T(8, 6), air: 2000, langkah: 10000}, P), 'hijau'); cek('kuning', M.warnaHari({tugas: T(8, 4)}, P), 'kuning'); cek('merah', M.warnaHari({tugas: T(8, 1)}, P), 'merah');
cek('hari ini belum merah', M.warnaHari({tugas: T(8, 1)}, P, true), ''); cek('biru', M.warnaHari({tugas: T(8, 1), istirahat: true}, P), 'biru'); cek('kosong', M.warnaHari({mulai: true, tugas: []}, P), ''); cek('koreksi', M.warnaHari({tugas: T(3, 0), warna: 'hijau'}, P), 'hijau');
cek('depan', M.warnaHari({tugas: T(2, 0)}, P, 'depan'), '');
// xp dan level
cek('xp', M.xpHari({tugas: T(3, 3), air: 2000, langkah: 10000, tidur: 7, mood: 4}, P), {b: {tubuh: 40, kerja: 60, karya: 0, belajar: 0, relasi: 0, finansial: 0, mental: 0, spiritual: 0}, bonus: 75, total: 175});
cek('lv1', M.levelDari(99).lv, 1); cek('lv2', M.levelDari(100).lv, 2); cek('lv5', M.levelDari(580).lv, 5); cek('lv50', M.levelDari(40180).lv, 50); cek('wujud', [1, 4, 5, 12, 22, 35, 50].map(M.wujudDari), [0, 0, 1, 2, 3, 4, 5]);
// berikutnya
const t = [{id: 1, jam: '15:00', menit: 25}, {id: 2, jam: '', menit: 25}, {id: 3, jam: '09:00', menit: 25, ok: true}];
cek('tanpa jam dulu', M.berikutnya(t, 600).id, 2); cek('jam dekat', M.berikutnya(t, 880).id, 1); cek('habis', M.berikutnya([], 600), null);
cek('kelebihan', M.kelebihan([{id: 1, menit: 200, jam: ''}, {id: 2, menit: 60, jam: ''}], 1200, '23:00').t.id, 1); cek('cukup', M.kelebihan([{id: 1, menit: 60, jam: ''}], 1200, '23:00'), null);
cek('rutin', M.tugasHari({}, {rutin: [{id: 'a', n: 'Lari', kat: 'tubuh', hari: [2], menit: 30}]}, K, K).length, 1); cek('rutin beda hari', M.tugasHari({}, {rutin: [{id: 'a', n: 'Lari', kat: 'tubuh', hari: [3], menit: 30}]}, K, K).length, 0);
cek('bangkit', M.rekap({'2027-01-01': {tugas: T(8, 1)}, '2027-01-02': {tugas: T(8, 8), air: 2000}}, P, '2027-01-03').bangkit, 1);
// hari bersih
const D = require('../bersih-data.js'), PB = {langkah: 10000, tidur: '23:00', bersih: {mulai: '2027-01-01'}}, HB = (o) => Object.fromEntries(Object.entries(o).map(([k, v]) => [`2027-01-${k}`, {bersih: v}])), hb = (o, t, m = 1300) => { const r = M.hitungBersih(HB(o), PB, `2027-01-${t}`, m); return [r.n, r.terbaik, r.total, r.status, r.belum.length]; };
cek('bersih mulai', hb({}, '01', 600), [0, 0, 0, 'kunci', 0]); cek('bersih malam', hb({}, '01'), [0, 0, 0, 'buka', 0]); cek('bersih tiga', hb({'01': 1, '02': 1, '03': 1}, '03'), [3, 3, 3, 'sudah', 0]);
cek('jatuh lalu bangkit', hb({'01': 1, '02': 1, '03': 0, '04': 1}, '04'), [1, 2, 3, 'sudah', 0]); cek('lupa dua hari', hb({'01': 1}, '04'), [1, 1, 1, 'buka', 2]); cek('jam buka', M.jamBersih({tidur: '23:00'}), '21:00'); cek('jam buka begadang', M.jamBersih({tidur: '01:30'}), '22:00');
cek('malam lebih awal kalau beres', M.hitungBersih({}, PB, '2027-01-01', 1090, true).status, 'buka'); cek('siang tetap terkunci', M.hitungBersih({}, PB, '2027-01-01', 900, true).status, 'kunci'); cek('lewati', M.hitungBersih(HB({'01': 1}), {...PB, bersih: {mulai: '2027-01-01', lewat: '2027-01-03'}}, '2027-01-04', 1300).belum.length, 0);
cek('125 julukan', D.JULUKAN.length, 125); cek('julukan unik', new Set(D.JULUKAN.map((x) => x[0])).size, 125); cek('kalimat unik', new Set(D.JULUKAN.map((x) => x[1])).size, 125); cek('12 rank', D.RANK.length, 12); cek('rank tiap 10', [0, 9, 10, 29, 30, 99, 119, 120, 400].map(D.rankKe), [0, 0, 1, 2, 3, 9, 11, 12, 12]); cek('13 warna', D.API.length, 13); cek('tingkat', [1, 9, 10, 99, 125, 400].map(M.tingkatApi), [0, 0, 1, 9, 12, 12]);
// delapan bidang, mimpi, kota, dan kartu
cek('delapan bidang', Object.keys(M.BIDANG).length, 8); cek('tebak bidang baru', ['nabung 100 ribu', 'sholat subuh', 'tulis jurnal'].map((x) => B(x)[5]), ['finansial', 'spiritual', 'mental']); cek('tiga bangunan tiap bidang', Object.values(M.BANGUNAN).map((x) => x.length).join(''), '33333333'); cek('semua bangunan bernama', Object.values(M.BANGUNAN).flat().filter((x) => !M.NAMA_B[x]).length, 0);
const MP = []; for (let i = 0; i < 26; i++) MP.push({id: i, kat: 'belajar', g: M.pilihBangunan(MP, 'belajar')}); cek('bangunan pertama sesuai bidang', MP.slice(0, 3).map((x) => x.g), M.BANGUNAN.belajar); cek('24 bangunan tidak berulang', new Set(MP.slice(0, 24).map((x) => x.g)).size, 24); cek('sesudah 24 menjadi balon', MP[24].g, '');
cek('kota kosong', M.isiKota({}, {}), {ide: 0, tugas: 0, jadi: 0, hias: 0, bunga: 0, bangunan: [], berikut: 1, ramai: 0}); const KT = M.isiKota({a: {tugas: T(9, 6)}}, {mimpi: [{id: 1, g: 'kincir', ok: '2027-01-02'}, {id: 2, g: 'vila', ok: ''}]}); cek('kota tumbuh', [KT.ide, KT.tugas, KT.jadi, KT.bunga, KT.bangunan.join(), KT.hias > 1], [2, 6, 1, 4, 'kincir', true]); cek('hiasan tidak melewati batas', M.isiKota({a: {tugas: T(2000, 2000)}}, {}).hias, 66);
cek('mimpi memberi XP ke bidangnya', M.karakter({}, {mimpi: [{kat: 'mental', ok: '2027-01-02'}, {kat: 'karya', ok: ''}]}).b, {tubuh: 0, kerja: 0, karya: 0, belajar: 0, relasi: 0, finansial: 0, mental: M.XP_MIMPI, spiritual: 0});
// kartu harian: jaminan ditepati, semua kartu bisa keluar, dan kartu yang sama tidak datang lagi dalam tujuh hari
{ let bh = 11; const acak = () => { bh = (bh * 16807) % 2147483647; return bh / 2147483647; }; const HK = {}; let ulang = 0, sr = 0, my = 0, by = 0, mSR = 0, mM = 0, mB = 0; for (let i = 0; i < 400; i++) { const t = M.geser('2027-01-01', i), k = M.ambilKartu(HK, t, {acak}); for (let j = 1; j <= 7; j++) if ((HK[M.geser(t, -j)] || {}).kartu === k && M.TK_KARTU.filter((x) => x === M.TK_KARTU[k]).length > 7) ulang++; HK[t] = {kartu: k}; const tk = M.TK_KARTU[k]; sr = tk >= 3 ? 0 : sr + 1; my = tk >= 6 ? 0 : my + 1; by = tk >= 7 ? 0 : by + 1; mSR = Math.max(mSR, sr); mM = Math.max(mM, my); mB = Math.max(mB, by); }
  cek('kartu tidak berulang dalam 7 hari', ulang, 0); cek('89 kartu bisa keluar', Object.keys(M.koleksi(HK)).length, 89); cek('kartu khusus campaign tidak pernah keluar', !!M.koleksi(HK)[M.KARTU_K], false); cek('Super Rare paling lama 10 bungkus', mSR < 10, true); cek('Mythos paling lama 60 bungkus', mM < 60, true); cek('Beyond paling lama 150 bungkus', mB < 150, true); cek('hadiah campaign menepati tingkat minimal', Array.from({length: 200}, () => M.TK_KARTU[M.ambilKartu({}, '2027-02-01', {acak, min: 5})]).every((x) => x >= 5), true); cek('jumlah kartu per tingkat', [1, 2, 3, 4, 5, 6, 7].map((k) => M.TK_KARTU.filter((x) => x === k).length), [27, 21, 15, 11, 7, 5, 4]); }
// suasana kota: lima karnaval, hujan tidak bertabrakan dengan acara, hari nasional, dan malam
{ const Z = require('../suasana.js'), H = Array.from({length: 365}, (_, i) => M.geser('2027-01-01', i)), nm = new Set(); let tabrak = 0, malam = 0; H.forEach((t) => { for (let m = 0; m < 1440; m += 15) { const s = Z.suasana(t, m); if (s.acara) nm.add(s.acara); if (s.hujan > .05 && s.acara && s.acara !== 'sunyi') tabrak++; if (m === 1320 && ['jakarta', 'newyork', 'tokyo'].includes(s.langit)) malam++; } });
  cek('lima karnaval', ['pasar', 'lampion', 'balon', 'sirkus', 'bunga'].every((x) => nm.has(x)), true); cek('hujan tidak menabrak acara', tabrak, 0); cek('setiap malam ada kota, kecuali Nyepi', malam, 364); cek('17 Agustus berparade', Z.suasana('2027-08-17', 540).acara, 'parade'); cek('Nyepi sunyi', Z.suasana('2027-03-08', 1230).acara, 'sunyi'); }
// campaign: nyawa, pengulangan, dan syarat buku
{ const K = require('../kampanye-data.js'), buat = (pola) => { const o = {}; [...pola].forEach((c, i) => { o[M.geser('2027-01-01', i)] = {tugas: [1, 2, 3, 4].map((q) => ({camp: 'tempa', q, ok: c === '1' || (c === '~' && q < 4)}))}; }); return o; }, C = {mulai: '2027-01-01', lv: 'pemula'}, H = (p) => K.hitungTempa(buat(p), C, M.geser('2027-01-01', p.length - 1), M.geser);
  cek('30 hari lurus tamat', !!H('1'.repeat(30)).usai, true); const a = H('110110110' + '1'); cek('tiga hari terlewat memakan tiga nyawa', [a.nyawa, a.hari, a.ulang], [0, 7, 0]); const b = H('1101101100' + '1'); cek('terlewat lagi mengulang dari awal', b.ulang, 1); cek('tiga dari empat quest belum dihitung', H('~1').hari, 1); cek('hari ketujuh pulih', K.questTempa(7, 'penuh')[0].q, 'pulih1'); cek('level penuh 100 sejak hari pertama', K.questTempa(1, 'penuh')[0].n, 'Push-up 100 kali'); cek('pemula mulai 10', K.questTempa(1, 'pemula')[0].n, 'Push-up 10 kali');
  const bk = {id: 'x', j: 'Judul', p: 'Penulis', t: 'buku', h: 120, r: 'Buku ini tentang laut. Aku suka tokohnya. Akhirnya bikin aku berpikir.'}; cek('buku sah', K.periksaBuku(bk, [], '2027-02-01'), ''); cek('99 halaman ditolak', K.periksaBuku({...bk, h: 99}, [], '2027-02-01') !== '', true); cek('audiobook 3 jam sah', K.periksaBuku({...bk, t: 'audio', h: 0, m: 180}, [], '2027-02-01'), ''); cek('judul sama ditolak', K.periksaBuku(bk, [{...bk, id: 'y', j: 'JUDUL'}], '2027-02-01') !== '', true); cek('sebelum 2027 ditolak', K.periksaBuku(bk, [], '2026-12-31') !== '', true); cek('dua kalimat ditolak', K.periksaBuku({...bk, r: 'Buku ini tentang laut. Aku suka tokohnya.'}, [], '2027-02-01') !== '', true); }
// membaca kalimat Inggris
{ const e = (s) => { const r = M.baca(s, '2027-03-10', true); return [r.n, r.tgl, r.jam, r.menit, r.ulang && r.ulang.length]; }; cek('EN jam dan hari', e('meeting Thursday 3 pm'), ['Meeting', '2027-03-11', '15:00', 25, null]); cek('EN lusa dan lama', e('write script day after tomorrow for 1.5 hours'), ['Write script', '2027-03-12', '', 90, null]); cek('EN kebiasaan', e('read a book every day at 9pm for 30 minutes'), ['Read a book', '2027-03-10', '21:00', 30, 7]); cek('EN tanggal', e('dinner with mom on 12 April at 7'), ['Dinner with mom', '2027-04-12', '19:00', 25, null]); cek('tengah hari', M.baca('makan 12.00', '2027-03-10').jam, '12:00'); }
cek('365', M.selisih('2027-01-01', '2028-01-01'), 365);
console.log(gagal ? `${gagal} gagal` : 'semua lolos'); process.exit(gagal ? 1 : 0);
