rep('  try { seen = seen || localStorage.getItem("la-splash") === t + "|" + j.id; } catch (e) { }\n', '  /* Sale cada vez que se abre la app, como en BSA */\n')
rep('    case "splash": try { localStorage.setItem("la-splash", todayISO() + "|" + (st.yo || "")); } catch (e) { } st.splashOff = todayISO();', '    case "splash": st.splashOff = todayISO();')
