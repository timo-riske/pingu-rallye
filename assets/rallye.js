/* Pingu-Rallye – gemeinsame Logik für alle Rätselseiten.
 *
 * Jede Seite hat <body data-raetsel="N" data-typ="...">.
 * Typen: keine | zahl | auswahl | kompass | eigen (Seite bringt eigenes Skript mit)
 * Die Texte kommen aus texte/raetsel-N.md (siehe texte/LIESMICH.md).
 */
(function () {
  "use strict";

  var ROOT = new URL("../", document.currentScript.src).href;

  // ---------- Offline-Unterstützung ----------
  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) {
    navigator.serviceWorker.register(ROOT + "sw.js").catch(function () {});
  }

  // ---------- Texte ----------
  function parseTexte(md) {
    var texte = {};
    var aktuell = null;
    md.replace(/\r/g, "").split("\n").forEach(function (zeile) {
      var m = /^#\s+(\w+)\s*$/.exec(zeile);
      if (m) {
        aktuell = m[1].toLowerCase();
        texte[aktuell] = "";
      } else if (aktuell) {
        texte[aktuell] += zeile + "\n";
      }
    });
    Object.keys(texte).forEach(function (k) { texte[k] = texte[k].trim(); });
    return texte;
  }

  function inline(s) {
    return s
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  }

  function absaetze(s) {
    return (s || "")
      .split(/\n\s*\n/)
      .filter(function (a) { return a.trim(); })
      .map(function (a) { return "<p>" + inline(a.trim()).replace(/\n/g, "<br>") + "</p>"; })
      .join("");
  }

  // ---------- Pinguin mit Laterne ----------
  var PINGU_SVG =
    '<svg viewBox="0 0 150 165" aria-hidden="true">' +
    '<defs>' +
    '<radialGradient id="pg-schein"><stop offset="0" stop-color="#fff3b0" stop-opacity=".95"/><stop offset=".45" stop-color="#ffd25e" stop-opacity=".45"/><stop offset="1" stop-color="#ffd25e" stop-opacity="0"/></radialGradient>' +
    '<radialGradient id="pg-bauch" cx=".45" cy=".35"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe8f3"/></radialGradient>' +
    '<linearGradient id="pg-koerper" x1="0" x2="1"><stop offset="0" stop-color="#26365f"/><stop offset="1" stop-color="#121c38"/></linearGradient>' +
    '</defs>' +
    // Füße
    '<ellipse cx="46" cy="156" rx="14" ry="6.5" fill="#f39a1e"/>' +
    '<ellipse cx="78" cy="156" rx="14" ry="6.5" fill="#f39a1e"/>' +
    // linker Flügel (winkt)
    '<path class="fluegel-links" d="M28 78 C12 88 6 108 10 124 C18 116 26 104 32 92 Z" fill="#1a2748"/>' +
    // Körper
    '<path d="M62 18 C32 18 22 56 22 94 C22 132 38 154 62 154 C86 154 102 132 102 94 C102 56 92 18 62 18 Z" fill="url(#pg-koerper)"/>' +
    // Bauch
    '<path d="M62 58 C42 58 36 88 36 110 C36 136 47 148 62 148 C77 148 88 136 88 110 C88 88 82 58 62 58 Z" fill="url(#pg-bauch)"/>' +
    // Gesicht
    '<ellipse cx="51" cy="50" rx="11" ry="13" fill="#fff"/>' +
    '<ellipse cx="73" cy="50" rx="11" ry="13" fill="#fff"/>' +
    '<circle cx="53" cy="52" r="5" fill="#111"/><circle cx="71" cy="52" r="5" fill="#111"/>' +
    '<circle cx="54.8" cy="50" r="1.7" fill="#fff"/><circle cx="72.8" cy="50" r="1.7" fill="#fff"/>' +
    '<ellipse cx="44" cy="64" rx="5" ry="3" fill="#ff9bb0" opacity=".7"/>' +
    '<ellipse cx="80" cy="64" rx="5" ry="3" fill="#ff9bb0" opacity=".7"/>' +
    '<path d="M55 61 Q62 57 69 61 L62 71 Z" fill="#f39a1e"/>' +
    // Schal
    '<path d="M34 76 Q62 88 90 76 L92 85 Q62 97 32 85 Z" fill="#e5484d"/>' +
    '<path d="M74 84 L84 84 L88 108 L78 106 Z" fill="#c93a3f"/>' +
    '<path d="M36 79 L90 79" stroke="#fff" stroke-width="2" stroke-dasharray="4 5" opacity=".6"/>' +
    // rechter Flügel hält die Laterne
    '<path d="M96 80 C108 78 116 74 120 70 C118 82 110 94 98 102 Z" fill="#1a2748"/>' +
    // Laterne
    '<g class="laterne">' +
    '<circle class="schein" cx="118" cy="112" r="34" fill="url(#pg-schein)"/>' +
    '<path d="M118 70 L118 86" stroke="#3a3a3a" stroke-width="2"/>' +
    '<circle cx="118" cy="88" r="4" fill="none" stroke="#3a3a3a" stroke-width="2"/>' +
    '<path d="M106 96 L130 96 L126 91 L110 91 Z" fill="#3b3f4a"/>' +
    '<rect x="107" y="96" width="22" height="28" rx="4" fill="#ffe58a" stroke="#3b3f4a" stroke-width="3"/>' +
    '<path d="M118 102 C123 108 122 116 118 119 C114 116 113 108 118 102 Z" fill="#ff9f1c"/>' +
    '<path d="M118 108 C120 111 120 115 118 117 C116 115 116 111 118 108 Z" fill="#fff6c8"/>' +
    '<rect x="104" y="124" width="28" height="5" rx="2" fill="#3b3f4a"/>' +
    '</g>' +
    '</svg>';

  // ---------- Konfetti ----------
  function konfetti() {
    var zeichen = ["❄", "★", "●", "■", "❄", "🐟", "✦"];
    var farben = ["#ffd25e", "#7fc8f0", "#ffffff", "#e5484d", "#2fb36b", "#ff9bb0"];
    for (var i = 0; i < 46; i++) {
      var s = document.createElement("span");
      s.className = "konfetti";
      s.textContent = zeichen[i % zeichen.length];
      s.style.left = Math.random() * 100 + "vw";
      s.style.color = farben[i % farben.length];
      s.style.fontSize = 14 + Math.random() * 18 + "px";
      s.style.setProperty("--dx", (Math.random() * 160 - 80) + "px");
      s.style.setProperty("--dreh", (Math.random() * 720 - 360) + "deg");
      s.style.animationDuration = 2.2 + Math.random() * 2 + "s";
      s.style.animationDelay = Math.random() * 0.6 + "s";
      document.body.appendChild(s);
      setTimeout(s.remove.bind(s), 5200);
    }
  }

  // ---------- Grundgerüst ----------
  var el = {};
  var bereitAufloesen;

  var Rallye = {
    root: ROOT,
    texte: null,
    bereit: new Promise(function (r) { bereitAufloesen = r; }),
    istGeloest: false,

    geloest: function (ohneJubel) {
      if (Rallye.istGeloest) return;
      Rallye.istGeloest = true;
      el.falsch.hidden = true;
      el.aufgabe.classList.add("fertig");
      el.loesung.hidden = false;
      if (!ohneJubel) {
        konfetti();
        setTimeout(function () {
          el.loesung.scrollIntoView({ behavior: "smooth", block: "center" });
        }, 150);
      }
    },

    falsch: function () {
      el.falsch.hidden = false;
      el.falsch.classList.remove("wackeln");
      void el.falsch.offsetWidth; // Animation neu starten
      el.falsch.classList.add("wackeln");
    },

    gleich: function (a, b) {
      var norm = function (s) { return String(s).trim().toLowerCase().replace(/\s+/g, " "); };
      return norm(a) === norm(b);
    },

    absaetze: absaetze,
    inline: inline
  };
  window.Rallye = Rallye;

  // ---------- Eingebaute Aufgabentypen ----------
  var typen = {
    keine: function () {
      Rallye.geloest(true);
    },

    zahl: function (box, t) {
      var form = document.createElement("form");
      form.className = "zahl-eingabe";
      form.innerHTML =
        '<label for="zahl">Eure Antwort:</label>' +
        '<input id="zahl" type="text" inputmode="numeric" pattern="[0-9]*" autocomplete="off" maxlength="4">' +
        '<button class="knopf haupt" type="submit">Prüfen</button>';
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var feld = form.querySelector("input");
        var wert = feld.value.replace(/\D/g, "");
        if (!wert) { feld.focus(); return; }
        if (parseInt(wert, 10) === parseInt(t.antwort, 10)) {
          feld.blur();
          Rallye.geloest();
        } else {
          Rallye.falsch();
          feld.select();
        }
      });
      box.appendChild(form);
    },

    auswahl: function (box, t) {
      var liste = document.createElement("div");
      liste.className = "auswahl";
      (t.antworten || "").split("\n").forEach(function (zeile, i) {
        var m = /^\s*-\s*(\[x\]\s*)?(.+)$/i.exec(zeile);
        if (!m) return;
        var richtig = !!m[1];
        var b = document.createElement("button");
        b.type = "button";
        b.className = "knopf";
        b.innerHTML = '<span class="nummer">' + (liste.children.length + 1) + "</span><span>" + inline(m[2].trim()) + "</span>";
        b.addEventListener("click", function () {
          if (richtig) {
            b.classList.add("richtig");
            Rallye.geloest();
          } else {
            b.classList.add("daneben");
            b.disabled = true;
            Rallye.falsch();
          }
        });
        liste.appendChild(b);
      });
      box.appendChild(liste);
    },

    kompass: function (box, t) {
      var k = document.createElement("div");
      k.className = "kompass";
      k.innerHTML =
        '<svg viewBox="-100 -100 200 200" aria-hidden="true">' +
        '<circle r="96" fill="#eef6fc" stroke="#7fc8f0" stroke-width="5"/>' +
        '<circle r="70" fill="none" stroke="#bcdcf1" stroke-width="2" stroke-dasharray="4 6"/>' +
        '<path d="M0 -88 L14 -14 L88 0 L14 14 L0 88 L-14 14 L-88 0 L-14 -14 Z" fill="#14213d"/>' +
        '<path d="M0 -88 L14 -14 L0 0 Z M88 0 L14 14 L0 0 Z M0 88 L-14 14 L0 0 Z M-88 0 L-14 -14 L0 0 Z" fill="#4a5875"/>' +
        '<path d="M-60 -60 L8 -8 L-8 8 Z M60 60 L-8 8 L8 -8 Z M60 -60 L8 8 L-8 -8 Z M-60 60 L-8 -8 L8 8 Z" fill="#7fc8f0" opacity=".7"/>' +
        '<circle r="10" fill="#ffd25e" stroke="#e8a317" stroke-width="3"/>' +
        "</svg>";
      [["Norden", "r-norden"], ["Osten", "r-osten"], ["Süden", "r-sueden"], ["Westen", "r-westen"]].forEach(function (r) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "knopf " + r[1];
        b.textContent = r[0];
        b.addEventListener("click", function () {
          if (Rallye.gleich(r[0], t.antwort)) {
            b.classList.add("richtig");
            Rallye.geloest();
          } else {
            b.classList.add("daneben");
            b.disabled = true;
            Rallye.falsch();
          }
        });
        k.appendChild(b);
      });
      box.appendChild(k);
    },

    eigen: function () { /* Seite kümmert sich selbst (über Rallye.bereit) */ }
  };

  // ---------- Start ----------
  function start() {
    var body = document.body;
    var nr = body.dataset.raetsel;
    var typ = body.dataset.typ || "keine";

    el.pingu = document.querySelector(".pingu");
    el.titel = document.querySelector("[data-text=titel]");
    el.frage = document.querySelector("[data-text=frage]");
    el.aufgabe = document.querySelector(".aufgabe");
    el.falsch = document.querySelector(".falsch");
    el.loesung = document.querySelector(".loesung");
    el.loesungText = document.querySelector("[data-text=loesung]");

    if (el.pingu) el.pingu.innerHTML = PINGU_SVG;
    if (!nr) return; // Startseite: keine Texte

    fetch(ROOT + "texte/raetsel-" + nr + ".md", { cache: "no-cache" })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.text();
      })
      .then(function (md) {
        var t = parseTexte(md);
        Rallye.texte = t;
        if (t.titel) {
          el.titel.textContent = t.titel;
          document.title = t.titel + " – Pingu-Rallye";
        }
        el.frage.innerHTML = absaetze(t.frage);
        el.falsch.innerHTML = absaetze(t.falsch || "Das stimmt leider nicht. Versucht es nochmal!");
        el.loesungText.innerHTML = absaetze(t.loesung);
        (typen[typ] || typen.keine)(el.aufgabe, t);
        bereitAufloesen(t);
      })
      .catch(function (err) {
        el.frage.innerHTML =
          '<p class="fehler">Oh nein, ich konnte meine Texte nicht laden. Bitte die Seite neu laden!</p>' +
          '<p style="font-size:.7rem;color:#888">(' + inline(String(err)) + ")</p>";
      });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
