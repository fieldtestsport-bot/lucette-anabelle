# Pestaña Panel del preparador: estado de hoy, evolución del wellness, carga, comentarios y audios
rep('''    <a href="#calendario" data-v="calendario">Calendario</a>
''', '''    <a href="#panel" data-v="panel">Panel</a>
    <a href="#calendario" data-v="calendario">Calendario</a>
''')
rep('''const VIEWS = ["calendario",''', '''const VIEWS = ["panel", "calendario",''')
rep('''  else if (st.view === "cargas") html = vCargas();
''', '''  else if (st.view === "cargas") html = vCargas();
  else if (st.view === "panel") html = vPanel();
''')
rep('''.psum{font-size:14px;color:var(--muted)}''', '''.psum{font-size:14px;color:var(--muted)}
.pn-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}
.pn-big{font-size:30px;font-weight:700;line-height:1}
.pn-chart{width:100%;height:auto;display:block}
.pn-chart text{font:12px var(--body,system-ui);fill:var(--muted)}
.pn-chart .gl{stroke:var(--line);stroke-width:1}
.pn-chart .ln{fill:none;stroke:var(--accent);stroke-width:2;stroke-linejoin:round;stroke-linecap:round}
.pn-chart .pt{fill:var(--accent);stroke:var(--surface);stroke-width:2}
.pn-chart .pt.low{fill:var(--nvR)}
.pn-chart .br{fill:var(--accent)}
.pn-chart .hit{fill:transparent}
.pn-chart .hit:hover + .pt,.pn-chart g:hover .br{opacity:.75}
.pn-feed > div{border-top:1px solid var(--line);padding:10px 0}
.pn-feed > div:first-child{border-top:0}
.pn-t td,.pn-t th{white-space:nowrap;text-align:center}
.pn-t td:first-child,.pn-t th:first-child,.pn-t td:last-child{text-align:left}
.pn-t td:last-child{white-space:normal;min-width:180px}''')
rep('''function vCargas() {''', '''/* ---------- Panel ---------- */
function uaDe(r) { let ua = 0; Object.values((r && r.rpe) || {}).forEach(x => { if (x && x.rpe !== undefined && x.rpe !== "") ua += Math.round(+x.rpe * +(x.min || 0)); }); return ua; }
function rpeTxt(r) { return Object.entries((r && r.rpe) || {}).filter(([, x]) => x && x.rpe !== undefined && x.rpe !== "").map(([t, x]) => `${t === "T" ? "T" : t === "M" ? "M" : ""}${x.rpe}·${x.min || 0}′`).join(" ") || "—"; }
function pnDias(n) { const t = todayISO(), out = []; for (let i = n - 1; i >= 0; i--) out.push(addDays(t, -i)); return out; }
function pnLabelDia(iso) { const d = D(iso); return ["D", "L", "M", "X", "J", "V", "S"][d.getUTCDay()] + " " + d.getUTCDate(); }
function pnWellChart(j, dias) {
  const W = 1000, H = 220, L = 30, R = 10, T = 12, B = 26, max = WITEMS.length * 5;
  const xs = i => L + (dias.length === 1 ? (W - L - R) / 2 : i * (W - L - R) / (dias.length - 1));
  const ys = v => T + (1 - v / max) * (H - T - B);
  const pts = dias.map((d, i) => { const r = regOf(j.id, d), w = r.wellness, tot = wTotal(w); return tot === null ? null : { i, d, tot, w }; });
  const grid = [0, 10, 15, 20].map(v => `<line class="gl" x1="${L}" x2="${W - R}" y1="${ys(v)}" y2="${ys(v)}"/><text x="${L - 6}" y="${ys(v) + 4}" text-anchor="end">${v}</text>`).join("");
  const step = Math.ceil(dias.length / 10);
  const xl = dias.map((d, i) => i % step === 0 || i === dias.length - 1 ? `<text x="${xs(i)}" y="${H - 6}" text-anchor="middle">${pnLabelDia(d)}</text>` : "").join("");
  let path = "", seg = [];
  pts.forEach(p => { if (p) seg.push(`${xs(p.i)},${ys(p.tot)}`); else { if (seg.length > 1) path += `<polyline class="ln" points="${seg.join(" ")}"/>`; seg = []; } });
  if (seg.length > 1) path += `<polyline class="ln" points="${seg.join(" ")}"/>`;
  const dots = pts.filter(Boolean).map(p => `<g><title>${fd(p.d)}: ${p.tot}/${max}${WITEMS.map(([k, l]) => " · " + l + " " + p.w[k]).join("")}${p.w.horas ? " · " + p.w.horas + " h de sueño" : ""}${p.w.molestia ? " · molestia: " + (p.w.zona || "sí") : ""}</title><circle class="hit" cx="${xs(p.i)}" cy="${ys(p.tot)}" r="12"/><circle class="pt${wBajo(p.w) ? " low" : ""}" cx="${xs(p.i)}" cy="${ys(p.tot)}" r="5"/></g>`).join("");
  const n = pts.filter(Boolean).length;
  return `<div><div class="small muted">Wellness total (sobre ${max}) · los puntos rojos son días bajos (10 o menos, o un 1 en alguna pregunta)</div>
    ${n ? `<svg class="pn-chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Evolución del wellness de ${esc(j.nombre)}">${grid}${xl}${path}${dots}</svg>` : `<p class="muted small">Sin wellness en estos días.</p>`}</div>`;
}
function pnCargaChart(j, dias) {
  const W = 1000, H = 170, L = 40, R = 10, T = 12, B = 26;
  const v = dias.map(d => uaDe(regOf(j.id, d)));
  const max = Math.max(100, ...v), top = Math.ceil(max / 100) * 100;
  const bw = Math.max(4, Math.min(28, (W - L - R) / dias.length - 4));
  const xs = i => L + (i + .5) * (W - L - R) / dias.length;
  const ys = x => T + (1 - x / top) * (H - T - B);
  const grid = [0, top / 2, top].map(g => `<line class="gl" x1="${L}" x2="${W - R}" y1="${ys(g)}" y2="${ys(g)}"/><text x="${L - 6}" y="${ys(g) + 4}" text-anchor="end">${g}</text>`).join("");
  const step = Math.ceil(dias.length / 10);
  const xl = dias.map((d, i) => i % step === 0 || i === dias.length - 1 ? `<text x="${xs(i)}" y="${H - 6}" text-anchor="middle">${pnLabelDia(d)}</text>` : "").join("");
  const bars = v.map((x, i) => x ? `<g><title>${fd(dias[i])}: ${x} UA (${rpeTxt(regOf(j.id, dias[i]))})</title><rect class="hit" x="${xs(i) - bw / 2 - 2}" y="${T}" width="${bw + 4}" height="${H - T - B}"/><path class="br" d="M${xs(i) - bw / 2},${ys(0)} V${ys(x) + 4} q0,-4 4,-4 h${bw - 8} q4,0 4,4 V${ys(0)} Z"/></g>` : "").join("");
  const tot = v.reduce((a, b) => a + b, 0);
  return `<div><div class="small muted">Carga diaria (RPE × minutos, UA) · total del periodo: <strong>${tot} UA</strong></div>
    ${tot ? `<svg class="pn-chart" viewBox="0 0 ${W} ${H}" role="img" aria-label="Carga diaria de ${esc(j.nombre)}">${grid}${xl}${bars}</svg>` : `<p class="muted small">Sin RPE en estos días.</p>`}</div>`;
}
function pnTabla(j, dias) {
  const filas = dias.slice().reverse().map(d => {
    const r = regOf(j.id, d), w = r.wellness || {}, tot = wTotal(r.wellness), ua = uaDe(r);
    if (tot === null && !ua && !w.com && !w.audio) return "";
    return `<tr><td>${pnLabelDia(d)} ${MES[D(d).getUTCMonth()]}</td>${WITEMS.map(([k]) => `<td>${w[k] || "—"}</td>`).join("")}
      <td>${tot === null ? "—" : `<span class="${wBajo(w) ? "warn" : "ok"}">${tot}</span>`}</td><td>${w.horas || "—"}</td><td>${w.molestia ? `<strong class="warn">${esc(w.zona || "sí")}</strong>` : "—"}</td>
      <td>${rpeTxt(r)}</td><td>${ua || "—"}</td><td>${audioLine(r, true) || ""}</td></tr>`;
  }).join("");
  return filas ? `<details><summary class="small">Ver tabla día a día</summary><div class="tw"><table class="pn-t"><thead><tr><th>Día</th>${WITEMS.map(([, l]) => `<th>${esc(l)}</th>`).join("")}<th>Total</th><th>Horas</th><th>Molestia</th><th>RPE·min</th><th>UA</th><th>Comentario / audio</th></tr></thead><tbody>${filas}</tbody></table></div></details>` : "";
}
function pnHoy(j) {
  const t = todayISO(), r = regOf(j.id, t), w = r.wellness, tot = wTotal(w), wn = wNivel(st.registros, j.id, t);
  const ua7 = pnDias(7).reduce((a, d) => a + uaDe(regOf(j.id, d)), 0), ua28 = pnDias(28).reduce((a, d) => a + uaDe(regOf(j.id, d)), 0);
  const acwr = ua28 ? (ua7 / (ua28 / 4)).toFixed(2) : "—";
  const nom = wn ? { verde: ["v", "Verde"], amarillo: ["a", "Amarillo"], rojo: ["r", "Rojo"] }[wn.id] : null;
  return `<section class="card blk"><div class="row" style="justify-content:space-between"><h3 style="margin:0">${esc(j.nombre)}</h3>${nom ? `<span class="nv ${nom[0]}">${nom[1]}</span>` : ""}</div>
    <div class="row" style="gap:22px;align-items:flex-end">
      <div><div class="small muted">Wellness hoy</div><div class="pn-big ${tot === null ? "" : wBajo(w) ? "warn" : "ok"}">${tot === null ? "—" : tot}<span class="small muted"> / ${WITEMS.length * 5}</span></div></div>
      <div><div class="small muted">Carga 7 días</div><div class="pn-big">${ua7}<span class="small muted"> UA</span></div></div>
      <div><div class="small muted">Aguda:crónica</div><div class="pn-big">${acwr}</div></div>
    </div>
    ${tot === null ? `<div class="small muted">Todavía no ha hecho el wellness de hoy.</div>` : `<div class="small muted">${WITEMS.map(([k, l]) => esc(l) + " " + w[k]).join(" · ")}${w.horas ? " · " + esc(w.horas) + " h de sueño" : ""}</div>`}
    ${w && w.molestia ? `<div class="small"><strong class="warn">Molestia: ${esc(w.zona || "sí")}</strong></div>` : ""}
    ${audioLine(r, true)}</section>`;
}
function vPanel() {
  const js = st.jugadores.slice().sort((a, b) => (a.orden || 0) - (b.orden || 0));
  if (!js.length) return `<h1>Panel</h1><p class="muted">Todavía no hay jugadoras. Añádelas en <a href="#jugadores">Jugadores</a>.</p>`;
  const n = st.pnDias || 14, who = st.pnWho || "";
  const sel = who ? js.filter(j => j.id === who) : js;
  const dias = pnDias(n);
  const feed = st.registros.filter(r => dias.includes(r.fecha) && sel.some(j => j.id === r.jugador) && r.wellness && (r.wellness.com || r.wellness.audio))
    .sort((a, b) => b.fecha.localeCompare(a.fecha));
  return `<h1>Panel</h1>
    <div class="row" style="justify-content:space-between;margin-bottom:12px">
      <div class="row">${[["", "Todas"], ...js.map(j => [j.id, j.nombre])].map(([id, l]) => `<button class="chip${who === id ? " on" : ""}" data-act="pnwho" data-v="${esc(id)}">${esc(l)}</button>`).join("")}</div>
      <div class="row">${[7, 14, 28, 56].map(d => `<button class="chip${n === d ? " on" : ""}" data-act="pndias" data-v="${d}">${d} días</button>`).join("")}</div></div>
    <div class="eyebrow">Hoy · ${fd(todayISO())}</div>
    <div class="pn-grid" style="margin:8px 0 18px">${sel.map(pnHoy).join("")}</div>
    <section class="card blk" style="margin-bottom:18px"><div class="eyebrow">Comentarios y audios · últimos ${n} días</div>
      ${feed.length ? `<div class="pn-feed">${feed.map(r => { const j = js.find(x => x.id === r.jugador); return `<div><div class="small"><strong>${esc(j ? j.nombre : r.jugador)}</strong> · ${pnLabelDia(r.fecha)} ${MES[D(r.fecha).getUTCMonth()]} · wellness ${wTotal(r.wellness) ?? "—"}/${WITEMS.length * 5}</div>${audioLine(r, true)}</div>`; }).join("")}</div>` : `<p class="muted small" style="margin:0">Ningún comentario ni audio en estos días.</p>`}</section>
    ${sel.map(j => `<section class="card blk" style="margin-bottom:18px"><div class="eyebrow">Evolución · ${esc(j.nombre)}</div>${pnWellChart(j, dias)}${pnCargaChart(j, dias)}${pnTabla(j, dias)}</section>`).join("")}`;
}
function vCargas() {''')
rep('''    case "recgo": recStart(); break;''', '''    case "pnwho": st.pnWho = el.dataset.v; render(); break;
    case "pndias": st.pnDias = Number(el.dataset.v); render(); break;
    case "recgo": recStart(); break;''')
