// APP: keadaan, tindakan, dan perayaan. Gambarnya ada di layar.js.
const S = {memuat: true, galat: '', contoh: false, profil: {}, hari: {}, lihat: 'hari', tgl: '', bulan: '', kal: 'bulan', bidang: '', dlg: null, fokus: null, mulai: null, daftar: false, tawar: '', lm: 'skin', titikJeli: {}, hlm: {}, atur: false, drp: false, urung: null, pling: null, gacha: null, metafora: null, tahanKota: '', kotaSim: null, buka: 'cat', nantiKartu: '', jamC: +new Date(2027, 4, 27, 13, 20), get pemilik() { return SIMPAN.pemilik; }};
const AWAL = {nama: '', bangun: '06:00', tidur: '23:00', sapa: '07:00', jk: 'l', langkah: 10000, tema: 'burgundy', bahasa: 'id', lagu: 'london', keras: .4, efek: true, get rutin() { return []; }, get mimpi() { return []; }, get medali() { return []; }, lvl: 1};
const TEMA = [{id: 'burgundy', n: 'Burgundy'}, {id: 'silver', n: 'Silver Pearl'}, {id: 'black', n: 'Metallic Black'}, {id: 'ocean', n: 'Ocean Wave'}, {id: 'emerald', n: 'Emerald Teal'}, {id: 'aurora', n: 'Tirai Aurora'}, {id: 'laut', n: 'Laut Bintang'}, {id: 'sakura', n: 'Senja Sakura'}, {id: 'kabin', n: 'Kabin Hangat'}];
const LAYAR = ['hari', 'tujuan', 'kalender', 'badan', 'tahun', 'karakter', 'setelan', 'bersih'];

const kini = () => S.contoh ? new Date(S.jamC) : new Date(), tglKini = () => iso(kini()), menitKini = () => { const d = kini(); return d.getHours() * 60 + d.getMinutes(); };
const e = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));

// ---------- mencatat ----------
function hariTulis(t = tglKini()) {
  const h = S.hari[t] || (S.hari[t] = {}); if (!h.tugas) h.tugas = [];
  if (t === tglKini() && !h.mulai) { (S.profil.rutin || []).forEach((r) => { if (cocokRutin(r, t) && !h.tugas.some((x) => x.rid === r.id) && !(h.lewati || []).includes(r.id)) h.tugas.push(dariRutin(r)); }); h.mulai = true; }
  return h;
}
function catat(t = tglKini()) { if (!S.contoh) SIMPAN.tulis('h-' + t, S.hari[t]); cekNaik(); gambar(); }
function catatProfil() { if (!S.contoh) SIMPAN.tulis('profil', S.profil); try { localStorage.setItem('gifargo-tema', S.profil.tema); localStorage.setItem('gifargo-bahasa', S.profil.bahasa); } catch {} gambar(); }
// rutinitas di hari depan baru dituliskan saat disentuh
function cari(t, id) { const h = hariTulis(t); let x = h.tugas.find((y) => y.id === id || 'r:' + y.rid === id); if (!x && id.startsWith('r:')) { const r = (S.profil.rutin || []).find((y) => 'r:' + y.id === id); if (r) { x = dariRutin(r); h.tugas.push(x); } } return x; }

