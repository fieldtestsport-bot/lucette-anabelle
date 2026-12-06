rep('    case "splash": st.splashOff = todayISO();', '    case "splash": st.splashOff = todayISO(); st.splashAt = Date.now();')
rep('function splashHtml(j) {\n', '''/* En el móvil la app instalada no se cierra de verdad: al volver tras un rato fuera, vuelve a salir la portada */
let laHidden = 0;
document.addEventListener("visibilitychange", () => {
  if (document.hidden) { laHidden = Date.now(); return; }
  if (laHidden && Date.now() - laHidden > 30000 && st.splashOff && !st.coach) { st.splashOff = ""; try { render(); } catch (e) { } }
});
window.addEventListener("pageshow", e => { if (e.persisted && !st.coach) { st.splashOff = ""; try { render(); } catch (er) { } } });
function splashHtml(j) {
''')
