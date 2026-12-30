# GIFARGO

Buka di https://greatgennix.github.io/gifargo/ lalu pilih Pasang di HP.

Dashboard harian pribadi: kota yang tumbuh dari tugas dan mimpi, satu tugas setiap kali, kotak kebiasaan, api hari bersih, kartu harian, dan karakter 3D Gifargo. Tanpa langkah build, cukup dibuka lewat server statis.

| Berkas | Isi |
| --- | --- |
| `mesin.js` | Semua hitungan: warna hari, XP, level, medali, hari bersih, pembaca kalimat |
| `bersih-data.js` | 125 julukan dan kalimat, 12 rank, 13 warna api, kalimat bangkit, rencana pemicu |
| `geser.js` | Deretan yang digeser, halaman bertab, pop-up singkat, pilihan bidang dan hari, hapus kotak jeli |
| `bersih.js` | Tombol api, halaman hari bersih, rank, papan bangkit, pop-up, jeda napas |
| `skin.js`, `lemari.js`, `tokoh.js` | Data skin, lemari, dan mesin karakter 3D (three.js 0.187) |
| `kota-data.js`, `kota.js` | Letak benda kota, dan pemandangannya yang hidup di beranda dan tab Tujuan Hidup |
| `suasana.js`, `kota-mode.js` | Jadwal suasana kota (malam, hujan, lima karnaval, hari nasional 2027), tanda suasana, bunyi suasana, dan cahaya ke kota |
| `metafora.js` | Lima adegan 3D saat mimpi tercapai: kepompong, gembok, batu, beban, tas |
| `kartu.js`, `aura.js` | Booster pack harian, 90 kartu dalam tujuh tingkat, jaminan, dan hadiahnya. `aura.js` menghidupkan kartu Mythos dan Beyond dan menjawab ketukan |
| `uang-data.js`, `uang.js` | Keuangan pilihan: catatan satu kalimat, kantong, anggaran, laporan, dan rank F sampai BEYOND. Transaksi tersimpan per hari di `h.uang` |
| `papan.js` | Papan Buletin: susunan Hari Ini dan stikernya, diseret, disembunyikan, atau dijadikan separuh. Tersimpan di `profil.papan` |
| `dream.js` | Pop-up Dream: jenis impian, alasan, link wishlist, dan tabungannya |
| `rencana.js` | Panah kaca di Hari Ini, halaman rencana hari berikutnya, dan kabar dari warga |
| `warga.js` | Pesta warga saat satu tugas selesai: sembilan jenis barang dan lima sorakan |
| `lencana.js` | Lencana rank berlapis dengan aura, tangga rank, dan tampilan dari dekat |
| `bidang.js` | Rank dan kemampuan delapan bidang, dan tiga cara menaikkannya |
| `latih-data.js`, `latih.js` | Kalori, protein, dan jadwal latihan untuk cutting, maintenance, dan bulking, beserta sumber penelitiannya |
| `kampanye-data.js`, `kampanye.js` | Campaign 30 Hari Ditempa dan Big Brain Time: aturan, spanduk, halaman, hadiah |
| `tubuh3d.js`, `badan-lab.js`, `model/tubuh.js` | Tubuh hologram 3D, sepuluh gerakan otot, dampak langkah dan air beserta tautan penelitiannya |
| `kursor.js` | Kursor khusus dan empat latar tema bergerak |
| `bahasa.js`, `bahasa-en.js` | Dua bahasa. Tulisan Indonesia diganti sebelum ditampilkan memakai kamus dan pola; tulisan orangnya sendiri tidak disentuh |
| `fokus.js` | Mode fokus: es yang mencair dan percikan air |
| `api.js` | Nyala api di kanvas |
| `panduan.js`, `contoh.js` | Simulasi lima bulan, tur berpandu, dan data contohnya |
| `app.js`, `layar.js`, `gaya.css` | Keadaan, tindakan, tampilan |
| `pasang.js`, `sw.js`, `aplikasi.webmanifest` | Memasang di HP, mengajak teman, mode tanpa internet, dan pembaruan versi. `sw.js` ditulis oleh `alat/rakit.py` |
| `simpan.js` | Penyimpanan: akun Claude, atau browser kalau dibuka di luar Claude |
| `alat/gifargo.py`, `alat/ringkas.mjs`, `alat/bungkus.py` | Membuat `model/tokoh.glb` dengan Blender, lalu membungkusnya jadi `model/tokoh.js` |
| `alat/batu.py` | Merender 12 batu rank, dari Perunggu sampai Dark Obsidian |
| `alat/lencana.py` | Merender 19 medali dan ikon krom delapan bidang |
| `alat/kota.py` | Merender tanah, 24 bangunan, dan hiasan kota, siang dan malam, lalu menulis `kota-data.js` |
| `alat/susun.py` | Menyatukan gambar kota dan es menjadi beberapa lembar saja, supaya cepat dimuat |
| `alat/kartu.py`, `alat/kartu2.py`, `alat/hadiah.py`, `alat/es.py` | Merender 50 kartu pertama, bungkus dan ikon hadiah, dan 28 tahap es mencair |
| `alat/tubuh.py`, `alat/poster.py`, `alat/langit_kota.py`, `alat/kidung.py` | Model tubuh dari data MakeHuman (CC0), dua poster campaign, garis langit tiga kota, dan dua lagu abad pertengahan |
| `alat/kartu3.py`, `alat/kartu3/` | Menggambar 40 kartu bergaya cerita dari kode (SVG lewat Chrome), berlapis untuk Epic ke atas, lalu menyusun lembar kecil 90 kartu |
| `alat/beri.py`, `alat/warga.py` | Merender barang untuk warga dan memotret pose sorak semua skin |
| `alat/lencana_rank.py` | Memotong sembilan lencana rank dari gambar aslinya, memisahkan hurufnya, dan membuat auranya |
| `alat/potret.py` | Memotret skin, hiasan, dan ikon aplikasi, lewat `uji3d.html` |
| `uji/mesin.js`, `uji/pakai.py`, `uji/versi5.py`, `uji/fitur.py`, `uji/kartu.py`, `uji/uang.js`, `uji/penuh.py`, `uji/rencana.py`, `uji/bahasa.py` | Tes hitungan, pemakaian, fitur versi 5, fitur baru, 90 kartu dan hadiah Penuh, keuangan, lencana dan Full Unlocked, rencana besok dan pesta warga, dan pemeriksa terjemahan |