// ---------- perayaan ----------
const antreRaya = []; let sedangRaya = false;
let noRaya = 0; function raya(o) { o.k = 'ry' + ++noRaya; if (S.tahanRaya) { S.tahanRaya.push(o); return; } antreRaya.push(o); if (!sedangRaya) lanjutRaya(); }
function lanjutRaya() { const o = antreRaya.shift(); if (!o) { sedangRaya = false; S.raya = null; gambar(); return; } sedangRaya = true; const api = o.j === 'bersih', rank = api && o.n % JEDA_RANK === 0 && o.n <= 12 * JEDA_RANK, sepuluh = api && (o.n % 10 === 0 || o.n === 125); setTimeout(() => { S.raya = o; gambar(); if (rank) { setTimeout(() => getar([20, 40, 60]), 950); setTimeout(PESTA.besar, 980); } BUNYI.main(rank ? 'rank' : api ? (sepuluh ? 'warna' : 'api') : o.j === 'naik' || o.j === 'skin' ? 'naik' : 'tuntas'); if (!api) { PESTA.besar(); setTimeout(() => gerak(o.j === 'hijau' ? 'menari' : 'tinju'), 500); } else if (sepuluh && !rank) setTimeout(PESTA.besar, 500); setTimeout(() => { const b = document.querySelector('.raya .gelap'); if (b) b.focus({preventScroll: true}); }, 60); }, api ? 120 : 650); }
function cekNaik() {
  cekCampaign();
  const p = S.profil, c = karakter(S.hari, p), t = tglKini(), h = S.hari[t]; let simpan = false;
  if (h && !h.raya && !h.istirahat && nilaiHari(h, p).p >= .8 && (h.tugas || []).length) { h.raya = true; if (!S.contoh) SIMPAN.tulis('h-' + t, h); raya({j: 'hijau'}); }
  if (c.lv > (p.lvl || 1)) { const a = wujudDari(p.lvl || 1); p.lvl = c.lv; simpan = true; raya({j: 'naik', lv: c.lv, baru: c.wujud > a ? c.wujud : null}); if (c.wujud > a && !(p.gaya || {}).skin) setTimeout(() => gerak('putar'), 900); }
  if (cekRankB(c)) simpan = true;
  const r = rekap(S.hari, p, t), punya = p.medali || (p.medali = []); MEDALI.forEach((m) => { if (!punya.includes(m.id) && m.v(r) >= m.t) { punya.push(m.id); simpan = true; if (!S.tahanRaya) setelahPesta(() => pling(`Medali baru: ${m.n}`, m.d, `<img src="img/medali/${m.id}.webp" alt="">`, {lama: 3400}), antreRaya.length || sedangRaya ? 5200 : 1300); } });
  // skin dari medali dan hari bersih dirayakan sekali. Skin level sudah ikut perayaan naik level
  const j = S.jelajah; S.jelajah = false; const K = kunciKu(); S.jelajah = j; const ada = SKIN.filter((s) => !s.s.lv && K.skin(s.s)).map((s) => s.id); if (!p.buka) { p.buka = ada; if (ada.length) simpan = true; } else ada.forEach((id) => { if (!p.buka.includes(id)) { p.buka.push(id); simpan = true; const s = SKIN.find((x) => x.id === id).s; if (s.kartu === undefined && !s.camp) raya({j: 'skin', id}); } });
  if (simpan && !S.contoh) SIMPAN.tulis('profil', p);
}
// pop-up kecil menunggu warga selesai bersorak dan pop-up sebelumnya pergi, jadi tidak ada yang tertutup atau terlewat
const setelahPesta = (f, tunda = 1300) => setTimeout(function cek() { if (LANSKAP.warga.aktif || S.pling) setTimeout(cek, 250); else f(); }, tunda);
const gerak = (n) => { if (window.TOKOH) TOKOH.aksi(n); if (/lompat|tinju|menari/.test(n)) LANSKAP.sorak(n === 'menari' ? 3 : 1.3); }, getar = (x) => { if (S.profil.efek !== false && navigator.vibrate) try { navigator.vibrate(x); } catch {} };
// pantulan jeli: memipih, melar, lalu tenang
const kenyal = (el, k = 1, delay = 0, dx = 0) => { if (!el || !el.animate || matchMedia('(prefers-reduced-motion:reduce)').matches) return; const s = (a, b, x = 0) => ({transform: `translateX(${x * dx}px) scale(${1 + a * k}, ${1 + b * k})`}); el.animate([{...s(.05, -.13), offset: 0}, {...s(.15, -.17, 1), offset: .13}, {...s(-.11, .15, .4), offset: .32}, {...s(.075, -.08, -.3), offset: .5}, {...s(-.04, .045), offset: .67}, {...s(.018, -.02), offset: .83}, {...s(0, 0), offset: 1}], {duration: 720, delay, easing: 'ease-out'}); };
// riak cahaya dari titik yang disentuh, di dalam kotaknya
const riak = (el, x, y) => { if (!el || matchMedia('(prefers-reduced-motion:reduce)').matches) return; requestAnimationFrame(() => requestAnimationFrame(() => { if (!el.isConnected) return; const i = document.createElement('i'); i.className = 'rik'; i.style.left = x + 'px'; i.style.top = y + 'px'; el.append(i); setTimeout(() => i.remove(), 700); })); };
const goyang = (el) => { if (el && el.animate) el.animate([0, -6, 5, -3, 2, 0].map((x) => ({transform: `translateX(${x}px)`})), {duration: 380}); };
const PESTA = (() => {
  let cv, x, P = [], r = 0; const tenang = matchMedia('(prefers-reduced-motion:reduce)');
  const siap = () => { if (!cv) { cv = document.createElement('canvas'); cv.className = 'pesta'; cv.setAttribute('aria-hidden', 'true'); document.body.append(cv); x = cv.getContext('2d'); } const d = Math.min(2, devicePixelRatio || 1); cv.width = innerWidth * d; cv.height = innerHeight * d; x.setTransform(d, 0, 0, d, 0, 0); };
  const warna = () => { const g = getComputedStyle(document.documentElement); return [g.getPropertyValue('--x').trim(), g.getPropertyValue('--g').trim(), '#FFFFFF', '#FFD98A', '#3DDC97']; };
  function tebar(cx, cy, n, v, bentuk = null) { if (tenang.matches) return; siap(); const W = warna(); for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, k = v * (.35 + Math.random() * .8); P.push({x: cx, y: cy, vx: Math.cos(a) * k, vy: Math.sin(a) * k - v * .45, s: 2.5 + Math.random() * 4.5, w: W[i % W.length], u: Math.random() * 6, vu: (Math.random() - .5) * .3, l: 1, d: .012 + Math.random() * .012, b: bentuk ?? i % 3}); } if (!r) r = requestAnimationFrame(putar); }
  function putar() { x.clearRect(0, 0, innerWidth, innerHeight); P = P.filter((p) => p.l > 0 && p.y < innerHeight + 30); P.forEach((p) => { p.vx *= .985; p.vy = p.vy * .985 + .16; p.x += p.vx; p.y += p.vy; p.u += p.vu; p.l -= p.d; x.save(); x.globalAlpha = Math.min(1, p.l * 2); x.translate(p.x, p.y); x.rotate(p.u); x.fillStyle = p.w; if (p.b === 0) { x.beginPath(); x.arc(0, 0, p.s * .6, 0, 6.3); x.fill(); } else if (p.b === 1) x.fillRect(-p.s, -p.s * .4, p.s * 2, p.s * .8); else { x.beginPath(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, q = i % 2 ? p.s * .4 : p.s * 1.3; x.lineTo(Math.sin(a) * q, -Math.cos(a) * q); } x.fill(); } x.restore(); }); r = P.length ? requestAnimationFrame(putar) : 0; if (!r) x.clearRect(0, 0, innerWidth, innerHeight); }
  const plus = (cx, cy, xp) => { if (!(xp > 0)) return; const s = document.createElement('span'); s.className = 'plus'; s.textContent = `+${xp} XP`; s.style.left = `${Math.max(40, Math.min(innerWidth - 40, cx))}px`; s.style.top = `${cy}px`; document.body.append(s); setTimeout(() => s.remove(), 1300); };
  return {tetes: (x0, y0) => tebar(x0, y0, 14, 5, 0), kecil: (el, xp) => { const b = el && el.getBoundingClientRect(); if (!b) return; const cx = b.left + b.width / 2, cy = b.top + b.height / 2; tebar(cx, cy, 22, 6); plus(cx, cy, xp); }, plus: (x0, y0, xp) => plus(x0, y0, xp), besar: () => { [[.5, .42, 90], [.22, .5, 45], [.78, .5, 45]].forEach(([a, b, n], i) => setTimeout(() => tebar(innerWidth * a, innerHeight * b, n, 13), i * 220)); }};
})();
let jamKabar = 0; function kabari(s, urung) { S.kabar = s; if (!urung) S.urung = null; gambar(); clearTimeout(jamKabar); jamKabar = setTimeout(() => { S.kabar = ''; S.urung = null; gambar(); }, urung ? 6000 : 3800); }

