import sys
W='/home/user/la-web/'
L=open(W+'orig.html').read().split('\n')
player=open(W+'player.js').read().rstrip('\n').split('\n')
backend=open(W+'backend.js').read().rstrip('\n').split('\n')
# lines 762..952 (1-based) -> player ; main script starts at 592
assert L[761].startswith('/* ---------- App de jugador'), L[761]
assert L[952].startswith('/* ---------- Cargas de fuerza'), L[952]
assert L[591]=='<script>'
L = L[:591] + backend + L[591:761] + player + L[952:]
s='\n'.join(L)
def rep(a,b,count=1):
    global s
    n=s.count(a)
    if n!=count: sys.exit('count %d != %d for %r'%(n,count,a[:80]))
    s=s.replace(a,b)
rep('<title>BSA Preparación Física</title>','<title>Lucette &amp; Anabelle · Preparación física</title>')
rep('<div class="brand">BSA <span>Preparación física</span></div>','<div class="brand">Lucette &amp; Anabelle <span>Preparación física</span></div>')
s=s.replace('window.BSA_BACKEND','window.LA_BACKEND')
rep('localStorage.setItem("bsa-splash"','localStorage.setItem("la-splash"')
rep('function esRutina(x) { return !!(x && (x.rutinaRojo || x.rutinaEstiramientos)); }','function esRutina(x) { return !!(x && (x.rutinaRojo || x.rutinaEstiramientos || x.rutinaArchivo)); }')
# acciones de la app
rep('    case "parch": st.pArch = !st.pArch; render(); window.scrollTo({ top: 0 }); break;',
'''    case "ptab": st.pTab = el.dataset.v; st.pRut = ""; st.pWeek = 0; st.ptErr = ""; render(); window.scrollTo({ top: 0 }); break;
    case "prut": st.pRut = el.dataset.id; render(); window.scrollTo({ top: 0 }); break;
    case "pweek": st.pWeek = (st.pWeek || 0) + Number(el.dataset.v); render(); break;
    case "ptdel": {
      const j = st.jugadores.find(x => x.id === st.yo); if (!j) break;
      if (window.LA_BACKEND && window.LA_BACKEND.player) { try { await window.LA_BACKEND.torneo("del", { id: el.dataset.id }); } catch (e) { st.note = "No se ha podido quitar el torneo."; } render(); break; }
      j.torneos = (j.torneos || []).filter(x => !(x.porJugador && x.id === el.dataset.id)); savePlayer(j); render(); break;
    }
    case "ptadd": {
      const j = st.jugadores.find(x => x.id === st.yo); if (!j) break;
      const t = { ini: $("#pt-i").value, fin: $("#pt-f").value, nombre: $("#pt-n").value.trim().slice(0, 80), importancia: $("#pt-p").value === "principal" ? "principal" : "secundario" };
      st.ptf = t;
      if (!t.ini || !t.fin || t.fin < t.ini || (D(t.fin) - D(t.ini)) / 864e5 > 30 || t.fin < addDays(todayISO(), -1)) { st.ptErr = "No se ha podido guardar el torneo. Revisa las fechas."; render(); break; }
      st.ptErr = "";
      if (window.LA_BACKEND && window.LA_BACKEND.player) { try { await window.LA_BACKEND.torneo("add", t); st.ptf = null; } catch (e) { st.ptErr = "No se ha podido guardar el torneo. Revisa las fechas."; } render(); break; }
      j.torneos = j.torneos || []; j.torneos.push({ ...t, id: "pj" + Date.now().toString(36), porJugador: true, creado: todayISO() }); st.ptf = null; savePlayer(j); render(); break;
    }
    case "pjlang": { const j = st.jugadores.find(x => x.id === el.dataset.id); if (j) { if (el.dataset.v === "en") j.idioma = "en"; else delete j.idioma; savePlayer(j); render(); } break; }
    case "stipo": { const v = el.dataset.v; delete d.rutinaRojo; delete d.rutinaArchivo; delete d.rutinaEstiramientos; if (v === "rut") d.rutinaArchivo = true; if (v === "rojo") d.rutinaRojo = true; render(); break; }''')
rep('st.wf = null; st.wEdit = false; st.pArch = false; go("app");','st.wf = null; st.wEdit = false; st.pTab = ""; st.pRut = ""; st.pWeek = 0; go("app");')
# Jugadores: idioma de la app
rep('''      <button class="btn sm" data-act="pjficha" data-id="${j.id}" aria-expanded="${open}" style="margin-left:auto">''',
'''      <span class="row" style="gap:4px;margin-left:auto"><button class="chip${j.idioma === "en" ? " on" : ""}" data-act="pjlang" data-id="${j.id}" data-v="en">App en inglés</button><button class="chip${j.idioma === "en" ? "" : " on"}" data-act="pjlang" data-id="${j.id}" data-v="es">App en castellano</button></span>
      <button class="btn sm" data-act="pjficha" data-id="${j.id}" aria-expanded="${open}">''')
