# Solo "Mañana" y "Tarde": fuera "doble" / "Doble sesión"
rep('''<h2>${dbl ? "Doble sesión" : (its[0].s ? esc(its[0].s.nombre) : "Sin sesión preparada")}</h2>${dbl ? `<div>${esc(dobles)}</div>` : ""}''',
    '''<h2>${dbl ? "Mañana y tarde" : (its[0].s ? esc(its[0].s.nombre) : "Sin sesión preparada")}</h2><div>${esc(dobles)}</div>''')
rep('''      const nom = dbl ? its.map(x => `<span class="dn"><b class="tn">${x.turno === "T" ? "T" : "M"}</b>${x.s ? esc(x.s.nombre) : "Sin sesión"}</span>`).join("")
        : `<span class="dn">${its[0].s ? esc(its[0].s.nombre) : (its[0].manual ? "Sin sesión" : "—")}</span>`;''',
    '''      const nom = its.some(x => x.s) || dbl ? its.map(x => `<span class="dn"><b class="tn" title="${x.turno === "T" ? "Tarde" : "Mañana"}">${x.turno === "T" ? "T" : "M"}</b>${x.s ? esc(x.s.nombre) : "Sin sesión"}</span>`).join("")
        : `<span class="dn">${its[0].manual ? "Sin sesión" : "—"}</span>`;''')
rep('''${DIAC[d]} ${D(date).getUTCDate()}${dbl ? " · doble" : ""}</span>''', '''${DIAC[d]} ${D(date).getUTCDate()}</span>''')
rep('''`<option value="none"${cur === "none" ? " selected" : ""}>Sin sesión ${turno === "T" ? "por la tarde" : "este día"}</option>`;''',
    '''`<option value="none"${cur === "none" ? " selected" : ""}>Sin sesión ${turno === "T" ? "por la tarde" : "por la mañana"}</option>`;''')
rep('''${turno === "T" ? "Sesión de la tarde" : (dbl ? "Sesión de la mañana" : "Sesión de este día")}</label>''', '''${turno === "T" ? "Sesión de la tarde" : "Sesión de la mañana"}</label>''')
rep('''`<p class="muted">Has dejado ${dbl ? "la mañana" : "este día"} sin sesión.</p>''', '''`<p class="muted">Has dejado la mañana sin sesión.</p>''')
rep('''const tq = it.turno === "T" ? "de la tarde" : (dbl ? "de la mañana" : "de este día");''', '''const tq = it.turno === "T" ? "de la tarde" : "de la mañana";''')
rep('''return (dbl ? `<h3 class="turno">${it.turno === "T" ? "Tarde" : "Mañana"} · ${esc(it.s.nombre)}</h3>` : "") + lv''', '''return `<h3 class="turno">${it.turno === "T" ? "Tarde" : "Mañana"} · ${esc(it.s.nombre)}</h3>` + lv''')
rep('''<h2>${dbl ? "Doble sesión" : (its[0].s ? esc(its[0].s.nombre) : "Sin sesión")}</h2><div class="muted small">''', '''<h2>${dbl ? "Mañana y tarde" : (its[0].s ? esc(its[0].s.nombre) : "Sin sesión")}</h2><div class="muted small">''')
# App de las jugadoras: siempre Mañana / Tarde
rep('''const title = (all.length > 1 ? tx(it.turno === "T" ? "Tarde" : "Mañana") + " · " : "") + it.s.nombre;''', '''const title = tx(it.turno === "T" ? "Tarde" : "Mañana") + " · " + it.s.nombre;''')
rep('''${tx(all.length > 1 ? (it.turno === "T" ? "Sesión de la tarde" : "Sesión de la mañana") : "Sesión de físico")}''', '''${tx(it.turno === "T" ? "Sesión de la tarde" : "Sesión de la mañana")}''')
# Mis sesiones / resumen
rep('''${DIAC[x.dia]}${sesTurno(x) === "T" ? " tarde" : ""} · ${esc(x.nombre)}''', '''${DIAC[x.dia]} ${sesTurno(x) === "T" ? "tarde" : "mañana"} · ${esc(x.nombre)}''')
rep('''${DIAC[s.dia]}${sesTurno(s) === "T" ? " tarde" : ""} · ${esc(s.nombre)}''', '''${DIAC[s.dia]} ${sesTurno(s) === "T" ? "tarde" : "mañana"} · ${esc(s.nombre)}''')
