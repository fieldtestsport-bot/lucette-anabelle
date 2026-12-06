# Subir y bajar ejercicios dentro de un bloque al crear/editar sesión
rep('''      <button class="x" data-act="delex" ${a} aria-label="Quitar ejercicio">×</button></div>`; }).join("")}''',
'''      <div class="exmv"><button class="mv" data-act="mvex" ${a} data-v="-1"${ei === 0 ? " disabled" : ""} aria-label="Subir ejercicio" title="Subir">↑</button><button class="mv" data-act="mvex" ${a} data-v="1"${ei === b.ejercicios.length - 1 ? " disabled" : ""} aria-label="Bajar ejercicio" title="Bajar">↓</button><button class="x" data-act="delex" ${a} aria-label="Quitar ejercicio">×</button></div></div>`; }).join("")}''')
rep('''    case "delex": d.bloques[Number(el.dataset.b)].ejercicios.splice(Number(el.dataset.e), 1); render(); break;''',
'''    case "delex": d.bloques[Number(el.dataset.b)].ejercicios.splice(Number(el.dataset.e), 1); render(); break;
    case "mvex": { const xs = d.bloques[Number(el.dataset.b)].ejercicios, i = Number(el.dataset.e), k = i + Number(el.dataset.v); if (k >= 0 && k < xs.length) { [xs[i], xs[k]] = [xs[k], xs[i]]; } render(); const nb = document.querySelector(`[data-act="mvex"][data-b="${el.dataset.b}"][data-e="${k}"][data-v="${el.dataset.v}"]`); if (nb && !nb.disabled) nb.focus(); break; }''')
rep('''.exh,.ex{display:grid;grid-template-columns:minmax(0,2.2fr) 64px 84px 96px 74px 140px 64px 34px;gap:6px;align-items:center}''',
'''.exh,.ex{display:grid;grid-template-columns:minmax(0,2.2fr) 64px 84px 96px 74px 140px 64px 104px;gap:6px;align-items:center}
.exmv{display:flex;gap:4px;align-items:center;justify-content:flex-end}''')
rep('''  .ex > :nth-child(6){grid-column:3 / 5}''', '''  .ex > :nth-child(6){grid-column:3 / 5}
  .ex > .exmv{grid-column:1 / -1}''')