// ---------- tindakan (data-a pada tombol) ----------
const XPd = (f, el) => { const t = tglKini(), a = xpHari(S.hari[t], S.profil).total; f(); const b = xpHari(S.hari[t], S.profil).total; return b - a; };
const AKSI = {
  ke: (d) => { S.lihat = d.k; S.depan = 0; S.dlg = null; S.atur = false; S.papan = false; S.titik = 0; S.rk = 0; scrollTo(0, 0); if (!S.contoh) try { history.replaceState(null, '', '#' + d.k); } catch {} if (!d.sunyi) BUNYI.main('klik'); gambar(); },
  centang: (d, el) => { const t = d.t || tglKini(), x = cari(t, d.id); if (!x) return; const a = xpHari(S.hari[t], S.profil).total; x.ok = !x.ok; const b = xpHari(S.hari[t], S.profil).total; if (x.ok) { BUNYI.main('centang'); getar(12); PESTA.kecil(el, b - a); gerak(Math.random() < .5 ? 'lompat' : 'tinju'); const q = el.getBoundingClientRect(); if (t === tglKini()) dampak(x.kat, q.left + q.width / 2, q.top + q.height / 2, S.hari[t].tugas.length > 1 && S.hari[t].tugas.every((y) => y.ok)); } else BUNYI.main('batal'); catat(t); },
  // kotak kebiasaan: menyala dari titik yang disentuh, tetangganya ikut bergoyang
  jeli: (d, el, ev) => {
    if (S.abaikan) { S.abaikan = false; return; } const T = tglLayar(), x = cari(T, d.id); if (!x) return; if (S.atur) { if (x.rid) AKSI.rutin({id: x.rid}); else AKSI.ubah({t: T, id: x.id}); return; } if (S.depan) { kenyal(el, .7); AKSI.ubah({t: T, id: x.id}); return; } const i = +d.i, r = el.getBoundingClientRect(), cx = ev && ev.clientX ? ev.clientX : r.left + r.width / 2, cy = ev && ev.clientY ? ev.clientY : r.top + r.height / 2, a = xpHari(S.hari[T], S.profil).total;
    S.titikJeli[x.rid || x.id] = `${Math.round((cx - r.left) / r.width * 100)}% ${Math.round((cy - r.top) / r.height * 100)}%`; x.ok = !x.ok; const b = xpHari(S.hari[T], S.profil).total, semua = S.hari[T].tugas, penuh = x.ok && semua.every((y) => y.ok), kotak = [...document.querySelectorAll('.jeli .jl')];
    BUNYI.main('jeli', i, x.ok); getar(x.ok ? 14 : 6); kenyal(el, x.ok ? 1 : .55); kotak.forEach((k) => { if (k === el) return; const q = k.getBoundingClientRect(), dx = q.left - r.left, dy = q.top - r.top, j = Math.hypot(dx, dy); if (j < 420) kenyal(k, .34 * (1 - j / 480), j * .28, Math.sign(dx) * 5 * (1 - j / 420)); });
    if (x.ok) { PESTA.tetes(cx, cy); PESTA.plus(cx, r.top, b - a); dampak(x.kat, cx, cy, penuh && semua.length > 1); riak(el, cx - r.left, cy - r.top); if (penuh && semua.length > 1) { setTimeout(() => { BUNYI.main('jeliPenuh'); getar([12, 50, 12, 50, 24]); document.querySelectorAll('.jeli .jl').forEach((k, n) => { kenyal(k, .9, n * 70); const z = k.getBoundingClientRect(); setTimeout(() => PESTA.tetes(z.left + z.width / 2, z.top + z.height / 2), n * 70); }); gerak('menari'); }, 420); } else gerak('lompat'); }
    catat(T);
  },
  tambah: (d, el, ev) => { const i = document.getElementById(d.i || 'masuk'), r = baca(i.value, d.t || tglKini()); if (!r.n) { i.focus(); return; } i.value = ''; tambahkan(r); },
  hapus: (d) => { const x = cari(d.t, d.id), h = hariTulis(d.t); if (x && x.camp === 'tempa') { BUNYI.main('batal'); kabari('Quest campaign tidak bisa dihapus satu per satu. Berhentinya dari halaman campaign.'); return; } if (x && x.camp) (h.lewati = h.lewati || []).push(x.camp); h.tugas = h.tugas.filter((y) => y !== x); if (x && x.rid) (h.lewati = h.lewati || []).push(x.rid); S.dlg = null; catat(d.t); },
  ubah: (d) => { const x = cari(d.t, d.id); S.drp = false; if (x) { S.buka = d.b || 'cat'; S.dlg = {...x, j: 'tugas', t: d.t, id: x.id}; BUNYI.main('klik'); gambar(); } },
  // catatan tugas: tulisan bebas dan daftar centang. Tersimpan sendiri
  lipat: (d) => { S.buka = S.buka === d.k ? '' : d.k; BUNYI.main('geser'); gambar(); },
  cekOk: (d, el) => { const D = S.dlg, x = catTugas(D), q = x.cat.cek.find((y) => y.i === d.i); if (!q) return; q.ok = !q.ok; kenyal(el, .7); getar(8); BUNYI.main(q.ok ? 'ketukCek' : 'batal'); if (q.ok && x.cat.cek.length > 1 && x.cat.cek.every((y) => y.ok) && !x.ok) { PESTA.kecil(el, 0); kabari('Semua langkah beres. Centang tugasnya di atas.'); } catat(D.t); },
  cekHapus: (d) => { const D = S.dlg, x = catTugas(D); x.cat.cek = x.cat.cek.filter((y) => y.i !== d.i); BUNYI.main('batal'); catat(D.t); },
  cekTambah: () => { const D = S.dlg, i = document.getElementById('d-ck'), v = i.value.trim(); if (!v) { i.focus(); return; } const x = catTugas(D); x.cat.cek.push({i: idBaru(), n: v, ok: false}); i.value = ''; BUNYI.main('klik'); catat(D.t); setTimeout(() => { i.focus({preventScroll: true}); const l = document.querySelector('.ckT'); if (l) l.scrollIntoView({block: 'nearest', behavior: 'smooth'}); }, 60); },
  simpanTugas: () => { const f = isian('dlg'), D = S.dlg, x = cari(D.t, D.id); if (!f.n.trim()) { goyang(document.getElementById('d-n')); return; } BUNYI.main('klik'); const baru = {...x, n: f.n.trim(), jam: f.jam, menit: Math.max(5, +f.menit || 25), kat: f.kat}; delete baru.bayang; const h = hariTulis(D.t); if (f.tgl && f.tgl !== D.t) { h.tugas = h.tugas.filter((y) => y !== x); if (x.rid) { (h.lewati = h.lewati || []).push(x.rid); delete baru.rid; } hariTulis(f.tgl).tugas.push(baru); S.dlg = null; catat(D.t); catat(f.tgl); } else { Object.assign(x, baru); S.dlg = null; catat(D.t); } },
  tutup: () => { segeraCat(); const t = document.querySelector('.tirai'); if (t) t.classList.add('pergi'); const D = S.dlg; setTimeout(() => { if (S.dlg === D) { S.dlg = null; gambar(); } }, t ? 150 : 0); }, lanjutRaya: () => lanjutRaya(),
  daftar: () => { S.daftar = !S.daftar; gambar(); },
  air: (d, el) => { const h = hariTulis(), x = XPd(() => { h.air = Math.max(0, (h.air || 0) + +d.n); }); BUNYI.main(+d.n > 0 ? 'air' : 'batal'); if (x > 0) PESTA.kecil(el, x); catat(); },
  langkah: (d, el) => { const h = hariTulis(), x = XPd(() => { h.langkah = Math.max(0, (h.langkah || 0) + +d.n); }); BUNYI.main('langkah'); if (x > 0) PESTA.kecil(el, x); capaiLangkah(h.langkah - +d.n, h.langkah); catat(); },
  istirahat: (d) => { S.dlg = null; const t = d.t || tglKini(), h = hariTulis(t); h.istirahat = !h.istirahat; delete h.warna; BUNYI.main('klik'); catat(t); },
  warna: (d) => { const h = hariTulis(d.t); if (h.warna === d.w || !d.w) delete h.warna; else h.warna = d.w; BUNYI.main('klik'); catat(d.t); },
  hari: (d) => { S.dlg = {j: 'hari', t: d.t}; BUNYI.main('klik'); gambar(); fokusDlg(); },
  pilih: (d) => { S.tgl = d.t; BUNYI.main('klik'); gambar(); },
  bulan: (d) => { if (d.n === '0') { S.tgl = tglKini(); S.bulan = S.tgl.slice(0, 7); } else if (S.kal === 'pekan') { S.tgl = geser(S.tgl, 7 * d.n); S.bulan = S.tgl.slice(0, 7); } else { const [y, m] = S.bulan.split('-').map(Number); S.bulan = iso(new Date(y, m - 1 + +d.n, 1, 12)).slice(0, 7); } gambar(); },
  kal: (d) => { S.kal = d.k; gambar(); }, bidang: (d) => { S.bidang = S.bidang === d.k ? '' : d.k; BUNYI.main('klik'); gambar(); },
  pecah: (d) => { const i = document.getElementById('kecil'), v = i.value.trim(); if (!v) { i.focus(); return; } const x = cari(d.t, d.id); x.urus = 'pecah'; S.dlg = null; hariTulis().tugas.push({id: idBaru(), n: v[0].toUpperCase() + v.slice(1), kat: x.kat, jam: '', menit: 10, ok: false, dari: x.n}); i.value = ''; if (!S.contoh) SIMPAN.tulis('h-' + d.t, S.hari[d.t]); BUNYI.main('klik'); catat(); },
  bawa: (d) => { const x = cari(d.t, d.id); x.urus = 'bawa'; S.dlg = null; hariTulis().tugas.push({id: idBaru(), n: x.n, kat: x.kat, jam: '', menit: x.menit, ok: false}); if (!S.contoh) SIMPAN.tulis('h-' + d.t, S.hari[d.t]); catat(); },
  lepas: (d) => { S.dlg = null; cari(d.t, d.id).urus = 'lepas'; catat(d.t); },
  geserkan: (d) => { S.dlg = null; const h = hariTulis(), x = cari(tglKini(), d.id), b = geser(tglKini(), 1); h.tugas = h.tugas.filter((y) => y !== x); hariTulis(b).tugas.push(x); catat(b); catat(); kabari(`"${x.n}" pindah ke besok`); },
  // mimpi: satu petak di kota disiapkan sejak ditulis, dan bangunannya berdiri saat tercapai
  mimpi: (d, el) => { if (el.tagName === 'FORM') { const i = document.getElementById('mimpiBaru'), v = i.value.trim(); if (!v) { i.focus(); return; } i.value = ''; tambahMimpi(v); return; } bukaDream(d.id); },
  mimpiContoh: (d, el) => tambahMimpi(el.textContent.trim()),
  simpanMimpi: () => { const f = isian('dlg'), x = S.profil.mimpi.find((y) => y.id === S.dlg.id); if (!f.n.trim()) { goyang(document.getElementById('d-n')); return; } x.n = f.n.trim(); if (f.kat !== x.kat && !x.ok) { x.kat = f.kat; x.g = pilihBangunan(S.profil.mimpi.filter((y) => y !== x), x.kat); } S.dlg = null; BUNYI.main('klik'); catatProfil(); },
  mimpiHapus: (d) => { const i = S.profil.mimpi.findIndex((y) => y.id === d.id), x = S.profil.mimpi[i]; S.profil.mimpi.splice(i, 1); S.dlg = null; S.urung = () => { S.profil.mimpi.splice(i, 0, x); catatProfil(); }; BUNYI.main('batal'); kabari(`"${x.n}" dihapus`, true); catatProfil(); },
  mimpiTugas: (d) => { const x = S.profil.mimpi.find((y) => y.id === d.id); S.dlg = null; hariTulis().tugas.push({id: idBaru(), n: x.n, kat: x.kat, jam: '', menit: 25, ok: false}); BUNYI.main('jeli', 3, true); kabari(`"${x.n}" masuk ke tugas hari ini`); catat(); },
  mimpiOk: (d, el) => { const x = S.profil.mimpi.find((y) => y.id === d.id); if (!x) return; S.dlg = null; if (x.ok) { x.ok = ''; BUNYI.main('batal'); kabari('Bangunannya disimpan dulu. Mimpinya tetap ada.'); catatProfil(); return; } mulaiMetafora(x, el); },
  fokus: (d) => { const t = d.id ? cari(tglKini(), d.id) : null, m = t ? Math.min(t.menit, 90) : 25; S.fokus = {id: t ? t.id : '', n: t ? t.n : 'Fokus bebas', total: m * 60, sisa: m * 60, akhir: Date.now() + m * 6e4, jalan: true}; S.dlg = null; BUNYI.main('klik'); ESFOKUS.mulai(); gambar(); },
  fokusJeda: () => { const f = S.fokus; if (f.jalan) { f.sisa = Math.max(0, (f.akhir - Date.now()) / 1000); f.jalan = false; } else { f.akhir = Date.now() + f.sisa * 1000; f.jalan = true; } gambar(); },
  fokusTambah: () => { const f = S.fokus; f.total += 300; f.sisa += 300; f.akhir += 3e5; f.habis = false; if (!f.jalan && f.sisa <= 300) { f.jalan = true; f.akhir = Date.now() + 3e5; } gambar(); },
  fokusUsai: (d) => usaiFokus(d.ok === '1'),
  musik: () => { BUNYI.siap(); MUSIK.saklar(); }, lagu: (d) => { S.profil.lagu = d.k; catatProfil(); MUSIK.putar(d.k); }, sapa: () => SAPA.mulai(), efek: () => { S.profil.efek = S.profil.efek === false; catatProfil(); },
  // tema baru menyebar dari titik yang disentuh
  tema: (d, el, ev) => {
    S.profil.tema = d.k; if (!S.contoh) SIMPAN.tulis('profil', S.profil); try { localStorage.setItem('gifargo-tema', d.k); } catch {} const ganti = pasangTema; BUNYI.main('skin'); if (!document.startViewTransition || matchMedia('(prefers-reduced-motion:reduce)').matches) { ganti(); gambar(); return; }
    const r = el.getBoundingClientRect(), x = ev && ev.clientX || r.left + r.width / 2, y = ev && ev.clientY || r.top + r.height / 2, R = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)), v = document.startViewTransition(() => { ganti(); lukis(); });
    v.ready.then(() => document.documentElement.animate({clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${R}px at ${x}px ${y}px)`]}, {duration: 620, easing: 'cubic-bezier(.4,0,.2,1)', pseudoElement: '::view-transition-new(root)'}), () => {}); 
  },
  rekam: (d) => { REKAM.mulai(d.j, muatSuara).then(gambar); }, hapusSuara: (d) => { SIMPAN.suara.hapus(d.id).then(() => { SAPA.lupa(); muatSuara(); }, () => kabari('Belum terhapus. Coba lagi.')); }, dengar: (d) => { const r = (S.suara || []).find((x) => x.id === d.id); if (r) new Audio(r.data).play().catch(() => {}); },
  rutinBaru: () => { S.drp = false; S.atur = false; S.dlg = {j: 'rutin', ulang: !S.depan, id: '', n: '', kat: 'tubuh', jam: '', menit: 25, hari: [0, 1, 2, 3, 4, 5, 6], t: tglLayar()}; gambar(); fokusDlg(); }, rutin: (d) => { const r = S.profil.rutin.find((x) => x.id === d.id); if (!r) return; S.drp = false; S.dlg = {j: 'rutin', ...r}; gambar(); fokusDlg(); },
  hariRutin: (d, el, ev) => { const D = S.dlg, n = +d.n, on = !D.hari.includes(n); Object.assign(D, isian('dlg')); D.hari = on ? [...D.hari, n].sort() : D.hari.filter((x) => x !== n); BUNYI.main('jeli', n + 5, on); getar(on ? 12 : 6); kenyal(el, on ? 1 : .55); gambar(); },
  simpanRutin: () => { const D = S.dlg, f = isian('dlg'); if (!f.n.trim()) { goyang(document.getElementById('d-n')); document.getElementById('d-n').focus(); return; } if (D.ulang === false) { hariTulis(D.t).tugas.push({id: idBaru(), n: f.n.trim(), kat: f.kat, jam: f.jam, menit: Math.max(5, +f.menit || 25), ok: false}); S.dlg = null; BUNYI.main('jeli', 3, true); catat(D.t); return; } if (!D.hari.length) { goyang(document.getElementById('g-hari')); return; } BUNYI.main('jeli', 3, true); tambahRutin({id: D.id || idBaru(), n: f.n.trim(), kat: f.kat, jam: f.jam, menit: Math.max(5, +f.menit || 25), hari: D.hari, ...(D.t && D.t > tglKini() ? {mulai: D.t} : D.mulai ? {mulai: D.mulai} : {})}); S.dlg = null; gambar(); },
  hapusRutin: () => { const id = S.dlg.id, h = S.hari[tglKini()]; S.profil.rutin = S.profil.rutin.filter((r) => r.id !== id); if (h && h.tugas) { h.tugas = h.tugas.filter((t) => t.rid !== id || t.ok); catat(); } S.dlg = null; catatProfil(); },
  contoh: () => { S.suaCoba = null; S.depan = 0; S.warga = null; if (!S.contoh) S.nyata = {profil: S.profil, hari: S.hari}; S.contoh = true; S.jamC = +new Date(2027, 4, 27, 13, 20); Object.assign(S, dataContoh()); Object.assign(S, {mulai: null, dlg: null, hlm: {}, atur: false, urung: null, pling: null, tawar: '', gacha: null, metafora: null, tahanKota: '', sifat: ''}); S.lihat = 'hari'; S.papan = false; S.tgl = tglKini(); S.bulan = S.tgl.slice(0, 7); pasangTema(); scrollTo(0, 0); gambar(); },
  punyaku: () => { S.depan = 0; S.warga = null; LANSKAP.warga.batal(); if (window.PANDU) PANDU.usai(); const tema = S.profil.tema; S.contoh = false; S.tahanRaya = null; S.titikJeli = {}; S.gacha = null; S.metafora = null; S.tahanKota = ''; S.sifat = ''; S.hlm = {}; S.atur = false; S.pling = null; S.urung = null; S.titik = 0; Object.assign(S, S.nyata || {profil: {...AWAL}, hari: {}}); S.profil.tema = tema; S.lihat = 'hari'; S.tgl = tglKini(); S.bulan = S.tgl.slice(0, 7); S.dlg = null; antreRaya.length = 0; S.raya = null; sedangRaya = false; if (!S.profil.siap) S.mulai = {l: 0, pilih: {}}; else { mulaiHari(); tawarKartu(); } pasangTema(); scrollTo(0, 0); gambar(); },
  lanjut: () => langkahMulai(1), mundur: () => langkahMulai(-1), pilihRutin: (d) => { S.mulai.pilih[d.k] = !S.mulai.pilih[d.k]; BUNYI.main('klik'); gambar(); },
  cadangan: () => unduh(), ulang: () => location.reload(), hapusSemua: () => { if (S.tawar !== 'hapus') { S.tawar = 'hapus'; gambar(); return; } Object.keys(S.hari).forEach((t) => SIMPAN.hapus('h-' + t)); SIMPAN.hapus('profil'); (S.suara || []).forEach((r) => SIMPAN.suara.hapus(r.id)); S.hari = {}; S.profil = {...AWAL, tema: S.profil.tema}; Object.assign(S, {tawar: '', dlg: null, hlm: {}, atur: false, urung: null}); S.mulai = {l: 0, pilih: {}}; S.lihat = 'hari'; gambar(); }, batalTawar: () => { S.tawar = ''; gambar(); }
};
function tambahkan(r) {
  if (r.ulang) { tambahRutin({id: idBaru(), n: r.n, kat: r.kat, jam: r.jam, menit: r.menit, hari: r.ulang}); kabari(`"${r.n}" jadi rutinitas`); BUNYI.main('klik'); return; }
  hariTulis(r.tgl).tugas.push({id: idBaru(), n: r.n, kat: r.kat, jam: r.jam, menit: r.menit, ok: false}); BUNYI.main('klik'); catat(r.tgl);
  if (r.tgl !== tglLayar() && S.lihat === 'hari') kabari(`"${r.n}" masuk ${HARI[hariKe(r.tgl)]}, ${tglPanjang(r.tgl)}${r.jam ? ` jam ${titik(r.jam)}` : ''}`);
}
function tambahRutin(r) {
  const p = S.profil, t = tglKini(); p.rutin = p.rutin || []; const i = p.rutin.findIndex((x) => x.id === r.id); if (i >= 0) p.rutin[i] = r; else p.rutin.push(r);
  const h = S.hari[t]; if (h && h.mulai) { const x = h.tugas.find((y) => y.rid === r.id); if (x) { if (!x.ok) Object.assign(x, {n: r.n, kat: r.kat, jam: r.jam, menit: r.menit}); } else if (cocokRutin(r, t)) h.tugas.push(dariRutin(r)); catat(); } catatProfil();
}
// kota diketuk: bangunan membuka mimpinya, Gifargo kecil melompat, dan tanahnya membuka tab Tujuan Hidup
addEventListener('kota-ketuk', (ev) => { const {g, orang, hero, acara} = ev.detail, x = g && (S.profil.mimpi || []).find((m) => m.g === g && m.ok); if (S.dlg || S.gacha || S.metafora || S.fokus || S.raya) return; if (x) { LANSKAP.ke(g, 1.5); bukaDream(x.id, 460); setTimeout(() => LANSKAP.terbang(), 2600); } else if (acara && !PANDU.aktif) { if (acara === 'acara') AKSI.suaBuka(); else AKSI.campaign({k: acara === 'mon_otak' ? 'otak' : 'tempa'}); } else if (orang >= 0) { LANSKAP.sorak(1.2); BUNYI.main('jeli', 1, true); } else if (hero && !PANDU.aktif) AKSI.ke({k: 'tujuan'}); });
function usaiFokus(beres) {
  const f = S.fokus; if (!f) return; const m = Math.round((f.total - (f.jalan ? Math.max(0, (f.akhir - Date.now()) / 1000) : f.sisa)) / 60), h = hariTulis(); S.fokus = null;
  if (m > 0) h.fokus = (h.fokus || 0) + m; if (beres && f.id) { const x = cari(tglKini(), f.id); if (x && !x.ok) { x.ok = true; BUNYI.main('centang'); PESTA.kecil({getBoundingClientRect: () => ({left: innerWidth / 2, top: innerHeight / 2, width: 0, height: 0})}, xpTugas(x)); dampak(x.kat); } } catat();
}
const isian = (id) => Object.fromEntries([...document.querySelectorAll(`#${id} [name]`)].map((i) => [i.name, i.type === 'checkbox' ? i.checked : i.value]));
const fokusDlg = () => setTimeout(() => { const d = document.querySelector('#dlg'); const i = d && (d.querySelector('input:not([type=date]):not([type=time])') || d.querySelector('button')); if (i && innerWidth > 760) i.focus(); }, 60);
const pasangTema = () => { document.documentElement.lang = bahasaKu(); const t = S.profil.tema || 'burgundy', w = document.querySelector('meta[name=theme-color]'); document.documentElement.dataset.tema = t; LATAR.atur(t); if (w) w.content = getComputedStyle(document.documentElement).getPropertyValue('--c').trim() || '#2A0813'; };
AKSI.rumahPilih = (d) => { S.profil.rumah = d.k; BUNYI.main('bangun'); catatProfil(); };
async function muatSuara() { try { S.suara = await SIMPAN.suara.semua(); } catch { S.suara = []; } gambar(); }
async function unduh() {
  let suara = []; if (!S.contoh) try { suara = await SIMPAN.suara.semua(); } catch {}
  const n = `gifargo-${tglKini()}.json`, d = JSON.stringify({gifargo: 1, profil: S.profil, hari: S.hari, suara: suara.map(({id, ...r}) => r), ...(SIMPAN.pemilik ? {pemilik: true} : {})}, null, 1);
  try { const u = window.claude && claude.use ? await claude.use('downloads') : null; if (u) { await u.save({filename: n, data: d}); return; } if (window.claude) throw 0; const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([d], {type: 'application/json'})); a.download = n; a.click(); } catch { try { await navigator.clipboard.writeText(d); kabari('Data disalin. Tempel ke catatanmu.'); } catch { kabari('Cadangan belum bisa dibuat di sini.'); } }
}

// cadangan dari perangkat lain. Kalau di sini sudah ada catatan, ditanya dulu sebelum diganti
async function bacaCadangan(f) {
  let o; try { o = JSON.parse(await f.text()); if (!o || typeof o.profil !== 'object' || !o.profil || typeof o.hari !== 'object' || !o.hari) throw 0; o.hari = Object.fromEntries(Object.entries(o.hari).filter(([k, v]) => /^\d{4}-\d\d-\d\d$/.test(k) && v && typeof v === 'object')); } catch { kabari('Berkas itu bukan cadangan GIFARGO.'); return; }
  if (!S.mulai && Object.values(S.hari).some((h) => (h.tugas || []).length || h.air || h.langkah)) { S.pulihkan = o; S.dlg = {j: 'set', k: 'data'}; gambar(); return; } pakaiCadangan(o);
}
async function pakaiCadangan(o) {
  const lama = Object.keys(S.hari); S.pulihkan = null; S.mulai = null; S.dlg = null; S.profil = {...AWAL, ...o.profil, siap: true}; rapikan(S.profil); S.hari = o.hari; if (o.pemilik) PASANG.jadiPemilik();
  lama.filter((t) => !o.hari[t]).forEach((t) => SIMPAN.hapus('h-' + t)); SIMPAN.tulis('profil', S.profil); Object.keys(S.hari).forEach((t) => SIMPAN.tulis('h-' + t, S.hari[t])); pasangTema(); mulaiHari(); S.lihat = 'hari'; scrollTo(0, 0); BUNYI.main('tuntas'); kabari('Cadangan dipulihkan');
  const R = (Array.isArray(o.suara) ? o.suara : []).filter((r) => r && typeof r === 'object').slice(0, 24); if (R.length) { const ada = new Set((await SIMPAN.suara.semua().catch(() => [])).map((r) => JSON.stringify([r.jenis, r.data]))); for (const r of R) if (!ada.has(JSON.stringify([r.jenis, r.data]))) try { await SIMPAN.suara.tambah(r); } catch { break; } muatSuara(); }
}
AKSI.pulihYa = () => pakaiCadangan(S.pulihkan); AKSI.pulihBatal = () => { S.pulihkan = null; gambar(); };

// ---------- perkenalan ----------
const PILIHAN = [['Jalan kaki', 'tubuh', '06:30', 30], ['Olahraga atau gym', 'tubuh', '18:00', 60], ['Sarapan', 'tubuh', '07:30', 20], ['Minum vitamin', 'tubuh', '08:00', 5], ['Rencana kerja hari ini', 'kerja', '09:00', 15], ['Balas pesan penting', 'kerja', '10:00', 20], ['Posting konten', 'karya', '12:00', 30], ['Waktu berkarya', 'karya', '19:30', 45], ['Baca buku', 'belajar', '21:00', 20], ['Latihan suara', 'belajar', '', 15], ['Ibadah', 'spiritual', '', 15], ['Hubungi keluarga', 'relasi', '20:00', 15], ['Catat pengeluaran', 'finansial', '20:30', 10], ['Tulis jurnal', 'mental', '21:30', 10]];
function langkahMulai(n) {
  const m = S.mulai, f = isian('mulai'); Object.assign(S.profil, Object.fromEntries(Object.entries(f).map(([k, v]) => [k, ['berat', 'tinggi', 'umur', 'langkah'].includes(k) ? (v ? +v : null) : v])));
  if (n > 0 && m.l === 0 && !(S.profil.nama || '').trim()) { document.getElementById('nama').focus(); return; }
  if (m.l + n > 3) { S.profil.rutin = PILIHAN.filter((x) => m.pilih[x[0]]).map(([a, kat, jam, menit]) => ({id: idBaru(), n: TR(a), kat, jam, menit, hari: [0, 1, 2, 3, 4, 5, 6], mulai: tglKini()})); S.profil.siap = true; S.profil.mulai = tglKini(); S.mulai = null; const sk = keJam(menitKini()), t0 = tglKini(); S.hari[t0] = {...(S.hari[t0] || {}), lewati: S.profil.rutin.filter((r) => r.jam && r.jam < sk).map((r) => r.id)}; catatProfil(); mulaiHari(); BUNYI.main('tuntas'); PESTA.besar(); tawarKartu(1900); gambar(); return; }
  m.l = Math.max(0, m.l + n); BUNYI.main('klik'); gambar(); scrollTo(0, 0);
}
// mimpi baru: bidangnya ditebak dari kalimatnya, dan masih bisa diganti
function tambahMimpi(v) { const p = S.profil, M = p.mimpi || (p.mimpi = []), kat = tebakBidang(v); if (M.length >= 60) { kabari('Sudah 60 mimpi. Selesaikan satu dulu, ya.'); return; } M.push({id: idBaru(), n: v[0].toUpperCase() + v.slice(1), kat, t: tglKini(), ok: '', g: pilihBangunan(M, kat)}); BUNYI.main('jeli', M.length + 2, true); getar(10); if (M.length === 1) pling('Benih pertama ditanam', 'Bunganya sudah tumbuh di kotamu.', '<img src="img/hadiah/kubus.webp" alt="">'); catatProfil(); }
// target dari versi lama dipindahkan menjadi mimpi
function rapikan(p) { if (!(p.target || []).length) { const ada = 'target' in p; delete p.target; return ada; } const M = p.mimpi || (p.mimpi = []); p.target.forEach((x) => { const kat = tebakBidang(x.n); M.push({id: 'm' + x.id, n: x.n, kat, t: p.mulai || tglKini(), ok: x.ok ? tglKini() : '', g: pilihBangunan(M, kat)}); }); delete p.target; return true; }
const catTugas = (D) => { const x = cari(D.t, D.id); x.cat = x.cat || {t: '', cek: []}; x.cat.cek = x.cat.cek || []; return x; };
let jc = 0, tc = ''; const tundaCat = (t) => { tc = t; clearTimeout(jc); jc = setTimeout(segeraCat, 700); }, segeraCat = () => { clearTimeout(jc); if (tc) { const t = tc; tc = ''; catat(t); } };
addEventListener('pagehide', () => segeraCat());
function mulaiHari() { const t = tglKini(); if (S.contoh || !S.profil.siap) return; const baru = !(S.hari[t] && S.hari[t].mulai); hariTulis(t); if (isiCampaign(t) || baru) SIMPAN.tulis('h-' + t, S.hari[t]); }

// ---------- pendengar ----------
document.addEventListener('click', (ev) => { const b = ev.target.closest('[data-a]'); if (!b) { if (ev.target.classList.contains('tirai')) AKSI.tutup(); return; } if (b.disabled) return; const f = AKSI[b.dataset.a]; if (f) f(b.dataset, b, ev); });
document.addEventListener('submit', (ev) => { ev.preventDefault(); const f = AKSI[ev.target.dataset.s]; if (f) f(ev.target.dataset, ev.target, ev); });
document.addEventListener('keydown', (ev) => { const G = ev.target.closest && ev.target.closest('g[data-a]'); if (G && (ev.key === 'Enter' || ev.key === ' ')) { ev.preventDefault(); AKSI[G.dataset.a](G.dataset, G, ev); return; }
  if (ev.key === 'Enter' && ev.target.dataset && ev.target.dataset.u === 'cekIsi') { ev.preventDefault(); const L = [...document.querySelectorAll('.ckL input')], n = L.indexOf(ev.target); (L[n + 1] || document.getElementById('d-ck')).focus(); return; }
  if (ev.key === 'Escape') { if (S.metafora) AKSI.metaforaLewati(); else if (S.gacha) { if (S.gacha.t === 'pak') AKSI.gachaNanti(); else if (S.gacha.t === 'depan') AKSI.kartuSimpan(); } else if (S.raya) lanjutRaya(); else if (S.dlg) AKSI.tutup(); else if (S.papan) AKSI.papan(); else if (S.atur) AKSI.atur(); else if (S.napas) AKSI.napasUsai(); } });
let langkah0 = 0; document.addEventListener('focusin', (ev) => { if (ev.target.dataset && ev.target.dataset.u === 'langkahIsi') langkah0 = (S.hari[tglKini()] || {}).langkah || 0; }); document.addEventListener('contextmenu', (ev) => { if (ev.target.closest && ev.target.closest('.jl')) ev.preventDefault(); });
document.addEventListener('input', (ev) => { const i = ev.target, k = i.dataset.u; if (!k) return;
  if (k === 'mimpiCat') { const x = S.profil.mimpi.find((y) => y.id === S.dlg.id); if (x) { x.cat = i.value; tundaProfil(); } return; } if (k === 'catatan') { catTugas(S.dlg).cat.t = i.value; tundaCat(S.dlg.t); } else if (k === 'cekIsi') { const q = catTugas(S.dlg).cat.cek.find((y) => y.i === i.dataset.i); if (q) { q.n = i.value; tundaCat(S.dlg.t); } }
  else if (k === 'tidurJam') { hariTulis().tidur = +i.value; tundaCatat(); gambar(); } else if (k === 'keras') { S.profil.keras = i.value / 100; MUSIK.atur(.1); tundaProfil(); gambar(); }
  else if (k === 'dari') S.dari = i.value;
  else if (k === 'langkahIsi') { hariTulis().langkah = Math.min(99999, Math.max(0, parseInt(i.value.replace(/\D/g, ''), 10) || 0)); tundaCatat(); }
});
document.addEventListener('change', (ev) => { const i = ev.target, k = i.dataset.p; if (k) { const [k1, k2] = k.split('.'), nl = i.type === 'number' ? (i.value ? +i.value : null) : i.value; if (k2) (S.profil[k1] = S.profil[k1] || {})[k2] = nl; else S.profil[k1] = nl; if (S.contoh) gambar(); else catatProfil(); cekNaik(); } if (i.dataset.u === 'tidurJam') { clearTimeout(jt); catat(); const n = +i.value; if (n) { pling('Terima kasih sudah mengisinya', `${n.toLocaleString(bhs())} jam. ${ucapTidur(n)}`, `<span class="plI">${ik('bulan')}</span>`); if (!(S.hari[tglKini()] || {}).mood && S.lihat === 'badan') setTimeout(() => { S.hlm.badan = 'mood'; gambar(); }, 1500); } } if (i.dataset.u === 'langkahIsi') { clearTimeout(jt); catat(); capaiLangkah(langkah0, (S.hari[tglKini()] || {}).langkah || 0); i.value = ''; } if (i.dataset.b && i.files && i.files[0]) { REKAM.simpanBerkas(i.files[0], i.dataset.b, muatSuara); i.value = ''; } if (i.id === 'pulih' && i.files && i.files[0]) { bacaCadangan(i.files[0]); i.value = ''; } });
let jt = 0, jp = 0; const tundaCatat = () => { clearTimeout(jt); jt = setTimeout(() => catat(), 500); }, tundaProfil = () => { clearTimeout(jp); jp = setTimeout(catatProfil, 500); };

// mendikte tugas
const DIKTE = (() => { const K = window.SpeechRecognition || window.webkitSpeechRecognition; let r = null; return {ada: !!K, get jalan() { return !!r; }, saklar(id) { if (r) { r.stop(); return; } r = new K(); r.lang = bahasaKu() === 'en' ? 'en-US' : 'id-ID'; r.interimResults = true; r.onresult = (ev) => { const i = document.getElementById(id); if (i) i.value = [...ev.results].map((x) => x[0].transcript).join(' '); if (ev.results[ev.results.length - 1].isFinal) { r.stop(); setTimeout(() => AKSI.tambah({i: id, t: id === 'masukKal' ? S.tgl : ''}), 350); } }; r.onerror = (ev) => { if (ev.error === 'not-allowed' || ev.error === 'service-not-allowed') { this.ada = false; kabari('Input suara tidak tersedia di sini. Ketik saja, hasilnya sama.'); } else if (ev.error === 'no-speech') kabari('Tidak terdengar. Coba lagi.'); }; r.onend = () => { r = null; gambar(); }; try { r.start(); } catch { r = null; } gambar(); }}; })();
AKSI.dikte = (d) => DIKTE.saklar(d.i);

// ---------- mulai ----------
setInterval(() => { const f = S.fokus; if (f) { if (f.jalan && Date.now() >= f.akhir) { f.jalan = false; f.sisa = 0; f.habis = true; PERCIK.main(); BUNYI.main('percik'); getar([14, 40, 14]); setTimeout(() => BUNYI.main('tuntas'), 700); } gambarFokus(); } if (S.napas) gambar(); }, 500);
let tTerakhir = ''; setInterval(() => { if (S.memuat || S.mulai) return; const t = tglKini(); if (tTerakhir && t !== tTerakhir) { S.depan = 0; S.tgl = t; S.bulan = t.slice(0, 7); mulaiHari(); tawarKartu(); } tTerakhir = t; gambar(); }, 30000);
addEventListener('hashchange', () => { const k = location.hash.slice(1); if (LAYAR.includes(k) && k !== S.lihat) { S.lihat = k; gambar(); } });
async function nyala(d) {
  try { S.jelajah = localStorage.getItem('gifargo-jelajah') === '1'; S.profil = {...AWAL, tema: localStorage.getItem('gifargo-tema') || 'burgundy', bahasa: localStorage.getItem('gifargo-bahasa') === 'en' ? 'en' : 'id'}; } catch { S.profil = {...AWAL}; } pasangTema();
  const k = location.hash.slice(1); if (LAYAR.includes(k)) S.lihat = k; S.tgl = tglKini(); S.bulan = S.tgl.slice(0, 7); tTerakhir = S.tgl; gambar();
  const ubah = (kunci, isi) => { const X = S.contoh ? S.nyata : S; if (kunci === 'profil') { X.profil = isi ? {...AWAL, ...isi} : X.profil; if (isi && isi.bukaSemua !== undefined) S.jelajah = !!isi.bukaSemua; if (!S.contoh) pasangTema(); } else if (kunci.startsWith('h-')) { if (isi) X.hari[kunci.slice(2)] = isi; else delete X.hari[kunci.slice(2)]; } };
  try { await SIMPAN.buka(ubah, () => gambar(), () => kabari('Perubahan terakhir belum tersimpan. Periksa internetmu.')); S.memuat = false; if (!S.profil.siap) { S.mulai = d && d.mulai || {l: 0, pilih: {}}; if (d && d.profil) Object.assign(S.profil, d.profil); } else { if (rapikan(S.profil)) SIMPAN.tulis('profil', S.profil); mulaiHari(); muatSuara(); tawarKartu(900); } if (d && LAYAR.includes(d.lihat)) S.lihat = d.lihat; if (d && d.masuk) setTimeout(() => { const i = document.getElementById('masuk'); if (i && !i.value) i.value = d.masuk; }, 300); } catch { S.memuat = false; S.galat = 'sambung'; }
  gambar();
}
// ganti bahasa: quest campaign hari ini ikut berganti, tulisan orangnya sendiri tidak
AKSI.bahasa = (d) => {
  const p = S.profil; if (S.mulai && document.getElementById('mulai')) Object.assign(p, isian('mulai')); p.bahasa = d.k; TERJEMAH.lupa(); document.documentElement.lang = d.k; try { localStorage.setItem('gifargo-bahasa', d.k); } catch {} BUNYI.main('skin'); if (S.contoh) { const jam = S.jamC, C = dataContoh(); C.profil.bahasa = d.k; S.hari = C.hari; S.profil = {...S.profil, ...C.profil, tema: p.tema}; S.jamC = jam; gambar(); return; }
  if (S.mulai) { gambar(); return; } const T = tglKini(), h = S.hari[T]; let baru = false; ((h || {}).tugas || []).filter((x) => x.camp).forEach((x) => { if (x.camp === 'otak') x.n = TR('Baca buku 30 menit'); else { const q = questTempa(x.hr, (campKu('tempa') || {}).lv).find((y) => y.q === x.q); if (q) { x.n = TR(q.n); if (q.set && x.cat) x.cat.t = TR(`Bagi menjadi ${q.set} set, masing-masing ${q.tiap} kali.`); } } baru = true; }); if (baru) SIMPAN.tulis('h-' + T, h); catatProfil();
};
