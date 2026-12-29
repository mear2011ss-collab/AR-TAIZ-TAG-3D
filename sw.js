// offline play: keeps the game's files on the phone. Change VERSION after replacing a model, icon or sound.
const VERSION = "taiz-2";
const HOSTS = [location.host, "cdnjs.cloudflare.com", "cdn.jsdelivr.net", "fonts.googleapis.com", "fonts.gstatic.com"];
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(
  caches.keys().then(k => Promise.all(k.filter(n => n !== VERSION).map(n => caches.delete(n)))).then(() => self.clients.claim())));

self.addEventListener("message", e => e.waitUntil((async () => {
  const c = await caches.open(VERSION);
  let ok = true;
  for (const url of e.data.files){
    const req = new Request(url, new URL(url, location).host === location.host ? {} : {mode:"no-cors"});
    if (await c.match(req)) continue;
    try { const r = await fetch(req); if (r.ok || r.type === "opaque") await c.put(req, r); else if (!/logo\.png|bg\.jpg/.test(url)) ok = false; }
    catch(err) { ok = false; }
  }
  e.source.postMessage({offline:ok});
})()));

self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || !HOSTS.includes(url.host)) return;
  if (url.pathname.endsWith(".mp4")) return; // videos go straight to the network
  const page = req.mode === "navigate" || /\.(html|json)$/.test(url.pathname);
  e.respondWith((async () => {
    const c = await caches.open(VERSION);
    if (page){ // newest page when online, the saved one when not
      try { const r = await fetch(req); if (r.ok) c.put(req, r.clone()); return r; }
      catch(err) { return (await c.match(req, {ignoreSearch:true})) || (await c.match("./")) || Response.error(); }
    }
    const hit = await c.match(req, {ignoreVary:true});
    const range = req.headers.get("range");
    if (hit && range && hit.type !== "opaque"){ // the music player asks for parts of the file
      const buf = await hit.arrayBuffer(), m = /bytes=(\d+)-(\d*)/.exec(range);
      const a = Number(m[1]), b = m[2] ? Number(m[2]) : buf.byteLength - 1;
      return new Response(buf.slice(a, b+1), {status:206, headers:{"Content-Type":hit.headers.get("Content-Type") || "audio/mpeg",
        "Content-Range":`bytes ${a}-${b}/${buf.byteLength}`, "Content-Length":String(b-a+1)}});
    }
    if (hit) return hit;
    const r = await fetch(req);
    if (!range && (r.status === 200 || r.type === "opaque")) c.put(req, r.clone());
    return r;
  })());
});
