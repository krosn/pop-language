/* Service worker: lets the site (and the audio you have opened) work offline, while still rolling out updates.
   - Pages, scripts, styles and JSON: network first, so a deploy shows up on the next load; the cache is the offline fallback.
   - Audio clips (content/audio/...): cache first. They are content-addressed (the file name is a hash), so they never change.
   - Fonts: cache first.
   Bump VERSION to drop the old page cache. The audio cache is kept across versions on purpose. */
const VERSION = "v2";
const BASE = new URL("./", self.registration.scope).pathname;   // works at the site root or in a sub-folder
const PAGES = "pop-language-pages-" + VERSION;
const AUDIO = "pop-language-audio-v1";
const FONTS = "pop-language-fonts-v1";

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith("pop-language-pages-") && k !== PAGES) await caches.delete(k);
  await self.clients.claim();
})()));

async function networkFirst(req) {
  const cache = await caches.open(PAGES);
  try {
    const res = await fetch(req);
    if (res.ok) cache.put(req, res.clone());
    return res;
  } catch (e) {
    const hit = await cache.match(req, { ignoreSearch: req.mode === "navigate" });
    if (hit) return hit;
    throw e;
  }
}

async function cacheFirst(req, name) {
  const cache = await caches.open(name);
  const hit = await cache.match(req.url);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok || res.type === "opaque") cache.put(req.url, res.clone());
  return res;
}

/* Safari asks for audio with a Range header and needs a 206 back, so slice a cached full response ourselves. */
async function audio(req) {
  const range = req.headers.get("range");
  let full;
  const cache = await caches.open(AUDIO);
  full = await cache.match(req.url);
  if (!full) {
    try {
      const res = await fetch(req.url);               // fetch the whole file (without Range) and keep it
      if (!res.ok) return fetch(req);
      cache.put(req.url, res.clone());
      full = res;
    } catch (e) { return fetch(req); }
  }
  if (!range) return full;
  const m = /bytes=(\d*)-(\d*)/.exec(range), buf = await full.arrayBuffer();
  const start = m && m[1] ? +m[1] : 0, end = m && m[2] ? Math.min(+m[2], buf.byteLength - 1) : buf.byteLength - 1;
  return new Response(buf.slice(start, end + 1), { status: 206, headers: {
    "Content-Type": full.headers.get("Content-Type") || "audio/mpeg",
    "Content-Range": `bytes ${start}-${end}/${buf.byteLength}`,
    "Content-Length": String(end - start + 1), "Accept-Ranges": "bytes" } });
}

self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET") return;
  if (url.origin === location.origin) {
    if (url.pathname.startsWith(BASE + "content/audio/")) return e.respondWith(audio(req));
    return e.respondWith(networkFirst(req));
  }
  if (/(^|\.)fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) e.respondWith(cacheFirst(req, FONTS));
});
