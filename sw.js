/* Necesario para poder instalar la app. No guarda nada: siempre pide la versión más reciente */
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", () => {});
