// MULAI: dipanggil paling akhir, setelah semua berkas siap
// kalau halaman diperbarui saat terbuka, layar dan isian perkenalan kembali seperti semula
const HOT = window.claude && window.claude.hot; if (HOT && HOT.snapshot) HOT.snapshot(() => ({lihat: S.lihat, mulai: S.mulai, profil: S.mulai ? {...S.profil, ...(document.getElementById('mulai') ? isian('mulai') : {})} : null, masuk: (document.getElementById('masuk') || {}).value || ''}));
if (HOT && HOT.ready) HOT.ready(nyala); else nyala(HOT && HOT.data);
PASANG.pelayan();
