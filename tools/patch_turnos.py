# Una sola sesión al día: nada de mañana / tarde / doble en ningún sitio
rep('''<h2>${dbl ? "Doble sesión" : (its[0].s ? esc(its[0].s.nombre) : "Sin sesión preparada")}</h2>${dbl ? `<div>${esc(dobles)}</div>` : ""}''',
    '''<h2>${esc(its.filter(x => x.s).map(x => x.s.nombre).join(" · ")) || "Sin sesión preparada"}</h2>''')
rep('''      const nom = dbl ? its.map(x => `<span class="dn"><b class="tn">${x.turno === "T" ? "T" : "M"}</b>${x.s ? esc(x.s.nombre) : "Sin sesión"}</span>`).join("")
        : `<span class="dn">${its[0].s ? esc(its[0].s.nombre) : (its[0].manual ? "Sin sesión" : "—")}</span>`;''',
    '''      const nom = its.some(x => x.s) ? its.filter(x => x.s).map(x => `<span class="dn">${esc(x.s.nombre)}</span>`).join("")
        : `<span class="dn">${its[0].manual ? "Sin sesión" : "—"}</span>`;''')
rep('''${DIAC[d]} ${D(date).getUTCDate()}${dbl ? " · doble" : ""}</span>''', '''${DIAC[d]} ${D(date).getUTCDate()}</span>''')
rep('''`<option value="none"${cur === "none" ? " selected" : ""}>Sin sesión ${turno === "T" ? "por la tarde" : "este día"}</option>`;''',
    '''`<option value="none"${cur === "none" ? " selected" : ""}>Sin sesión este día</option>`;''')
rep('''${turno === "T" ? "Sesión de la tarde" : (dbl ? "Sesión de la mañana" : "Sesión de este día")}</label>''', '''Sesión de este día</label>''')
rep('''`<p class="muted">Has dejado ${dbl ? "la mañana" : "este día"} sin sesión.</p>''', '''`<p class="muted">Has dejado este día sin sesión.</p>''')
rep('''if (!it.s) return it.turno === "T" ? `<p class="muted">Has dejado la tarde sin sesión.</p><div class="row"><button class="btn sm" data-act="autoses" data-t="T">Deshacer</button></div>` : ''',
    '''if (!it.s) return it.turno === "T" ? (it.manual ? `<div class="row"><button class="btn sm" data-act="autoses" data-t="T">Deshacer</button></div>` : "") : ''')
rep('''const tq = it.turno === "T" ? "de la tarde" : (dbl ? "de la mañana" : "de este día");''', '''const tq = "de este día";''')
rep('''return (dbl ? `<h3 class="turno">${it.turno === "T" ? "Tarde" : "Mañana"} · ${esc(it.s.nombre)}</h3>` : "") + lv''', '''return (dbl ? `<h3 class="turno">${esc(it.s.nombre)}</h3>` : "") + lv''')
rep('''<h2>${dbl ? "Doble sesión" : (its[0].s ? esc(its[0].s.nombre) : "Sin sesión")}</h2><div class="muted small">''', '''<h2>${esc(its.filter(x => x.s).map(x => x.s.nombre).join(" · ")) || "Sin sesión"}</h2><div class="muted small">''')
rep('''      ${dbl || m.addT ? selFor("T") : `<div><button class="btn sm" data-act="addT">+ Sesión de tarde</button></div>`}''', '''      ${dbl ? selFor("T") : ""}''')
# Crear sesión: sin elegir turno
rep('''      <div><div class="eyebrow" style="margin-bottom:5px">Turno</div><div class="row"><button class="chip${d.turno !== "T" ? " on" : ""}" data-act="sturno" data-v="M">Mañana</button><button class="chip${d.turno === "T" ? " on" : ""}" data-act="sturno" data-v="T">Tarde (doble sesión)</button></div></div>
''', '')
# App de las jugadoras
rep('''const title = (all.length > 1 ? tx(it.turno === "T" ? "Tarde" : "Mañana") + " · " : "") + it.s.nombre;''', '''const title = it.s.nombre;''')
rep('''${tx(all.length > 1 ? (it.turno === "T" ? "Sesión de la tarde" : "Sesión de la mañana") : "Sesión de físico")}''', '''${tx("Sesión de físico")}''')
rep('''<div class="eyebrow">${tx(it.turno === "T" ? "Tarde" : "Mañana")}</div><h2>${esc(it.s.nombre)}</h2>''', '''<h2>${esc(it.s.nombre)}</h2>''')
rep('''<div class="wsx"><div class="eyebrow">${tx(it.turno === "T" ? "Tarde" : "Mañana")} · ${tx(esFuerzaGym(it.s) ? "Tuya" : "Grupo")}</div><strong>''', '''<div class="wsx"><strong>''')
rep('''${DIAC[x.dia]}${sesTurno(x) === "T" ? " tarde" : ""} · ${esc(x.nombre)}''', '''${DIAC[x.dia]} · ${esc(x.nombre)}''')
rep('''${DIAC[s.dia]}${sesTurno(s) === "T" ? " tarde" : ""} · ${esc(s.nombre)}''', '''${DIAC[s.dia]} · ${esc(s.nombre)}''')
