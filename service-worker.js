// Minimal cache-first service worker (HTTPS or localhost required)
const CACHE = "pycalc-cache-v1";
const FILES = ["./", "./index.html", "./main.py", "./manifest.webmanifest"];

self.addEventListener("install", (e) => {
  e.waitUntil(
    caches.open(CACHE).then((cache) => cache.addAll(FILES)).then(self.skipWaiting())
  );
});

self.addEventListener("activate", (e) => {
  e.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", (e) => {
  const url = new URL(e.request.url);
  if (url.origin === location.origin) {
    e.respondWith(caches.match(e.request).then((c) => c || fetch(e.request)));
  }
});
