// SIMPAN: tempat data tinggal. Di dalam Claude, data masuk ke ruang pribadi akunmu (sama di HP dan laptop).
// Di luar Claude (GitHub Pages), data tinggal di perangkat orangnya sendiri. Tidak ada yang dikirim ke mana pun.
// Bentuknya satu dokumen per hari ('h-2027-01-01'), satu dokumen 'profil', dan satu dokumen per rekaman suara.

const SIMPAN = (() => {
  const LOKAL = 'gifargo'; let kol = null, kolSuara = null, mode = 'lokal', milik = false, antre = new Map(), sibuk = new Set(), kabar = () => {}, gagal = () => {};
  const lokal = {baca: () => { try { return JSON.parse(localStorage.getItem(LOKAL)) || {}; } catch { return {}; } }, tulis: (o) => { try { localStorage.setItem(LOKAL, JSON.stringify(o)); return true; } catch { return false; } }};
  const batas = (janji, ms) => Promise.race([janji, new Promise((_, x) => setTimeout(() => x(new Error('lama')), ms))]);

  // ubah(kunci, isi|null) dipanggil tiap kali ada data dari tempat lain. Selesai kalau data pertama sudah pasti.
  async function buka(ubah, saatKabar, saatGagal) {
    kabar = saatKabar; gagal = saatGagal;
    if (!(window.claude && window.claude.use)) { const o = lokal.baca(); Object.keys(o).forEach((k) => ubah(k, o[k])); return mode; }
    let db = null, id = null;
    window.claude.use('user').then(async (u) => { milik = !!(u && u.isOwner && await u.isOwner()); if (milik) kabar(); }, () => {});
    try { const [d, u] = await batas(Promise.all([window.claude.use('db'), window.claude.use('user')]), 20000); db = d; id = u && await batas(u.id(), 8000); } catch { throw new Error('sambung'); }
    if (!db || !id) { const o = lokal.baca(); Object.keys(o).forEach((k) => ubah(k, o[k])); return mode; }
    kol = db.collection('data/users/' + id); kolSuara = db.collection('data/users/' + id + '/lists/suara'); mode = 'akun';
    await new Promise((ok, tolak) => {
      let sudah = false; const jam = setTimeout(() => { if (!sudah) tolak(new Error('sambung')); }, 20000);
      kol.onSnapshot((s) => {
        s.docChanges().forEach((c) => { const k = c.doc.id; if (antre.has(k) || sibuk.has(k)) return; ubah(k, c.type === 'removed' ? null : JSON.parse(JSON.stringify(c.doc.data()))); });
        if (!sudah && !s.metadata.fromCache) { sudah = true; clearTimeout(jam); ok(); } else if (sudah) kabar();
      }, () => { clearTimeout(jam); if (!sudah) tolak(new Error('sambung')); else gagal(); });
    });
    return mode;
  }

  // satu tulisan pada satu waktu untuk tiap dokumen, dan ketukan beruntun digabung
  const tulis = (k, isi) => { antre.set(k, JSON.parse(JSON.stringify(isi))); clearTimeout(tulis.jam); tulis.jam = setTimeout(kuras, 350); };
  async function kuras() {
    if (mode === 'lokal') { const o = lokal.baca(); antre.forEach((v, k) => { if (v === null) delete o[k]; else o[k] = v; }); antre.clear(); if (!lokal.tulis(o)) gagal(); return; }
    for (const [k, v] of [...antre]) {
      if (sibuk.has(k)) continue; antre.delete(k); sibuk.add(k);
      (v === null ? kol.doc(k).delete() : kol.doc(k).set(v)).catch(async (e) => { if (e && e.code === 'unavailable') { await new Promise((r) => setTimeout(r, 900 + Math.random() * 900)); return v === null ? kol.doc(k).delete() : kol.doc(k).set(v); } throw e; })
        .catch(() => gagal()).finally(() => { sibuk.delete(k); if (antre.has(k)) kuras(); });
    }
  }
  addEventListener('pagehide', () => { if (antre.size) kuras(); }); document.addEventListener('visibilitychange', () => { if (document.hidden && antre.size) kuras(); });

  // rekaman suara: terpisah, supaya membuka dashboard tetap ringan
  const suara = {
    async semua() { if (mode === 'lokal') { const o = lokal.baca(); return Object.keys(o).filter((k) => k.startsWith('s-')).map((k) => ({id: k, ...o[k]})); } const s = await kolSuara.get(); return s.docs.map((d) => ({id: d.id, ...d.data()})); },
    async tambah(r) { const id = 's-' + idBaru(); if (mode === 'lokal') { const o = lokal.baca(); o[id] = r; if (!lokal.tulis(o)) throw new Error('penuh'); } else await kolSuara.doc(id).set(r); return id; },
    async hapus(id) { if (mode === 'lokal') { const o = lokal.baca(); delete o[id]; lokal.tulis(o); } else await kolSuara.doc(id).delete(); }
  };
  return {buka, tulis, hapus: (k) => tulis(k, null), suara, get mode() { return mode; }, get pemilik() { return milik || (!window.claude && (['localhost', '127.0.0.1', ''].includes(location.hostname) || (typeof PASANG !== 'undefined' && PASANG.jejakPemilik()))); }};
})();
