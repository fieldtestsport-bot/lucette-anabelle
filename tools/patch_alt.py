# Una sola sesión al día y sesiones que alternan por semanas (01 semanas impares, 02 semanas pares)
rep('''function sesTurno(x) { return x.turno === "T" ? "T" : "M"; }''', '''function sesTurno(x) { return "M"; }
/* Semanas alternas: alt "1" = semanas impares de la temporada (1, 3, 5…), "2" = pares (2, 4, 6…) */
function aplicaAlt(x, date) {
  if (!x.alt) return true;
  const ini = typeof st !== "undefined" && st.plan ? st.plan.inicio : null; if (!ini) return true;
  const n = Math.floor((Date.parse(date) - Date.parse(ini)) / 6048e5) + 1;
  return (n % 2 === 1 ? "1" : "2") === String(x.alt);
}''')
rep('''sesTurno(x) === turno && (x.fases || []).includes(fase) && aplicaMeso(x, label))''', '''sesTurno(x) === turno && (x.fases || []).includes(fase) && aplicaMeso(x, label) && aplicaAlt(x, date))''')
rep('''${sesTurno(s) === "T" ? `<span class="tag plain">Tarde</span>` : ""}''', '''${s.alt ? `<span class="tag plain">Semanas ${s.alt === "1" ? "impares" : "pares"}</span>` : ""}''')
rep('''      if (s.turno !== "T") delete s.turno;''', '''      delete s.turno; if (!s.alt) delete s.alt;''')
rep('''      ${labs.length ? `<div><div class="eyebrow" style="margin-bottom:5px">Solo en estos bloques (opcional)</div>''', '''      <div><div class="eyebrow" style="margin-bottom:5px">Semanas</div><div class="row">${[["", "Todas"], ["1", "Impares (1, 3, 5…)"], ["2", "Pares (2, 4, 6…)"]].map(([v, l]) => `<button class="chip${(d.alt || "") === v ? " on" : ""}" data-act="salt" data-v="${v}">${l}</button>`).join("")}</div><p class="muted small" style="margin:4px 0 0">Para alternar dos sesiones del mismo día: una en semanas impares y la otra en pares. La semana actual es la ${st.plan ? weekIndex(st.plan.inicio, todayISO()) + 1 : "—"} de la temporada.</p></div>
      ${labs.length ? `<div><div class="eyebrow" style="margin-bottom:5px">Solo en estos bloques (opcional)</div>''')
rep('''    case "smeso": {''', '''    case "salt": if (el.dataset.v) d.alt = el.dataset.v; else delete d.alt; render(); break;
    case "smeso": {''')
