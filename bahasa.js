// BAHASA: Indonesia dan English. Halaman ditulis dalam bahasa Indonesia, lalu teksnya diganti sebelum ditampilkan kalau orangnya memilih English.
// Kamusnya di bahasa-en.js: KAMUS untuk kalimat utuh, POLA untuk kalimat yang memuat angka atau nama. Tulisan orangnya sendiri tidak disentuh.
const bahasaKu = () => (typeof S !== 'undefined' && S.profil && S.profil.bahasa) === 'en' ? 'en' : 'id';
const bhs = () => bahasaKu() === 'en' ? 'en-GB' : 'id-ID', desimal = () => bahasaKu() === 'en' ? '.' : ',';
const TERJEMAH = (() => {
  const ingat = new Map(), kosong = new Map(), LEWAT = 'blockquote span, .dlg h2.tl, .bilah q, .tgn b, .jl b, .nxB h2, .mmB b, .rtn b, .dtK h2, .mtT > p, .bkL span, [translate=no], textarea, script, style', ATR = ['aria-label', 'placeholder', 'title', 'alt'];
  const BLN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'], BEN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], RB = new RegExp(`\\b(${BLN.join('|')})\\b`, 'g'), bulan = (s) => s.replace(RB, (m) => BEN[BLN.indexOf(m)]);
  function kata(s, dalam = 0) {
    if (typeof KAMUS_EN === 'undefined' || !s || !/\p{L}/u.test(s)) return s; const q = s.trim(); if (!q) return s; let r = ingat.get(q);
    if (r === undefined) { r = KAMUS_EN[q]; if (r === undefined) for (const [re, ke] of POLA_EN) { const m = re.exec(q); if (!m) continue; r = typeof ke === 'function' ? ke(m, (x) => kata(x || '', dalam + 1)) : ke.replace(/\{(\d)\}|\$(\d)/g, (_, a, b) => a ? kata(m[a] || '', dalam + 1) : m[b] || ''); if (r !== undefined) break; } if (r === undefined) { r = bulan(q); if (r === q && !dalam) kosong.set(q, (kosong.get(q) || 0) + 1); } else r = bulan(r); if (ingat.size > 6000) ingat.clear(); ingat.set(q, r); }
    return q === s ? r : s.replace(q, () => r);
  }
  function pohon(el) {
    if (bahasaKu() !== 'en' || !el) return el; const w = document.createTreeWalker(el, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {acceptNode: (n) => n.nodeType === 1 && n.matches(LEWAT) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT}); const T = []; if (el.nodeType === 1) T.push(el); let n; while ((n = w.nextNode())) T.push(n);
    T.forEach((x) => { if (x.nodeType === 3) { const v = x.nodeValue, r = kata(v); if (r !== v) x.nodeValue = r; } else if (x.attributes && x.attributes.length) ATR.forEach((a) => { const v = x.getAttribute && x.getAttribute(a); if (v) { const r = kata(v); if (r !== v) x.setAttribute(a, r); } }); }); return el;
  }
  return {kata, pohon, ingat, get kosong() { return kosong; }, lupa: () => { ingat.clear(); kosong.clear(); }};
})();
const TR = (s) => bahasaKu() === 'en' ? TERJEMAH.kata(s) : s;
