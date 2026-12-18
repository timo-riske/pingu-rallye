/* Offline-Notfallspeicher: Beim ersten Aufruf einer Rätselseite werden ALLE Seiten
 * im Tablet gespeichert. Fällt unterwegs das Netz aus, kommen sie aus dem Speicher.
 * Bei Netz wird immer die aktuelle Version geladen (mit 4 s Zeitlimit).
 *
 * Wichtig: Kommt eine neue Datei dazu, hier in DATEIEN eintragen und VERSION erhöhen.
 */
var VERSION = "pingu-rallye-v4";

var DATEIEN = [
  "./",
  "assets/style.css",
  "assets/rallye.js",
  "assets/img/weltkarte.svg",
  "assets/img/fussspuren.svg",
  "assets/img/kaiserpinguin.webp",
  "assets/img/koenigspinguin.webp",
  "assets/img/brillenpinguin.webp",
  "assets/img/zwergpinguin.webp",
  "assets/img/puzzle.webp",
  "r/schneeflocke/",
  "r/eiszapfen/",
  "r/eisscholle/",
  "r/polarlicht/",
  "r/iglu/",
  "r/schlitten/",
  "r/fischfang/",
  "texte/raetsel-1.md",
  "texte/raetsel-2.md",
  "texte/raetsel-3.md",
  "texte/raetsel-4.md",
  "texte/raetsel-5.md",
  "texte/raetsel-6.md",
  "texte/raetsel-7.md"
];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(VERSION).then(function (c) { return c.addAll(DATEIEN); }).then(function () {
      return self.skipWaiting();
    })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (namen) {
      return Promise.all(namen.filter(function (n) { return n !== VERSION; }).map(function (n) {
        return caches.delete(n);
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;

  e.respondWith(
    caches.open(VERSION).then(function (cache) {
      var ausDemNetz = fetch(req, { cache: "no-cache" }).then(function (antwort) {
        if (antwort.ok) cache.put(req, antwort.clone());
        return antwort;
      });
      var zeitlimit = new Promise(function (_, nein) { setTimeout(nein, 4000); });

      return Promise.race([ausDemNetz, zeitlimit]).catch(function () {
        return cache.match(req, { ignoreSearch: true }).then(function (gespeichert) {
          return gespeichert || ausDemNetz;
        });
      });
    })
  );
});
