const CACHE = "taiztag-v1";
const CDN = /(^|\.)(jsdelivr\.net|cloudflare\.com|unpkg\.com|googleapis\.com|gstatic\.com)$/;
const ASSET = /\.(glb|png|jpe?g|webp|mp3|ogg|m4a|wav)$/i;

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));

// the game sends the list of its files; keep them for offline play
self.addEventListener("message", e => {
  const files = e.data && e.data.files;
  if (!files) return;
  e.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    let ok = true;
    for (const f of files) {
      try { if (!(await cache.match(f))) await cache.add(f); } catch (err) { ok = false; }
    }
    if (ok && e.source) e.source.postMessage({offline: true});
  })());
});

self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || req.headers.has("range")) return;
  if (url.origin !== location.origin && !CDN.test(url.hostname)) return;
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    const save = r => { if (r.ok || r.type === "opaque") cache.put(req, r.clone()).catch(() => {}); return r; };
    if (ASSET.test(url.pathname)) return (await cache.match(req)) || save(await fetch(req));
    try { return save(await fetch(req)); }   // pages and code: newest first
    catch (err) { const hit = await cache.match(req); if (hit) return hit; throw err; }
  })());
});
