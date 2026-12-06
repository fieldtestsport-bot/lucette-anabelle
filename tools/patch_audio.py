# Comentarios y audio (máx. 1 min) en el wellness, como en BSA
rep('''      ${f.molestia ? `<input type="text" id="w-zona" placeholder="${esc(tx("¿Dónde? (ej. hombro derecho)"))}" value="${esc(f.zona || "")}">` : ""}</div>
''', '''      ${f.molestia ? `<input type="text" id="w-zona" placeholder="${esc(tx("¿Dónde? (ej. hombro derecho)"))}" value="${esc(f.zona || "")}">` : ""}</div>
    <div class="field fwide"><label for="w-com">${tx("Comentarios (opcional)")}</label><textarea id="w-com" rows="2" placeholder="${esc(tx("Algo que quieras contar a tu preparador"))}">${esc(f.com || "")}</textarea></div>
    ${audioRec(f)}
''')
rep('''function wellnessCard(j, date) {''', '''/* ---------- Audio del wellness (máx. 1 minuto) ---------- */
const AUD_MAX = 60;
const mmss = s => Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0");
const audOk = () => !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
function audioRec(f) {
  const R = st.rec;
  let inner;
  if (R) inner = `<div class="row"><span class="warn" aria-live="polite">● ${tx("Grabando")} <span id="rec-t">${mmss(R.t || 0)}</span> / ${mmss(AUD_MAX)}</span><button class="btn primary sm" data-act="recstop">${tx("Parar")}</button></div>`;
  else if (f.audioData) inner = `<audio controls src="${f.audioData}" style="width:100%"></audio><div class="row"><span class="muted small">${mmss(f.audioDur || 0)} · ${tx("se envía al guardar")}</span><button class="btn sm" data-act="recdel">${tx("Borrar audio")}</button></div>`;
  else if (f.audio) inner = `<div class="row"><span class="ok">🎤 ${tx("Audio enviado")} (${mmss(f.audio.dur || 0)})</span><button class="btn sm" data-act="recdel">${tx("Borrar audio")}</button><button class="btn sm" data-act="recgo">${tx("Grabar otro")}</button></div>`;
  else inner = audOk() ? `<div class="row"><button class="btn sm" data-act="recgo">🎤 ${tx("Grabar audio")}</button></div>` : `<p class="muted small" style="margin:0">${tx("Este móvil no permite grabar audio desde la app.")}</p>`;
  return `<div class="wq"><strong>${tx("Audio (opcional, máximo 1 minuto)")}</strong>${inner}${st.recErr ? `<p class="err small" style="margin:0">${esc(tx(st.recErr))}</p>` : ""}</div>`;
}
async function recStart() {
  keepW(); st.recErr = "";
  let stream;
  try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); }
  catch (e) { st.recErr = "No hay permiso para usar el micrófono."; render(); return; }
  const tipos = ["audio/webm;codecs=opus", "audio/mp4", "audio/webm", "audio/ogg;codecs=opus"];
  const mime = tipos.find(t => MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(t)) || "";
  let mr;
  try { mr = new MediaRecorder(stream, mime ? { mimeType: mime, audioBitsPerSecond: 32000 } : { audioBitsPerSecond: 32000 }); }
  catch (e) { mr = new MediaRecorder(stream); }
  const chunks = [], t0 = Date.now();
  const R = st.rec = { mr, t: 0 };
  mr.ondataavailable = e => { if (e.data && e.data.size) chunks.push(e.data); };
  mr.onstop = () => {
    clearInterval(R.iv); stream.getTracks().forEach(x => x.stop());
    const dur = Math.min(AUD_MAX, Math.round((Date.now() - t0) / 1000));
    const blob = new Blob(chunks, { type: mr.mimeType || mime || "audio/webm" });
    const fr = new FileReader();
    fr.onload = () => { st.wf = st.wf || {}; st.wf.audioData = fr.result; st.wf.audioDur = dur; delete st.wf.audioDel; st.rec = null; render(); };
    fr.readAsDataURL(blob);
  };
  R.iv = setInterval(() => { R.t = (Date.now() - t0) / 1000; const el = document.getElementById("rec-t"); if (el) el.textContent = mmss(R.t); if (R.t >= AUD_MAX && mr.state === "recording") mr.stop(); }, 250);
  mr.start(1000); render();
}
function recStop() { keepW(); const R = st.rec; if (R && R.mr.state === "recording") R.mr.stop(); }
function audioLine(r, coach) {
  const w = r.wellness || {}, p = "audios/" + r.id;
  const com = w.com ? `<div class="small" style="margin-top:6px">💬 ${esc(w.com)}</div>` : "";
  if (!w.audio) return com;
  const src = (st.audios || {})[p];
  const play = src ? `<audio controls data-ap="${esc(p)}" src="${src}" style="width:100%;margin-top:6px"></audio>`
    : coach ? `<button class="btn sm" data-act="audplay" data-p="${esc(p)}" style="margin-top:6px">🎤 Escuchar audio (${mmss(w.audio.dur || 0)})</button>${st.audErr === p ? ` <span class="err small">No se ha podido cargar el audio.</span>` : ""}`
    : `<div class="small ok" style="margin-top:6px">🎤 ${tx("Audio enviado")} (${mmss(w.audio.dur || 0)})</div>`;
  return com + play;
}
function wellnessCard(j, date) {''')
# Resumen del wellness en la app: comentario y audio
rep('''${w.molestia ? (LANG === "en" ? " · Pain: " : " · Molestia: ") + esc(w.zona || tx("Sí")) : ""}</div></section>`;''',
    '''${w.molestia ? (LANG === "en" ? " · Pain: " : " · Molestia: ") + esc(w.zona || tx("Sí")) : ""}</div>${audioLine(r, false)}</section>`;''')
