// LEMARI: memilih skin, warna api, hiasan kepala, punggung, dan aura. Skin terbuka lewat level, medali, atau hari bersih.
// Full Unlocked (S.jelajah) membuka semuanya: skin, hiasan, kursor, tema, lagu, rumah, kartu, medali, rank, bangunan, dan monumen. Hanya muncul untuk pemilik aplikasi (lihat SIMPAN.pemilik).
// Yang terbuka hanya tampilannya. Progres asli tidak pernah ditulis ulang, jadi mematikannya mengembalikan semuanya.
const bolehJelajah = () => !!(S.pemilik && S.jelajah);
const sakelarPenuh = () => S.pemilik ? `<label class="skl2 fuS${S.jelajah ? ' on' : ''}"><input type="checkbox" id="jelajah" data-a="jelajah" ${S.jelajah ? 'checked' : ''}>${ik(S.jelajah ? 'kunciBuka' : 'gembok')}<b translate="no">Full Unlocked</b><i></i></label>` : '';
const syaratTeks = (s) => s.kartu !== undefined ? `Kartu ${KARTU[s.kartu].n}` : s.penuh ? `${CAMP[s.camp].n}, level Penuh` : s.camp ? CAMP[s.camp].n : s.lv ? `Level ${s.lv}` : s.bersih ? `${s.bersih} hari bersih` : `Medali ${(MEDALI.find((m) => m.id === s.medali) || {}).n}`;
const syaratPendek = (s) => s.kartu !== undefined ? `Kartu ${TINGKAT[TK_KARTU[s.kartu]].n}` : s.penuh ? 'Level Penuh' : s.camp ? 'Campaign' : syaratTeks(s);
function kunciKu() { const p = S.profil, lv = karakter(S.hari, p).lv, br = hitungBersih(S.hari, p, tglKini(), 0).terbaik, md = p.medali || [], j = bolehJelajah(), P = koleksi(S.hari); return {lv, wujud: wujudDari(lv), skin: (s) => j || (s.kartu !== undefined ? !!P[s.kartu] : s.camp ? sudahCamp(s) : s.lv ? lv >= s.lv : s.bersih ? br >= s.bersih : md.includes(s.medali)), hias: (n) => j || (typeof n === 'object' ? (n.kartu !== undefined ? !!P[n.kartu] : sudahCamp(n)) : lv >= n)}; }
// gaya yang sedang dipakai. Barang yang terkunci lagi (mode penjelajah dimatikan) kembali ke bawaan.
function gayaKu(K = kunciKu()) {
  const g = {...(S.profil.gaya || {})}, s = SKIN.find((x) => x.id === g.skin); if (s && !K.skin(s.s)) return gayaPakai({}, K.wujud);
  for (const k of ['r', 'h', 'b', 'a', 'k']) { const x = g[k] && HIAS[k].x.find((y) => y[0] === g[k]); if (x && !K.hias(x[2])) delete g[k]; } return gayaPakai(g, K.wujud);
}
// saat Full Unlocked dimatikan, tema, rumah, dan lagu yang belum dimiliki kembali ke bawaan
function kembaliAsli() { const p = S.profil, kunci = (j, v) => { const i = v ? nomorHadiah(j, v) : -1; return i >= 0 && !punyaKartu(i); }; let ubah = false; if (kunci('tema', p.tema) || (p.tema === 'kabin' && !sudahCamp({camp: 'tempa', penuh: 1}))) { p.tema = 'burgundy'; try { localStorage.setItem('gifargo-tema', p.tema); } catch {} pasangTema(); ubah = true; } if (kunci('rumah', p.rumah)) { p.rumah = ''; ubah = true; } if (kunci('lagu', p.lagu)) { if (MUSIK.main) AKSI.musik({}); p.lagu = LAGU[0].id; ubah = true; } if (ubah) catatProfil(); }
const TABL = [['skin', 'Skin'], ['r', 'Api'], ['h', 'Kepala'], ['b', 'Punggung'], ['a', 'Aura'], ['k', 'Kursor']];
function lLemari() {
  const K = kunciKu(), G = gayaKu(K), g = S.profil.gaya || {}, k = S.lm || 'skin', n = SKIN.filter((s) => K.skin(s.s)).length;
  const kotak = (id, gb, nm, buka, pakai, sy, sp) => `<button type="button" class="lmk${buka ? '' : ' kunci'}" data-a="pakai" data-id="${id}" aria-pressed="${pakai}" aria-label="${nm}${buka ? '' : `, terkunci. Terbuka: ${sy}`}"><span class="lmg">${gb ? `<img src="${gb}" alt="" loading="lazy" draggable="false">` : ik('tutup')}</span><b>${nm}</b><small>${buka ? (pakai ? 'Dipakai' : '') : `${ik('gembok')}${sp || sy}`}</small></button>`;
  return `<article class="lemari"><div class="jd"><p class="ket">${n} dari ${SKIN.length} skin terbuka</p><div class="lmA">${tbl('acak', `${ik('acak')}Acak`, '', 'tb')}</div></div>
  ${geserK('jenis', TABL.map(([i, t]) => tbl('lm', t, `data-k="${i}" aria-pressed="${k === i}"`, 'cp')).join(''))}
  <div class="lmi" data-k="${k}">${geserK('lm-' + k, k === 'skin' ? SKIN.map((s) => kotak(s.id, `img/skin/${s.id}.webp`, s.n, K.skin(s.s), G.id === s.id, syaratTeks(s.s), syaratPendek(s.s))).join('') : HIAS[k].x.map(([id, nm, lv]) => kotak(id, id === '-' ? '' : k === 'k' ? KURSOR.gambar(id) : `img/hias/${k}-${id}.webp`, nm, K.hias(lv), (k === 'r' ? G.r || 'r_asli' : G[k] || '-') === id, typeof lv === 'object' ? syaratTeks(lv) : `Level ${lv}`, typeof lv === 'object' ? syaratPendek(lv) : '')).join(''), 'dua', 'data-ke="[aria-pressed=true]"')}</div></article>`;
}
Object.assign(AKSI, {
  lm: (d) => { S.lm = d.k; BUNYI.main('klik'); gambar(); },
  jelajah: () => {
    S.jelajah = !S.jelajah; try { localStorage.setItem('gifargo-jelajah', S.jelajah ? '1' : ''); } catch {}
    // sakelarnya ikut ke perangkat lain lewat akun, tetapi barang yang terbuka tidak pernah ditulis
    const N = S.contoh ? (S.nyata || {}).profil : S.profil; if (N && N.siap) { N.bukaSemua = S.jelajah; SIMPAN.tulis('profil', N); }
    if (!S.jelajah) kembaliAsli(); BUNYI.main(S.jelajah ? 'rank' : 'klik'); getar(S.jelajah ? [12, 40, 24] : 10); if (S.jelajah) PESTA.besar(); kabari(S.jelajah ? 'Semua terbuka. Progres aslimu tidak berubah' : 'Kembali ke progres aslimu'); gambar();
  },
  pakai: (d, el) => {
    const K = kunciKu(), k = S.lm || 'skin', s = k === 'skin' ? SKIN.find((x) => x.id === d.id) : HIAS[k].x.find((x) => x[0] === d.id);
    if (k === 'skin' ? !K.skin(s.s) : !K.hias(s[2])) { goyang(el); BUNYI.main('batal'); kabari(`${k === 'skin' ? s.n : s[1]} terbuka di ${k === 'skin' ? syaratTeks(s.s) : typeof s[2] === 'object' ? syaratTeks(s[2]) : `level ${s[2]}`}`); return; }
    const g = S.profil.gaya = S.profil.gaya || {}; if (k === 'skin') S.profil.gaya = s.id === SKIN[K.wujud].id ? {} : {skin: s.id}; else g[k] = d.id;
    BUNYI.main('skin'); getar(10); kenyal(el, .7); gerak(k === 'skin' ? 'putar' : k === 'b' ? 'putar' : 'lambai'); catatProfil();
  },
  acak: (d, el) => { const K = kunciKu(), pl = (a) => a[Math.floor(Math.random() * a.length)], g = {skin: pl(SKIN.filter((s) => K.skin(s.s))).id}; ['h', 'b', 'a', 'k'].forEach((k) => { if (Math.random() < .55) g[k] = pl(HIAS[k].x.filter((x) => K.hias(x[2])))[0]; }); if (Math.random() < .4) g.r = pl(HIAS.r.x.filter((x) => K.hias(x[2])))[0]; S.profil.gaya = g; BUNYI.main('skin'); getar(10); kenyal(el, .8); gerak('putar'); catatProfil(); },
  pakaiBaru: (d) => { S.profil.gaya = {skin: d.id}; catatProfil(); lanjutRaya(); setTimeout(() => gerak('menari'), 500); }
});
