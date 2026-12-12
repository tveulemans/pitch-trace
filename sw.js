/* Service worker for Pitch.
 * Network first, so a new deploy shows up on the next load; the cache is the
 * offline fallback. Bump CACHE only if you rename or remove files. */
const CACHE = 'pitch-trace-v35';
const CORE = [
  './',
  'index.html',
  'kit/kit.css',
  'kit/fonts/inter-latin-400-normal.woff2',
  'kit/fonts/inter-latin-500-normal.woff2',
  'kit/fonts/inter-latin-600-normal.woff2',
  'kit/fonts/space-grotesk-latin-500-normal.woff2',
  'kit/fonts/space-grotesk-latin-600-normal.woff2',
  'kit/fonts/space-grotesk-latin-700-normal.woff2',
  'styles.css',
  'pitch.js',
  'midi.js',
  'scoring.js',
  'exercises.js',
  'library.js',
  'sync.js',
  'scoreimport.js',
  'app.js',
  'manifest.webmanifest',
  'icons/icon.svg',
  'icons/icon-192.png',
  'icons/icon-512.png',
  'icons/apple-touch-icon.png',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE).then((cache) => cache.addAll(CORE)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  event.respondWith(
    fetch(req.url, { cache: 'no-cache' })   // revalidate, so a script is never served from the browser's 10-minute HTTP cache
      .then((res) => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then((cache) => cache.put(req, copy));
        }
        return res;
      })
      .catch(() =>
        caches.match(req).then((hit) => hit || (req.mode === 'navigate' ? caches.match('index.html') : Response.error()))
      )
  );
});
