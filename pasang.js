// PASANG: memasang GIFARGO di HP atau laptop, mengajak teman lewat link, memperbarui versi, dan tombol kembali di Android.
const PASANG = (() => {
  const ALAMAT = 'https://greatgennix.github.io/gifargo/', diClaude = !!window.claude, ua = navigator.userAgent;
  const ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1), android = /Android/.test(ua), dalam = /Instagram|FBAN|FBAV|FB_IAB|Line\/|TikTok|musical_ly|; wv\)/i.test(ua) || (ios && !/Safari\//.test(ua) && !navigator.standalone);
  const berdiri = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true; let ajakan = null, sudah = false, reg = null, minta = false;
  const simpan = (k, v) => { try { localStorage.setItem(k, v); } catch {} }, ambil = (k) => { try { return localStorage.getItem(k); } catch { return null; } };
  addEventListener('beforeinstallprompt', (ev) => { ev.preventDefault(); ajakan = ev; if (typeof S !== 'undefined' && !S.memuat) gambar(); });
  addEventListener('appinstalled', () => { ajakan = null; sudah = true; if (S.dlg && S.dlg.k === 'pasang') S.dlg = null; pling('GIFARGO terpasang', 'Buka dari layar utama. Catatanmu ikut.', '<img src="img/ikon-192.png" alt="">'); lengkapi(); gambar(); });

  // versi baru diunduh diam-diam, lalu dipakai saat aplikasi dibuka lagi atau saat tombolnya diketuk
  const terap = () => { if (reg && reg.waiting) { minta = true; reg.waiting.postMessage('pakai'); } else location.reload(); };
  const lengkapi = () => { const h = navigator.connection; if (navigator.serviceWorker && navigator.serviceWorker.controller && !(h && (h.saveData || /2g/.test(h.effectiveType || '')))) navigator.serviceWorker.controller.postMessage('lengkapi'); };
  async function pelayan() {
    if (diClaude || !('serviceWorker' in navigator) || !(location.protocol === 'https:' || /[?&]sw\b/.test(location.search))) return;
    navigator.serviceWorker.addEventListener('controllerchange', () => { if (minta) location.reload(); });
    try { reg = await navigator.serviceWorker.register('sw.js'); } catch { return; }
    if (reg.waiting && navigator.serviceWorker.controller) { terap(); return; }
    reg.addEventListener('updatefound', () => { const b = reg.installing; if (b) b.addEventListener('statechange', () => { if (b.state === 'installed' && navigator.serviceWorker.controller) { S.versiBaru = true; gambar(); } }); });
    let cek = Date.now(); document.addEventListener('visibilitychange', () => { if (!document.hidden && Date.now() - cek > 36e5) { cek = Date.now(); reg.update().catch(() => {}); } });
    navigator.serviceWorker.ready.then(() => setTimeout(() => { if (berdiri()) lengkapi(); }, 6000));
  }

  // tombol kembali di Android menutup pop-up dulu, lalu pulang ke Hari Ini, baru keluar
  const jaga = () => { if (!(history.state && history.state.g)) try { history.pushState({g: 1}, ''); } catch {} };
  if (!diClaude && android) {
    addEventListener('pointerdown', jaga, {passive: true}); addEventListener('popstate', () => {
      if (history.state && history.state.g) return; if (!S.mulai) try { history.replaceState(null, '', '#' + S.lihat); } catch {}
      if (S.metafora) AKSI.metaforaLewati(); else if (S.gacha) { if (S.gacha.t === 'pak') AKSI.gachaNanti(); else if (S.gacha.t === 'depan') AKSI.kartuSimpan(); } else if (S.raya) lanjutRaya(); else if (S.dlg) AKSI.tutup(); else if (S.napas) AKSI.napasUsai(); else if (S.atur) AKSI.atur(); else if (S.mulai) { if (S.mulai.l) langkahMulai(-1); } else if (S.lihat !== 'hari') AKSI.ke({k: 'hari'});
    });
  }

  const teks = () => bahasaKu() === 'en' ? 'Try GIFARGO: a daily dashboard where every finished task grows your own little city. Free, just open it and install it on your phone.' : 'Coba GIFARGO: dashboard harian yang bikin kota kecilmu tumbuh tiap kali tugasmu selesai. Gratis, tinggal buka lalu pasang di HP.';
  const langkahP = (L) => `<ol class="psL">${L.map((x) => `<li><span>${x}</span></li>`).join('')}</ol>`, kotakS = '<svg class="ikS" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 14.500V3.500M8.500 6.500L12 3l3.500 3.500M8 9.500H6.500A1.500 1.500 0 0 0 5 11v8a1.500 1.500 0 0 0 1.500 1.500h11A1.500 1.500 0 0 0 19 19v-8a1.500 1.500 0 0 0-1.500-1.500H16"/></svg>';
  function isi() {
    const kepala = `<div class="psK"><img src="img/ikon-192.png" alt="" width="192" height="192"><p>Terbuka seperti aplikasi biasa dari layar utama, dan tetap jalan tanpa internet.</p></div>`;
    if (diClaude) return `${kepala}<p class="ket">GIFARGO punya alamat sendiri yang bisa dipasang di HP. Untuk membawa catatanmu: unduh cadangan di sini, buka alamatnya, lalu pilih Pulihkan cadangan di layar pertama.</p><div class="aksi">${tbl('cadangan', 'Unduh cadangan', '', 'tb gelap')}<a class="tb" href="${ALAMAT}" target="_blank" rel="noopener">Buka alamatnya</a></div>`;
    if (berdiri() || sudah) return `${kepala}<p class="ket">Sudah terpasang di perangkat ini.</p>`;
    if (ajakan) return `${kepala}<div class="aksi">${tbl('pasangKini', `${ik('unduh')}Pasang sekarang`, '', 'tb gelap lbr')}</div>`;
    if (dalam) return `${kepala}<p class="ket">Browser di dalam aplikasi lain tidak bisa memasangnya.</p>${ios ? langkahP(['Ketuk ikon kompas atau tiga titik', 'Pilih Buka di Safari']) : `<div class="aksi"><a class="tb gelap lbr" href="intent://${ALAMAT.replace('https://', '')}#Intent;scheme=https;package=com.android.chrome;end">Buka di Chrome</a></div>`}`;
    if (ios) return `${kepala}${langkahP([`Ketuk Bagikan ${kotakS} di Safari`, 'Pilih Tambah ke Layar Utama', 'Ketuk Tambah'])}<p class="ket">Pasang dulu sebelum mengisi. Di iPhone, catatan di Safari dan di aplikasi yang terpasang disimpan terpisah.</p>`;
    if (android) return `${kepala}${langkahP(['Ketuk tiga titik di pojok kanan atas Chrome', 'Pilih Instal aplikasi atau Tambahkan ke layar utama', 'Ketuk Instal'])}`;
    return `${kepala}${langkahP(['Buka di Chrome atau Edge', 'Klik ikon pasang di ujung kanan kolom alamat', 'Klik Instal'])}`;
  }
  const ajak = () => `<img class="ajG" src="img/bagikan.jpg" alt="Gifargo di depan kotanya" width="1200" height="630"><p class="ket">Temanmu mendapat GIFARGO kosong miliknya sendiri. Catatanmu tidak ikut terkirim.</p><div class="aksi"><a class="tb gelap lbr" href="https://wa.me/?text=${encodeURIComponent(`${teks()}\n${ALAMAT}`)}" target="_blank" rel="noopener">${ik('bagikan')}Kirim lewat WhatsApp</a></div><div class="aksi">${tbl('salinLink', 'Salin link', '', 'tb')}${!diClaude && navigator.share ? tbl('bagiLain', 'Aplikasi lain', '', 'tb') : ''}</div>`;
  Object.assign(AKSI, {
    pasangKini: async () => { if (!ajakan) return; const a = ajakan; ajakan = null; try { a.prompt(); await a.userChoice; } catch {} gambar(); },
    salinLink: async () => { try { await navigator.clipboard.writeText(ALAMAT); kabari('Link disalin'); } catch { kabari(ALAMAT); } BUNYI.main('ketukCek'); },
    bagiLain: () => { navigator.share({title: 'GIFARGO', text: teks(), url: ALAMAT}).catch(() => {}); }, versiBaru: () => terap()
  });
  return {isi, ajak, pelayan, ALAMAT, berdiri, diClaude, ios, get ajakan() { return !!ajakan; },
    // tawaran di beranda: sekali tiap dua minggu, hanya kalau memang bisa dipasang
    tawar: () => !diClaude && !berdiri() && !sudah && (!!ajakan || (ios && !dalam)) && Date.now() - (+ambil('gifargo-pasang') || 0) > 12096e5, lihat: () => simpan('gifargo-pasang', Date.now()),
    // di perkenalan: pasang dulu atau bawa cadangan
    mulai: () => `<div class="mlK">${!berdiri() && !sudah && (ajakan || ios || android) ? tbl('setB', `${ik('unduh')}Pasang di HP`, 'data-k="pasang"', 'tx') : ''}<label class="tx unggah">${ik('data')}Pulihkan cadangan<input type="file" id="pulih" accept="application/json,.json" aria-label="Pulihkan cadangan"></label></div>`,
    jejakPemilik: () => ambil('gifargo-pemilik') === '1', jadiPemilik: () => simpan('gifargo-pemilik', '1')};
})();
Object.assign(IK, {unduh: 'M12 4v10.500M7.500 10.500L12 15l4.500-4.500M5 19.500h14', bagikan: 'M12 14.500V4M8 7.500L12 3.500l4 4M7 11H6a1.500 1.500 0 0 0-1.500 1.500v6A1.500 1.500 0 0 0 6 20h12a1.500 1.500 0 0 0 1.500-1.500v-6A1.500 1.500 0 0 0 18 11h-1', data: 'M4.500 8.500A1.500 1.500 0 0 1 6 7h3.500l2 2H18a1.500 1.500 0 0 1 1.500 1.500v7A1.500 1.500 0 0 1 18 19H6a1.500 1.500 0 0 1-1.500-1.500z'});
