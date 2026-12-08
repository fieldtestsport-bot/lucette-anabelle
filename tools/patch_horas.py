# Horas: cada jugadora apunta sus horas de pista, físico y partido; el preparador ve totales en el Panel
HK = None
rep('''  body += microCard(j, date, r) + instalarCard();''', '''  body += horasCard(j, date) + microCard(j, date, r) + instalarCard();''')
rep('''function wellnessCard(j, date) {''', '''/* ---------- Horas del día ---------- */
const HORAS = [["pista", "Tenis (pista)"], ["fisico", "Físico"], ["partido", "Partido"]];
function horasTot(r) { const h = (r && r.horas) || {}; return HORAS.reduce((a, [k]) => a + (+h[k] || 0), 0); }
const fh = x => { x = Math.round(x * 100) / 100; return String(x).replace(".", ","); };
function horasCard(j, date) {
  const r = regOf(j.id, date), h = r.horas || {}, t = horasTot(r);
  return `<section class="card blk"><div class="eyebrow">${tx("Horas de hoy")}</div>
    <p class="muted small" style="margin:0">${tx("Apunta cuántas horas has entrenado hoy. Por ejemplo 1,5 = hora y media.")}</p>
    <div class="row">${HORAS.map(([k, l]) => `<div class="field" style="max-width:120px"><label for="h-${k}">${tx(l)}</label><input type="text" id="h-${k}" data-chg="hrs" data-k2="${k}" inputmode="decimal" min="0" max="12" step="0.25" value="${esc(h[k] ?? "")}"></div>`).join("")}</div>
    ${t ? `<div class="small"><strong>${tx("Total")}: ${fh(t)} h</strong></div>` : ""}</section>`;
}
function wellnessCard(j, date) {''')
rep('''  if (c === "rmin") {''', '''  if (c === "hrs") { const r = clone(regOf(st.yo, st.pday || todayISO())); r.horas = { ...(r.horas || {}) }; const v = String(el.value).replace(",", "."); if (v === "" || isNaN(+v)) delete r.horas[el.dataset.k2]; else r.horas[el.dataset.k2] = Math.max(0, Math.min(24, +v)); if (!Object.keys(r.horas).length) delete r.horas; if ($("#w-horas")) keepW(); saveReg(r); render(); return; }
  if (c === "rmin") {''')
# Panel: horas de hoy, de la semana y tabla semanal
rep('''      <div><div class="small muted">Aguda:crónica</div><div class="pn-big">${acwr}</div></div>''', '''      <div><div class="small muted">Aguda:crónica</div><div class="pn-big">${acwr}</div></div>
      <div><div class="small muted">Horas 7 días</div><div class="pn-big">${fh(pnDias(7).reduce((a, d) => a + horasTot(regOf(j.id, d)), 0))}<span class="small muted"> h</span></div></div>''')
rep('''    ${audioLine(r, true)}</section>`;
}
function vPanel() {''', '''    ${horasTot(r) ? `<div class="small muted">Horas hoy: ${HORAS.filter(([k]) => +(r.horas || {})[k]).map(([k, l]) => l + " " + fh(+r.horas[k]) + " h").join(" · ")}</div>` : ""}
    ${audioLine(r, true)}</section>`;
}
function pnHoras(j, n) {
  const semanas = Math.max(1, Math.ceil(n / 7)), t = todayISO(), dow = (D(t).getUTCDay() + 6) % 7, lunes = addDays(t, -dow);
  const filas = [];
  for (let w = 0; w < semanas; w++) {
    const ini = addDays(lunes, -7 * w), dias = [0, 1, 2, 3, 4, 5, 6].map(i => addDays(ini, i)).filter(d => d <= t);
    const s = {}; HORAS.forEach(([k]) => { s[k] = dias.reduce((a, d) => a + (+((regOf(j.id, d).horas || {})[k]) || 0), 0); });
    const tot = HORAS.reduce((a, [k]) => a + s[k], 0);
    filas.push(`<tr><td>${w === 0 ? "Esta semana" : fd(ini) + " – " + fd(addDays(ini, 6))}</td>${HORAS.map(([k]) => `<td>${s[k] ? fh(s[k]) : "—"}</td>`).join("")}<td><strong>${tot ? fh(tot) : "—"}</strong></td></tr>`);
  }
  return `<div><div class="small muted">Horas por semana (de lunes a domingo)</div><div class="tw"><table class="pn-t pn-h"><thead><tr><th>Semana</th>${HORAS.map(([, l]) => `<th>${l}</th>`).join("")}<th>Total</th></tr></thead><tbody>${filas.join("")}</tbody></table></div></div>`;
}
function vPanel() {''')
rep('''<div class="eyebrow">Evolución · ${esc(j.nombre)}</div>${pnWellChart(j, dias)}${pnCargaChart(j, dias)}${pnTabla(j, dias)}''',
    '''<div class="eyebrow">Evolución · ${esc(j.nombre)}</div>${pnWellChart(j, dias)}${pnCargaChart(j, dias)}${pnHoras(j, n)}${pnTabla(j, dias)}''')
# Tabla diaria: columna de horas
rep('''if (tot === null && !ua && !w.com && !w.audio) return "";''', '''if (tot === null && !ua && !w.com && !w.audio && !horasTot(r)) return "";''')
rep('''<td>${rpeTxt(r)}</td><td>${ua || "—"}</td><td>${audioLine(r, true) || ""}</td></tr>`;''', '''<td>${rpeTxt(r)}</td><td>${ua || "—"}</td><td>${horasTot(r) ? fh(horasTot(r)) : "—"}</td><td>${audioLine(r, true) || ""}</td></tr>`;''')
rep('''<th>RPE·min</th><th>UA</th><th>Comentario / audio</th>''', '''<th>RPE·min</th><th>UA</th><th>Horas</th><th>Comentario / audio</th>''')
# Inglés
rep('''"Guardar wellness": "Save wellness",''', '''"Guardar wellness": "Save wellness", "Horas de hoy": "Today's hours", "Apunta cuántas horas has entrenado hoy. Por ejemplo 1,5 = hora y media.": "Log how many hours you trained today. For example 1.5 = an hour and a half.", "Tenis (pista)": "Tennis (court)", "Físico": "Fitness", "Partido": "Match", "Total": "Total",''')
rep('.pn-t td:last-child{white-space:normal;min-width:180px}', '.pn-t td:last-child{white-space:normal;min-width:180px}\n.pn-h td:last-child{text-align:center;min-width:0}')
