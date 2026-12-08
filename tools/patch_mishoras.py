# "Mis horas" del preparador, igual que en BSA: entrenamientos (h × €/h), evaluaciones y recoger jugadores a precio fijo
rep('''    <a href="#cargas" data-v="cargas">Cargas</a>
''', '''    <a href="#cargas" data-v="cargas">Cargas</a>
    <a href="#horas" data-v="horas">Horas</a>
''')
rep('''const VIEWS = ["panel", "calendario", "sesiones", "crear", "jugadores", "biblioteca", "cargas",''', '''const VIEWS = ["panel", "calendario", "sesiones", "crear", "jugadores", "biblioteca", "cargas", "horas",''')
rep('''  else if (st.view === "panel") html = vPanel();
''', '''  else if (st.view === "panel") html = vPanel();
  else if (st.view === "horas") html = vHoras();
''')
rep('''  db.collection("registros").onSnapshot(s => { st.registros = s.docs.map(d => ({ ...clone(d.data()), id: d.id })); got("r"); }, fail);
''', '''  db.collection("registros").onSnapshot(s => { st.registros = s.docs.map(d => ({ ...clone(d.data()), id: d.id })); got("r"); }, fail);
  if (st.coach) {
    db.collection("horas").onSnapshot(s => { st.horas = s.docs.map(d => ({ ...clone(d.data()), fecha: d.id })); if (st.ready && st.view === "horas") render(true); }, () => { });
    db.doc("config/horas").onSnapshot(s => { st.precios = s.exists ? { ...HPRE, ...clone(s.data()) } : { ...HPRE }; if (st.ready && st.view === "horas") render(true); }, () => { });
  }
''')
rep('''.psum{font-size:14px;color:var(--muted)}''', '''.psum{font-size:14px;color:var(--muted)}
.hr-f{display:grid;grid-template-columns:1fr 1fr;gap:10px 8px}
.hr-f3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;align-items:end}
.hr-t td,.hr-t th{white-space:nowrap}
.hr-t td.n,.hr-t th.n{text-align:right}
.hr-mes{display:flex;justify-content:space-between;align-items:center}
.hr-mes h2{margin:0;font-size:24px}
.hr-tot{display:flex;gap:18px;flex-wrap:wrap;align-items:baseline}
.hr-tot strong{font-size:20px}
@media (max-width:640px){.hr-f,.hr-f3{grid-template-columns:1fr}}
@media print{header,nav,.hr-form,.hr-noprint,.note,.splash{display:none!important}body{background:#fff}.card{border:0;box-shadow:none}.hr-print-title{display:block!important}}''')
rep('''/* ---------- Panel ---------- */''', '''/* ---------- Mis horas (preparador) ---------- */
const HPRE = { hora: 25, ev: 70, rec: 20 };
const eur = x => (Math.round((+x || 0) * 100) / 100).toLocaleString("es-ES", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €";
const hnum = x => String(Math.round((+x || 0) * 100) / 100).replace(".", ",");
function hImporte(d) { return (+d.h || 0) * (+d.precio || 0) + (+d.ev || 0) * (+d.precioEv || 0) + (d.recoger ? +d.precioRec || 0 : 0); }
function hDia(iso) { const d = D(iso); return ["dom", "lun", "mar", "mié", "jue", "vie", "sáb"][d.getUTCDay()] + " " + d.getUTCDate() + " " + MES[d.getUTCMonth()]; }
function vHoras() {
  const P = st.precios || HPRE, ed = st.hEdit ? (st.horas || []).find(x => x.fecha === st.hEdit) : null;
  const f = st.hForm || (st.hForm = ed ? { fecha: ed.fecha, precio: ed.precio, h: ed.h || "", ev: ed.ev || "", recoger: !!ed.recoger, nota: ed.nota || "" } : { fecha: todayISO(), precio: P.hora, h: "", ev: "", recoger: false, nota: "" });
  const mes = st.hMes || todayISO().slice(0, 7), [yy, mm] = mes.split("-").map(Number);
  const dias = (st.horas || []).filter(x => x.fecha.startsWith(mes)).sort((a, b) => a.fecha.localeCompare(b.fecha));
  const totH = dias.reduce((a, d) => a + (+d.h || 0), 0), tot = dias.reduce((a, d) => a + hImporte(d), 0);
  const ent = dias.reduce((a, d) => a + (+d.h || 0) * (+d.precio || 0), 0);
  const nEv = dias.reduce((a, d) => a + (+d.ev || 0), 0), eEv = dias.reduce((a, d) => a + (+d.ev || 0) * (+d.precioEv || 0), 0);
  const nRec = dias.filter(d => d.recoger).length, eRec = dias.reduce((a, d) => a + (d.recoger ? +d.precioRec || 0 : 0), 0);
  const filas = dias.map(d => `<tr><td>${hDia(d.fecha)}${d.ev ? `<div class="small muted">Evaluaciones: ${d.ev} × ${eur(d.precioEv)}</div>` : ""}${d.recoger ? `<div class="small muted">Recoger ${eur(d.precioRec)}</div>` : ""}${d.nota ? `<div class="small muted">${esc(d.nota)}</div>` : ""}</td>
    <td class="n">${d.h ? hnum(d.h) + " h" : "—"}</td><td class="n">${d.h ? eur(d.precio) : "—"}</td><td class="n"><strong>${eur(hImporte(d))}</strong></td>
    <td class="n hr-noprint"><button class="btn sm" data-act="hedit" data-v="${d.fecha}">Cambiar</button></td></tr>`).join("");
  return `<h1>Mis horas</h1>
  <section class="card blk hr-form" style="margin-bottom:16px"><div class="eyebrow">${ed ? "Cambiar el día " + fd(ed.fecha) : "Apuntar horas"}</div>
    <div class="hr-f"><div class="field"><label for="hr-fecha">Día</label><input type="date" id="hr-fecha" value="${esc(f.fecha)}"></div>
      <div class="field"><label for="hr-precio">Precio por hora (€)</label><input type="text" inputmode="decimal" id="hr-precio" value="${esc(hnum(f.precio))}"></div></div>
    <div class="hr-f3"><div class="field"><label for="hr-h">Entrenamientos (h)</label><input type="text" inputmode="decimal" id="hr-h" placeholder="0" value="${esc(f.h === "" ? "" : hnum(f.h))}"></div>
      <div class="field"><label for="hr-ev">Evaluaciones (nº)</label><input type="text" inputmode="numeric" id="hr-ev" placeholder="0" value="${esc(f.ev)}"></div>
      <div class="field"><span class="small" style="font-weight:600">Recoger jugadores</span><label class="check" style="min-height:38px"><input type="checkbox" id="hr-rec"${f.recoger ? " checked" : ""}> ${eur(ed ? ed.precioRec : P.rec)}</label></div></div>
    <div class="field"><label for="hr-nota">Nota (opcional)</label><input type="text" id="hr-nota" placeholder="Por ejemplo: sesión extra, torneo…" value="${esc(f.nota)}"></div>
    ${st.hErr ? `<p class="err small" style="margin:0">${esc(st.hErr)}</p>` : ""}
    <div class="row">${ed ? `<button class="btn primary" data-act="hsave">Guardar cambios</button><button class="btn" data-act="hcancel">Cancelar</button><button class="btn" data-act="hdel">Quitar este día</button>` : `<button class="btn primary" data-act="hsave">Apuntar</button>`}</div>
    <p class="muted small" style="margin:0">Evaluaciones (${eur(P.ev)} cada una) y recoger jugadores (${eur(P.rec)}) son precios fijos y no suman horas. Si apuntas un día que ya tenía datos, se sustituyen.</p>
    <details${st.hPreOpen ? " open" : ""}><summary class="small">Precios habituales: ${eur(P.hora)}/h · evaluación ${eur(P.ev)} · recoger ${eur(P.rec)}</summary>
      <div class="hr-f3" style="margin-top:8px"><div class="field"><label for="hp-hora">Por hora (€)</label><input type="text" inputmode="decimal" id="hp-hora" value="${esc(hnum(P.hora))}"></div>
        <div class="field"><label for="hp-ev">Por evaluación (€)</label><input type="text" inputmode="decimal" id="hp-ev" value="${esc(hnum(P.ev))}"></div>
        <div class="field"><label for="hp-rec">Por recoger (€)</label><input type="text" inputmode="decimal" id="hp-rec" value="${esc(hnum(P.rec))}"></div></div>
      <div class="row" style="margin-top:8px"><button class="btn sm" data-act="hprecios">Guardar precios</button></div>
      <p class="muted small" style="margin:6px 0 0">Son los precios que se usan al apuntar. Cambiarlos no modifica los días que ya tienes apuntados.</p></details></section>
  <section class="card blk"><div class="hr-mes"><button class="btn sm hr-noprint" data-act="hmes" data-v="-1" aria-label="Mes anterior">◀</button><h2>${MESL[mm - 1]} ${yy}</h2><button class="btn sm hr-noprint" data-act="hmes" data-v="1" aria-label="Mes siguiente">▶</button></div>
    ${dias.length ? `<div class="tw"><table class="hr-t"><thead><tr><th>Día</th><th class="n">Horas</th><th class="n">€/h</th><th class="n">Importe</th><th class="hr-noprint"></th></tr></thead><tbody>${filas}</tbody></table></div>
    <div class="hr-tot"><span>Días: <strong>${dias.length}</strong></span><span>Horas: <strong>${hnum(totH)} h</strong></span><span>Total: <strong>${eur(tot)}</strong></span></div>
    <div class="small muted">Entrenamientos: <strong>${eur(ent)}</strong>${nEv ? ` · Evaluaciones (${nEv}): <strong>${eur(eEv)}</strong>` : ""}${nRec ? ` · Recoger jugadores (${nRec}): <strong>${eur(eRec)}</strong>` : ""}</div>
    <div class="row hr-noprint"><button class="btn" data-act="hcopy">${st.hCopied ? "Copiado ✓" : "Copiar resumen"}</button><button class="btn" data-act="hprint">Imprimir o guardar PDF</button></div>`
    : `<p class="muted">No hay nada apuntado en ${MESL[mm - 1].toLowerCase()}.</p>`}</section>`;
}
function hNum(id) { const el = $(id); if (!el) return 0; const v = String(el.value).trim().replace(",", "."); return v === "" || isNaN(+v) ? 0 : Math.max(0, +v); }
function hKeep() { if (!$("#hr-fecha")) return; st.hForm = { fecha: $("#hr-fecha").value, precio: $("#hr-precio").value.replace(",", "."), h: $("#hr-h").value.replace(",", "."), ev: $("#hr-ev").value, recoger: $("#hr-rec").checked, nota: $("#hr-nota").value }; }
function hResumen() {
  const mes = st.hMes || todayISO().slice(0, 7), [yy, mm] = mes.split("-").map(Number);
  const dias = (st.horas || []).filter(x => x.fecha.startsWith(mes)).sort((a, b) => a.fecha.localeCompare(b.fecha));
  const l = dias.map(d => { const p = []; if (d.h) p.push(hnum(d.h) + " h × " + eur(d.precio)); if (d.ev) p.push(d.ev + " evaluación" + (d.ev > 1 ? "es" : "")); if (d.recoger) p.push("recoger"); return hDia(d.fecha) + ": " + p.join(" + ") + " = " + eur(hImporte(d)) + (d.nota ? " (" + d.nota + ")" : ""); });
  const totH = dias.reduce((a, d) => a + (+d.h || 0), 0), tot = dias.reduce((a, d) => a + hImporte(d), 0);
  return `Horas ${MESL[mm - 1].toLowerCase()} ${yy} · Lucette y Anabelle\\n` + l.join("\\n") + `\\nDías: ${dias.length} · Horas: ${hnum(totH)} h · Total: ${eur(tot)}`;
}
/* ---------- Panel ---------- */''')
rep('''    case "pnwho": st.pnWho = el.dataset.v; render(); break;''', '''    case "pnwho": st.pnWho = el.dataset.v; render(); break;
    case "hsave": {
      hKeep(); const f = st.hForm, P = st.precios || HPRE; st.hErr = "";
      if (!f.fecha) { st.hErr = "Elige el día."; render(); break; }
      const h = hNum("#hr-h"), ev = Math.round(hNum("#hr-ev")), precio = hNum("#hr-precio");
      if (!h && !ev && !f.recoger) { st.hErr = "Apunta horas, evaluaciones o recoger jugadores."; render(); break; }
      const prev = (st.horas || []).find(x => x.fecha === (st.hEdit || f.fecha));
      const body = { h, precio, ev, recoger: !!f.recoger, nota: f.nota.trim(), precioEv: prev && st.hEdit ? prev.precioEv : P.ev, precioRec: prev && st.hEdit ? prev.precioRec : P.rec };
      if (!body.nota) delete body.nota;
      if (st.hEdit && st.hEdit !== f.fecha) { const old = st.hEdit; st.horas = (st.horas || []).filter(x => x.fecha !== old); enqueue(() => st.db.doc("horas/" + old).delete()); }
      st.horas = (st.horas || []).filter(x => x.fecha !== f.fecha).concat([{ ...body, fecha: f.fecha }]);
      enqueue(() => st.db.doc("horas/" + f.fecha).set(body));
      st.hMes = f.fecha.slice(0, 7); st.hEdit = ""; st.hForm = null; st.hCopied = false; render(); break;
    }
    case "hedit": st.hEdit = el.dataset.v; st.hForm = null; st.hErr = ""; render(); window.scrollTo({ top: 0, behavior: "smooth" }); break;
    case "hcancel": st.hEdit = ""; st.hForm = null; st.hErr = ""; render(); break;
    case "hdel": { const d = st.hEdit; st.horas = (st.horas || []).filter(x => x.fecha !== d); enqueue(() => st.db.doc("horas/" + d).delete()); st.hEdit = ""; st.hForm = null; render(); break; }
    case "hmes": { hKeep(); const [y, m] = (st.hMes || todayISO().slice(0, 7)).split("-").map(Number), n = new Date(Date.UTC(y, m - 1 + Number(el.dataset.v), 1)); st.hMes = n.toISOString().slice(0, 7); st.hCopied = false; render(); break; }
    case "hprecios": { hKeep(); const body = { hora: hNum("#hp-hora"), ev: hNum("#hp-ev"), rec: hNum("#hp-rec") }; st.precios = body; if (!st.hEdit && st.hForm) st.hForm.precio = body.hora; st.hPreOpen = false; enqueue(() => st.db.doc("config/horas").set(body)); render(); break; }
    case "hcopy": { const t = hResumen(); try { await navigator.clipboard.writeText(t); st.hCopied = true; } catch (e) { st.note = "No se ha podido copiar. Selecciona el texto de la tabla a mano."; } render(); break; }
    case "hprint": window.print(); break;''')
