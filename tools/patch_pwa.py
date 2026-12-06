rep('<title>Lucette &amp; Anabelle · Preparación física</title>', '''<title>Lucette &amp; Anabelle · Preparación física</title>
<link rel="manifest" href="manifest.webmanifest?v=2">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
<link rel="icon" type="image/png" href="icon-192.png?v=2">
<meta name="theme-color" content="#0c234d">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="L&amp;A">''')
rep('  const tok = params.get("j") || "";', '''  /* El enlace de la jugadora se recuerda en el móvil, para que la app instalada abra siempre su perfil. ?coach lo olvida */
  let tok = params.get("j") || "";
  try { if (tok) localStorage.setItem("la-tok", tok); else if (params.has("coach")) localStorage.removeItem("la-tok"); else tok = localStorage.getItem("la-tok") || ""; } catch (e) { }
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => { });
  window.addEventListener("beforeinstallprompt", e => { e.preventDefault(); window.__instalar = e; if (window.render) try { render(); } catch (x) { } });''')
rep('  body += microCard(j, date, r);\n  return `<div class="pj">${head}${body}</div>`;', '  body += microCard(j, date, r) + instalarCard();\n  return `<div class="pj">${head}${body}</div>`;')
rep('function vJugador() {', '''/* Aviso para instalar la app en el móvil (pantalla de inicio) */
function enApp() { return (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true; }
function instalarCard() {
  let off = false; try { off = localStorage.getItem("la-inst") === "1"; } catch (e) { }
  if (enApp() || off) return "";
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  const how = window.__instalar ? `<button class="btn primary" data-act="instalar">${tx("Instalar la app")}</button>`
    : ios ? `<p class="small" style="margin:0">${tx("En Safari, pulsa Compartir (el cuadrado con la flecha) y después «Añadir a pantalla de inicio».")}</p>`
    : `<p class="small" style="margin:0">${tx("En Chrome, abre el menú ⋮ y pulsa «Añadir a pantalla de inicio» o «Instalar app».")}</p>`;
  return `<section class="card blk"><div class="eyebrow">${tx("Ten la app en tu móvil")}</div><p class="muted small" style="margin:0">${tx("Instálala y ábrela desde su icono, como cualquier app.")}</p>${how}<div><button class="btn sm" data-act="instno">${tx("Ahora no")}</button></div></section>`;
}
function vJugador() {''')
rep('  "Así lo ven tus jugadoras.": "Así lo ven tus jugadoras.",', '''  "Instalar la app": "Install the app", "Ten la app en tu móvil": "Get the app on your phone", "Instálala y ábrela desde su icono, como cualquier app.": "Install it and open it from its icon, like any other app.",
  "En Safari, pulsa Compartir (el cuadrado con la flecha) y después «Añadir a pantalla de inicio».": "In Safari, tap Share (the square with the arrow) and then “Add to Home Screen”.",
  "En Chrome, abre el menú ⋮ y pulsa «Añadir a pantalla de inicio» o «Instalar app».": "In Chrome, open the ⋮ menu and tap “Add to Home screen” or “Install app”.", "Ahora no": "Not now",
  "Así lo ven tus jugadoras.": "Así lo ven tus jugadoras.",''')
rep('    case "pjlang":', '''    case "instalar": if (window.__instalar) { window.__instalar.prompt(); try { await window.__instalar.userChoice; } catch (e) { } window.__instalar = null; render(); } break;
    case "instno": try { localStorage.setItem("la-inst", "1"); } catch (e) { } render(); break;
    case "pjlang":''')