Data badan, tugas, dan rekaman suara tidak pernah masuk ke folder ini.

Aturan hari bersih: jawaban disimpan per hari sebagai `bersih: 1` atau `0`. Hari yang kosong tidak memutus hitungan. Rank naik setiap 10 hari beruntun. Rank dan julukan dihitung dari rekor, jadi tidak hilang saat hitungan kembali ke nol. Mode penjelajah hanya muncul untuk pemilik aplikasi.

Pola tampilan: satu layar menampilkan satu hal utama. Yang banyak digeser ke samping di tempat yang sama (`geserK`, `halamanG`), yang jarang dipakai muncul sebagai pop-up. Kotak jeli dan daftar tugas membaca sumber yang sama, yaitu `S.hari[tanggal].tugas`.

Kota: ide yang ditulis menumbuhkan bunga, tugas yang selesai menambah pohon, lampu, dan pondok, dan mimpi yang tercapai (`profil.mimpi[].ok`) menjadi bangunan. Petaknya dipesan sejak mimpi ditulis. Target dari versi lama dipindahkan menjadi mimpi oleh `rapikan`. Catatan tugas ada di `tugas[].cat = {t, cek: [{i, n, ok}]}`, dan kartu harian di `h.kartu`.

Campaign: quest ditulis sebagai tugas biasa dengan `camp`, `q`, dan `hr`, jadi nyawa dan kemajuannya selalu bisa dihitung ulang dari `S.hari`. Terjemahan baru cukup ditambah satu baris `Indonesia = English` di `bahasa-en.js`, lalu jalankan `python3 uji/bahasa.py`.

## Memperbarui

Setelah mengubah berkas apa pun, jalankan `python3 alat/rakit.py`, baru kirim ke GitHub. Tanpa itu, HP yang sudah memasang tidak tahu ada versi baru.

## Data

Setiap orang menyimpan datanya di perangkatnya sendiri. Tidak ada akun dan tidak ada data yang dikirim ke server. Pindah perangkat lewat Pengaturan, Datamu, Unduh cadangan.

## Sumber luar

three.js (MIT), huruf Archivo (SIL Open Font License), dan model tubuh dari data MakeHuman (CC0). Karakter Gifargo, kota, kartu, dan musiknya dibuat untuk aplikasi ini.
