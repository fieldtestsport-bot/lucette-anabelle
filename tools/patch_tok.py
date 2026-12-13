# La app instalada abre siempre la de la jugadora: el enlace personal va dentro del icono (manifest y URL), y si falta se puede pegar
rep('''  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => { });
''', '''  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => { });
  if (tok) {
    try {
      const base = location.origin + location.pathname;
      if (!params.get("j")) history.replaceState(null, "", location.pathname + "?j=" + encodeURIComponent(tok) + location.hash);
      const m = { name: "Lucette & Anabelle · Strength & Conditioning", short_name: "L&A", start_url: base + "?j=" + encodeURIComponent(tok), scope: base, display: "standalone", background_color: "#a84a25", theme_color: "#a84a25",
        icons: [{ src: base + "icon-192.png?v=2", sizes: "192x192", type: "image/png" }, { src: base + "icon-512.png?v=2", sizes: "512x512", type: "image/png" }, { src: base + "icon-maskable-512.png?v=2", sizes: "512x512", type: "image/png", purpose: "maskable" }] };
      const ln = document.querySelector('link[rel="manifest"]');
      if (ln) ln.href = "data:application/manifest+json," + encodeURIComponent(JSON.stringify(m));
    } catch (e) { }
  }
''')
