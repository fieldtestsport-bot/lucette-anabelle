# La app se actualiza sola: si hay una versión nueva publicada, recarga (una vez por versión)
import time
_v = str(int(time.time()))
rep('''function splashHtml(j) {
''', '''const APP_VER = "''' + _v + '''";
async function checkVer() {
  try {
    const h = await fetch(location.pathname + "?nv=" + Date.now(), { cache: "no-store" }).then(r => r.text());
    const m = h.match(/const APP_VER = "(\\d+)"/);
    if (!m || m[1] === APP_VER || +m[1] < +APP_VER) return;
    if (sessionStorage.getItem("la-reload") === m[1]) return;
    if (typeof typing === "function" && typing()) return;
    sessionStorage.setItem("la-reload", m[1]); location.reload();
  } catch (e) { }
}
document.addEventListener("visibilitychange", () => { if (!document.hidden) checkVer(); });
setTimeout(checkVer, 3000); setInterval(checkVer, 10 * 60 * 1000);
function splashHtml(j) {
''')
