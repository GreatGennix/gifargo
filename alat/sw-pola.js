// SW: penjaga berkas supaya GIFARGO jalan tanpa internet. Ditulis oleh alat/rakit.py dari alat/sw-pola.js, jangan diubah langsung.
// Tiap berkas disimpan dengan sidik jarinya. Versi baru hanya mengunduh berkas yang berubah, dan baru dipakai setelah semuanya lengkap.
const BERKAS = /*BERKAS*/{}, INTI = /*INTI*/[], LAIN = /*LAIN*/[], LACI = 'gifargo';
const dasar = new URL('./', self.location).href, kunci = (k) => `${dasar}${k}?v=${BERKAS[k]}`;
async function ambil(laci, k) { if (await laci.match(kunci(k))) return; const r = await fetch(dasar + k, {cache: 'no-cache'}); if (!r.ok) throw new Error(k); const b = await r.clone().arrayBuffer(), s = [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map((x) => x.toString(16).padStart(2, '0')).join(''); if (!s.startsWith(BERKAS[k])) throw new Error('belum sama ' + k); await laci.put(kunci(k), r); }
async function semua(L, tahan) { const laci = await caches.open(LACI), antre = [...L]; await Promise.all(Array.from({length: 5}, async () => { while (antre.length) { const k = antre.shift(); try { await ambil(laci, k); } catch (e) { if (tahan) throw e; } } })); }

self.addEventListener('install', (ev) => ev.waitUntil(semua(INTI, true)));
self.addEventListener('activate', (ev) => ev.waitUntil((async () => { const laci = await caches.open(LACI), pakai = new Set(Object.keys(BERKAS).map(kunci)); await Promise.all((await laci.keys()).filter((r) => !pakai.has(r.url)).map((r) => laci.delete(r))); await self.clients.claim(); })()));
self.addEventListener('message', (ev) => { if (ev.data === 'pakai') self.skipWaiting(); else if (ev.data === 'lengkapi') ev.waitUntil(semua(LAIN, false)); });
self.addEventListener('fetch', (ev) => {
  const r = ev.request; if (r.method !== 'GET' || !r.url.startsWith(dasar)) return; let k = decodeURIComponent(new URL(r.url).pathname.slice(new URL(dasar).pathname.length)); if (k === '' || (r.mode === 'navigate' && !BERKAS[k])) k = 'index.html'; if (!BERKAS[k]) return;
  ev.respondWith((async () => { const laci = await caches.open(LACI), ada = await laci.match(kunci(k)); if (ada) return ada; const b = await fetch(dasar + k); if (b.status === 200) laci.put(kunci(k), b.clone()).catch(() => {}); return b; })());
});