# Guardar
rep('''      const r = clone(regOf(st.yo, st.pday || todayISO())); const w = { ...f }; if (!w.molestia) { delete w.molestia; delete w.zona; } if (!w.horas) delete w.horas;
      r.wellness = w; saveReg(r);''', '''      if (st.rec) { st.wErr = "Para la grabación antes de guardar."; render(); break; }
      const r = clone(regOf(st.yo, st.pday || todayISO())); const w = { ...f }; if (!w.molestia) { delete w.molestia; delete w.zona; } if (!w.horas) delete w.horas; if (!w.com) delete w.com;
      const ap = "audios/" + r.id;
      delete w.audioData; delete w.audioDur; delete w.audioDel;
      if (f.audioData) { w.audio = { dur: f.audioDur || 0 }; st.audios = st.audios || {}; st.audios[ap] = f.audioData; const body = { data: f.audioData, dur: f.audioDur || 0, fecha: r.fecha }; enqueue(() => window.LA_BACKEND.saveAudio(ap, body)); }
      else if (f.audioDel) { delete w.audio; if (st.audios) delete st.audios[ap]; enqueue(() => window.LA_BACKEND.saveAudio(ap, { borrado: true, fecha: r.fecha })); }
      r.wellness = w; saveReg(r);''')
# Acciones
rep('''    case "wsave": {''', '''    case "recgo": recStart(); break;
    case "recstop": recStop(); break;
    case "recdel": keepW(); st.wf = st.wf || {}; delete st.wf.audioData; delete st.wf.audioDur; if (st.wf.audio) { delete st.wf.audio; st.wf.audioDel = true; } st.recErr = ""; render(); break;
    case "audplay": { const p = el.dataset.p; st.audErr = ""; try { const d = await window.LA_BACKEND.getAudio(p); if (!d || !d.data) throw new Error("vacío"); st.audios = st.audios || {}; st.audios[p] = d.data; } catch (e) { st.audErr = p; } render(); const au = document.querySelector(`audio[data-ap="${CSS.escape(p)}"]`); if (au) au.play().catch(() => { }); break; }
    case "wsave": {''')
rep('''    case "wcancel": st.wf = null;''', '''    case "wcancel": if (st.rec) { st.rec.mr.onstop = null; try { st.rec.mr.stop(); st.rec.mr.stream.getTracks().forEach(x => x.stop()); } catch (e) { } clearInterval(st.rec.iv); st.rec = null; } st.wf = null;''')
rep('''function keepW() { st.wf = st.wf || {}; const h = $("#w-horas"), z = $("#w-zona"); if (h) st.wf.horas = h.value.trim(); if (z) st.wf.zona = z.value.trim(); }''',
    '''function keepW() { st.wf = st.wf || {}; const h = $("#w-horas"), z = $("#w-zona"), c = $("#w-com"); if (h) st.wf.horas = h.value.trim(); if (z) st.wf.zona = z.value.trim(); if (c) st.wf.com = c.value.trim(); }''')
# Jugadores (preparador): comentario y audio del último wellness
rep('''  else parts.push("Sin wellness todavía");
  parts.push(n ? `Carga últimos 7 días: ${ua} UA en ${n} sesión${n > 1 ? "es" : ""}` : "Sin RPE en los últimos 7 días");
  return parts.join(" · ");''', '''  else parts.push("Sin wellness todavía");
  parts.push(n ? `Carga últimos 7 días: ${ua} UA en ${n} sesión${n > 1 ? "es" : ""}` : "Sin RPE en los últimos 7 días");
  return parts.join(" · ") + (lw ? audioLine(lw, true) : "");''')
# Inglés
rep('''"Guardar wellness": "Save wellness",''', '''"Guardar wellness": "Save wellness", "Comentarios (opcional)": "Comments (optional)", "Algo que quieras contar a tu preparador": "Anything you want to tell your coach", "Audio (opcional, máximo 1 minuto)": "Voice note (optional, 1 minute max)", "Grabar audio": "Record voice note", "Grabando": "Recording", "Parar": "Stop", "se envía al guardar": "sent when you save", "Borrar audio": "Delete voice note", "Audio enviado": "Voice note sent", "Grabar otro": "Record again", "Este móvil no permite grabar audio desde la app.": "This phone can't record audio from the app.", "No hay permiso para usar el micrófono.": "Microphone permission was denied.", "Para la grabación antes de guardar.": "Stop the recording before saving.",''')
