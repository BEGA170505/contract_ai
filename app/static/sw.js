const CACHE_NAME = 'contract-ai-v1';
const urlsToCache = [
  '/',
  '/login',
  '/static/manifest.json',
  'https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => {
        console.log('Opened cache');
        return cache.addAll(urlsToCache);
      })
  );
});

self.addEventListener('fetch', event => {
  const url = new URL(event.request.url);

  // Solo cachear recursos estáticos locales (JS, CSS, imágenes propias)
  // Dejar pasar sin interferir: navegación HTML, APIs, CDNs externos y redirects
  const esRecursoEstatico = url.origin === self.location.origin &&
    (url.pathname.startsWith('/static/') );

  if (!esRecursoEstatico) {
    // Dejar pasar sin tocar (navegación, login, API, CDN)
    return;
  }

  event.respondWith(
    caches.match(event.request).then(response => {
      return response || fetch(event.request, { redirect: 'follow' })
        .then(networkResponse => {
          // Solo cachear respuestas válidas
          if (networkResponse && networkResponse.status === 200) {
            const responseClone = networkResponse.clone();
            caches.open(CACHE_NAME).then(cache => cache.put(event.request, responseClone));
          }
          return networkResponse;
        });
    })
  );
});

self.addEventListener('activate', event => {
  const cacheWhitelist = [CACHE_NAME];
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.map(cacheName => {
          if (cacheWhitelist.indexOf(cacheName) === -1) {
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
});

// 🔔 PRÁCTICA 2.1: Soporte para Notificaciones Push en el Service Worker
self.addEventListener('push', event => {
  const options = {
    body: event.data ? event.data.text() : 'Nuevo contrato procesado con IA 📄✨',
    icon: 'https://cdn-icons-png.flaticon.com/192/3135/3135679.png',
    badge: 'https://cdn-icons-png.flaticon.com/192/3135/3135679.png',
    vibrate: [100, 50, 100],
    data: {
      dateOfArrival: Date.now(),
      primaryKey: 1
    },
    actions: [
      { action: 'explore', title: 'Ver Contrato' },
      { action: 'close', title: 'Cerrar' }
    ]
  };

  event.waitUntil(
    self.registration.showNotification('Contract AI - Notificación Push', options)
  );
});

// Manejo del clic en la notificación
self.addEventListener('notificationclick', event => {
  event.notification.close();
  if (event.action === 'explore') {
    event.waitUntil(clients.openWindow('/'));
  }
});
