<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.49.4/dist/umd/supabase.min.js"></script>
<script>
/* Conexión con la base de datos (Supabase). El preparador entra con su correo; cada jugadora entra con su enlace (?j=…) */
(function () {
  const URL_SB = "https://oajlqhmixwzdgqbdwlps.supabase.co";
  const KEY_SB = "sb_publishable_Ep_A6CKwZKUAkQcTkBXfHg_YN6OV2Ko";
  const params = new URLSearchParams(location.search);
  const tok = params.get("j") || "";
  const B = window.LA_BACKEND = { player: !!tok, jugador: "", email: "", error: "" };
  if (!window.supabase) { B.error = "sin conexión"; return; }
  const sb = window.supabase.createClient(URL_SB, KEY_SB, { auth: { persistSession: !tok, autoRefreshToken: !tok } });
  const cache = {}; /* path -> data */
  const docL = {}, colL = {};
  let pending = 0;
  const cl = o => JSON.parse(JSON.stringify(o));
  const snapDoc = p => ({ exists: p in cache, data: () => cl(cache[p]) });
  const snapCol = c => ({ docs: Object.keys(cache).filter(p => p.startsWith(c + "/")).sort().map(p => ({ id: p.slice(c.length + 1), data: () => cl(cache[p]) })) });
  function notify(paths) {
    const cols = new Set(paths.map(p => p.split("/")[0]));
    paths.forEach(p => (docL[p] || []).forEach(f => f(snapDoc(p))));
    cols.forEach(c => (colL[c] || []).forEach(f => f(snapCol(c))));
  }
  function replaceAll(rows) {
    const nuevo = {}; rows.forEach(r => { nuevo[r.path] = r.data; });
    const changed = [];
    new Set([...Object.keys(cache), ...Object.keys(nuevo)]).forEach(p => {
      if (JSON.stringify(cache[p]) !== JSON.stringify(nuevo[p])) { changed.push(p); if (p in nuevo) cache[p] = nuevo[p]; else delete cache[p]; }
    });
    return changed;
  }
  async function loadCoach() {
    let rows = [], from = 0;
    for (;;) {
      const { data, error } = await sb.from("docs").select("path,data").not("path", "like", "audios/%").order("path").range(from, from + 999);
      if (error) throw error;
      rows = rows.concat(data); if (data.length < 1000) break; from += 1000;
    }
    return rows;
  }
  async function loadPlayer() {
    const { data, error } = await sb.rpc("player_data", { tok });
    if (error) throw error;
    B.jugador = data.jugador;
    return data.docs || [];
  }
  let loaded = false, loadErr = null, waiters = [];
  async function refresh() {
    if (pending) return;
    try {
      const rows = B.player ? await loadPlayer() : await loadCoach();
      if (pending) return;
      const ch = replaceAll(rows);
      const first = !loaded; loaded = true;
      if (first) waiters.forEach(w => w()); else if (ch.length) notify(ch);
    } catch (e) {
      if (!loaded) { loadErr = e; B.error = /enlace no valido/.test(e && e.message || "") ? "enlace no valido" : (e && e.message || "error"); waiters.forEach(w => w()); }
    }
  }
  const whenLoaded = () => loaded || loadErr ? Promise.resolve() : new Promise(r => waiters.push(r));
  async function write(p, body) {
    pending++;
    try {
      if (B.player) {
        if (!p.startsWith("registros/") && !p.startsWith("audios/")) throw new Error("solo lectura");
        const { error } = await sb.rpc("player_save", { tok, p, d: body }); if (error) throw error;
      } else {
        const { error } = await sb.from("docs").upsert({ path: p, data: body, updated_at: new Date().toISOString() }); if (error) throw error;
      }
    } finally { pending--; }
  }
  async function remove(p) {
    pending++;
    try { const { error } = await sb.from("docs").delete().eq("path", p); if (error) throw error; } finally { pending--; }
  }
  /* Audios de wellness: se guardan aparte (audios/<jugadora>_<fecha>) y el preparador los baja solo al pulsar Escuchar */
  B.saveAudio = (p, body) => write(p, body);
  B.getAudio = async p => { const { data, error } = await sb.from("docs").select("data").eq("path", p).maybeSingle(); if (error) throw error; return data && data.data; };
  const db = {
    doc: p => ({
      set: async body => { cache[p] = cl(body); await write(p, body); },
      delete: async () => { delete cache[p]; await remove(p); },
      onSnapshot: (ok, err) => { (docL[p] = docL[p] || []).push(ok); whenLoaded().then(() => loadErr ? err && err(loadErr) : ok(snapDoc(p))); }
    }),
    collection: c => ({
      onSnapshot: (ok, err) => { (colL[c] = colL[c] || []).push(ok); whenLoaded().then(() => loadErr ? err && err(loadErr) : ok(snapCol(c))); }
    })
  };
  /* Pantalla de entrada del preparador */
  function loginScreen() {
    return new Promise(resolve => {
      const box = document.createElement("div");
      box.className = "login";
      box.innerHTML = `<form class="card blk" style="max-width:380px;margin:12vh auto 0">
        <div class="brand" style="font-size:24px">Lucette &amp; Anabelle <span>Preparación física</span></div>
        <div class="note small blk" style="margin:0;gap:8px"><div><strong>¿Eres jugadora? / Are you a player?</strong><br>Pega aquí el enlace personal que te ha enviado tu preparador. / Paste here the personal link your coach sent you.</div>
          <input type="text" id="lg-tok" placeholder="https://…?j=…" aria-label="Tu enlace / Your link" autocomplete="off" autocapitalize="off" spellcheck="false">
          <div><button class="btn primary sm" type="button" id="lg-go">Abrir mi app / Open my app</button></div><span class="err small" id="lg-tm"></span></div>
        <p class="muted small" style="margin:6px 0 0"><strong>Preparador:</strong></p>
        <div class="field"><label for="lg-e">Correo</label><input type="email" id="lg-e" autocomplete="username" required></div>
        <div class="field"><label for="lg-p">Contraseña</label><input type="password" id="lg-p" autocomplete="current-password" minlength="8" required></div>
        <p class="err small" id="lg-m" role="status" style="margin:0"></p>
        <div class="row"><button class="btn primary" type="submit">Entrar</button><button class="btn sm" type="button" id="lg-fg" style="margin-left:auto">He olvidado la contraseña</button></div></form>`;
      document.body.appendChild(box);
      const m = box.querySelector("#lg-m"), e = box.querySelector("#lg-e"), pw = box.querySelector("#lg-p");
      const say = (t, ok) => { m.textContent = t; m.className = (ok ? "ok" : "err") + " small"; };
      box.querySelector("#lg-go").addEventListener("click", () => {
        const v = box.querySelector("#lg-tok").value.trim(); let t = "";
        try { t = new URL(v).searchParams.get("j") || ""; } catch (e) { const mm = v.match(/[?&]j=([a-z0-9]+)/i); t = mm ? mm[1] : (/^[a-z0-9]{10,}$/i.test(v) ? v : ""); }
        if (!t) { box.querySelector("#lg-tm").textContent = "Ese enlace no es válido. / That link isn't valid."; return; }
        try { localStorage.setItem("la-tok", t); } catch (e) { }
        location.replace(location.pathname + "?j=" + encodeURIComponent(t));
      });
      box.querySelector("form").addEventListener("submit", async ev => {
        ev.preventDefault(); say("Entrando…", true);
        const { data, error } = await sb.auth.signInWithPassword({ email: e.value.trim(), password: pw.value });
        if (error) { say(/confirm/i.test(error.message) ? "Confirma primero tu correo con el enlace que te hemos enviado." : "Correo o contraseña incorrectos."); return; }
        box.remove(); resolve(data.session);
      });
      if (box.querySelector("#lg-new")) box.querySelector("#lg-new").addEventListener("click", async () => {
        if (!e.value.trim() || pw.value.length < 8) { say("Escribe tu correo y una contraseña de al menos 8 caracteres."); return; }
        const { data, error } = await sb.auth.signUp({ email: e.value.trim(), password: pw.value, options: { emailRedirectTo: location.origin + location.pathname } });
        if (error) { say(/registered/i.test(error.message) ? "Esa cuenta ya existe: pulsa Entrar." : "No se ha podido crear la cuenta: " + error.message); return; }
        if (data.session) { box.remove(); resolve(data.session); return; }
        say("Te hemos enviado un correo. Pulsa el enlace para confirmarlo y vuelve aquí a entrar.", true);
      });
      box.querySelector("#lg-fg").addEventListener("click", async () => {
        if (!e.value.trim()) { say("Escribe tu correo y vuelve a pulsar."); return; }
        await sb.auth.resetPasswordForEmail(e.value.trim(), { redirectTo: location.origin + location.pathname });
        say("Si el correo es correcto, te llegará un enlace para cambiar la contraseña.", true);
      });
    });
  }
  async function newPassword() {
    return new Promise(resolve => {
      const box = document.createElement("div");
      box.className = "login";
      box.innerHTML = `<form class="card blk" style="max-width:380px;margin:12vh auto 0"><h2>Nueva contraseña</h2>
        <div class="field"><label for="np-p">Contraseña (mínimo 8 caracteres)</label><input type="password" id="np-p" autocomplete="new-password" minlength="8" required></div>
        <p class="err small" id="np-m" style="margin:0"></p><div><button class="btn primary" type="submit">Guardar</button></div></form>`;
      document.body.appendChild(box);
      box.querySelector("#lg-go").addEventListener("click", () => {
        const v = box.querySelector("#lg-tok").value.trim(); let t = "";
        try { t = new URL(v).searchParams.get("j") || ""; } catch (e) { const mm = v.match(/[?&]j=([a-z0-9]+)/i); t = mm ? mm[1] : (/^[a-z0-9]{10,}$/i.test(v) ? v : ""); }
        if (!t) { box.querySelector("#lg-tm").textContent = "Ese enlace no es válido. / That link isn't valid."; return; }
        try { localStorage.setItem("la-tok", t); } catch (e) { }
        location.replace(location.pathname + "?j=" + encodeURIComponent(t));
      });
      box.querySelector("form").addEventListener("submit", async ev => {
        ev.preventDefault();
        const { error } = await sb.auth.updateUser({ password: box.querySelector("#np-p").value });
        if (error) { box.querySelector("#np-m").textContent = "No se ha podido guardar: " + error.message; return; }
        box.remove(); resolve();
      });
    });
  }
  function noCoach() {
    return new Promise(() => {
      const box = document.createElement("div");
      box.className = "login";
      box.innerHTML = `<div class="card blk" style="max-width:420px;margin:12vh auto 0">
        <h2 style="margin:0">Esta cuenta no tiene acceso</h2>
        <p style="margin:0">Esta parte es solo para el preparador. Si eres jugadora, abre el enlace personal que te ha enviado tu preparador.</p>
        <p class="muted" style="margin:0">This area is only for the coach. If you are a player, open the personal link your coach sent you.</p>
        <div><button class="btn" type="button" id="nc-out">Salir / Sign out</button></div></div>`;
      document.body.appendChild(box);
      const main = document.getElementById("main"); if (main) main.innerHTML = "";
      box.querySelector("#nc-out").addEventListener("click", async () => { await sb.auth.signOut(); location.replace(location.pathname + "?coach"); });
    });
  }
  let ready;
  if (B.player) {
    ready = (async () => { await refresh(); setInterval(refresh, 60000); document.addEventListener("visibilitychange", () => { if (!document.hidden) refresh(); }); })();
  } else {
    ready = (async () => {
      let recovery = /type=recovery/.test(location.hash);
      sb.auth.onAuthStateChange(ev => { if (ev === "PASSWORD_RECOVERY") recovery = true; });
      let { data: { session } } = await sb.auth.getSession();
      if (session && recovery) { await newPassword(); history.replaceState(null, "", location.pathname); }
      if (!session) session = await loginScreen();
      /* Solo la cuenta del preparador entra en el panel */
      let ok = false;
      try { const { data, error } = await sb.rpc("is_coach"); ok = !error && data === true; } catch (e) { ok = false; }
      if (!ok) { await noCoach(); return; }
      B.email = session.user.email || "";
      await refresh();
      setInterval(refresh, 30000);
      document.addEventListener("visibilitychange", () => { if (!document.hidden) refresh(); });
    })();
  }
  B.use = async what => {
    await ready;
    if (what === "user") return { canEdit: async () => !B.player && !!B.email };
    if (what === "db") return loadErr && B.player ? null : db;
    return null;
  };
  B.tokens = async () => { const { data, error } = await sb.from("tokens").select("token,jugador"); if (error) throw error; return data; };
  B.newToken = async jid => {
    const a = new Uint8Array(18); crypto.getRandomValues(a);
    const t = Array.from(a, x => "abcdefghijkmnpqrstuvwxyz23456789"[x % 32]).join("");
    await sb.from("tokens").delete().eq("jugador", jid);
    const { error } = await sb.from("tokens").insert({ token: t, jugador: jid }); if (error) throw error;
    return t;
  };
  B.importDocs = async docs => {
    for (let i = 0; i < docs.length; i += 200) {
      const rows = docs.slice(i, i + 200).filter(d => d && typeof d.path === "string" && /^[a-z]+\/[^\s]+$/i.test(d.path)).map(d => ({ path: d.path, data: d.data, updated_at: new Date().toISOString() }));
      const { error } = await sb.from("docs").upsert(rows); if (error) throw error;
    }
    await refresh();
  };
  /* Torneos que apunta la propia jugadora */
  B.torneo = async (accion, t) => {
    const { data, error } = await sb.rpc("player_torneo", { tok, accion, t });
    if (error) throw error;
    const p = "jugadores/" + B.jugador;
    if (cache[p]) { cache[p].torneos = data; notify([p]); }
    return data;
  };
  B.logout = async () => { await sb.auth.signOut(); location.reload(); };
})();
</script>