# torneos apuntados por la jugadora
rep('''<input type="text" id="t-${j.id}-${ti}-n" aria-label="Nombre del torneo" placeholder="Nombre (opcional)"''','''<input type="text" id="t-${j.id}-${ti}-n" aria-label="Nombre del torneo" placeholder="${t.porJugador ? "Lo ha apuntado ella" : "Nombre (opcional)"}" title="${t.porJugador ? "Lo ha apuntado ella desde su app" : ""}"''')
# Crear sesión: tipo
rep('''      ${esRutina(d) ? `<p class="hint" style="margin:0">${d.rutinaRojo ? "Rutina que ve el jugador cuando su semáforo está en Rojo, en lugar de su sesión de fuerza." : "Rutina de estiramientos: el jugador la consulta cuando quiera en «Archivo» de su app, con el vídeo de cada estiramiento."}''',
'''      <div><div class="eyebrow" style="margin-bottom:5px">Tipo</div><div class="row"><button class="chip${esRutina(d) ? "" : " on"}" data-act="stipo" data-v="">Sesión del calendario</button><button class="chip${d.rutinaArchivo || d.rutinaEstiramientos ? " on" : ""}" data-act="stipo" data-v="rut">Rutina (apartado Rutinas de la app)</button><button class="chip${d.rutinaRojo ? " on" : ""}" data-act="stipo" data-v="rojo">Rutina de Rojo</button></div></div>
      ${esRutina(d) ? `<p class="hint" style="margin:0">${d.rutinaRojo ? "Rutina que ve la jugadora cuando su semáforo está en Rojo, en lugar de su sesión de fuerza." : "Rutina que la jugadora consulta cuando quiera en «Rutinas» de su app, con el vídeo de cada ejercicio (warm up, movilidad, estiramientos…)."}''')
# CSS
rep('.coachbar{display:flex;',
'''.login{position:fixed;inset:0;z-index:60;background:var(--bg);overflow:auto;padding:16px}
.wday{border-top:1px solid var(--line);padding:10px 0;display:flex;flex-direction:column;gap:6px}
.wday.today{box-shadow:inset 4px 0 0 var(--accent);padding-left:10px}
.wdh{display:flex;gap:8px;align-items:baseline}
.wsx{display:flex;flex-direction:column;gap:1px}
.coachbar{display:flex;''')
rep("""  if (!st.plan) {
    return `<section class="card blk"><h2>Crea tu temporada</h2>""", """  if (!st.plan) {
    const seed = window.LA_BACKEND && !st.sesiones.length && !st.ejercicios.length ? `<section class="card blk"><h2>Empieza con lo que ya tienes en BSA</h2>
      <p class="muted" style="margin:0">Copia aquí la biblioteca de ejercicios (con sus vídeos), las sesiones, las rutinas y la temporada ATR de BSA. Después lo cambias todo a tu gusto: en BSA no se toca nada.</p>
      <div class="row"><button class="btn primary" data-act="seedbsa">Copiar desde BSA</button><span class="small muted" role="status">${esc(st.seedMsg || "")}</span></div></section>` : "";
    return seed + `<section class="card blk"><h2>O crea tu temporada desde cero</h2>""")
rep('    case "pjlang":', """    case "seedbsa": {
      st.seedMsg = "Copiando…"; render();
      try { const o = await fetch("seed.json", { cache: "no-store" }).then(r => r.json()); await window.LA_BACKEND.importDocs(o.docs); st.seedMsg = ""; st.note = ""; }
      catch (e) { st.seedMsg = "No se ha podido copiar. Inténtalo otra vez."; }
      render(); break;
    }
    case "pjlang":""")
exec(open('/home/user/tools/patch_dias.py').read())
exec(open('/home/user/tools/patch_pwa.py').read())
exec(open('/home/user/tools/patch_tok.py').read())
exec(open('/home/user/tools/patch_foto.py').read())
exec(open('/home/user/tools/patch_splash.py').read())
exec(open('/home/user/tools/patch_splash2.py').read())
exec(open('/home/user/tools/patch_ver.py').read())
exec(open('/home/user/tools/patch_audio.py').read())
exec(open('/home/user/tools/patch_panel.py').read())
exec(open('/home/user/tools/patch_mvex.py').read())
exec(open('/home/user/tools/patch_turnos.py').read())
exec(open('/home/user/tools/patch_alt.py').read())
exec(open('/home/user/tools/patch_mishoras.py').read())
open(W+'index.html','w').write(s)
print('ok', s.count('\n'))
