// ── Crow shared: the code every Crow card shares (the same file in every Crow project) ──
// CROW_SHARED_VERSION = 1
// Served by Home Assistant at /crow_shared/crow-shared.js from whichever installed Crow integration has the newest
// (crow_shared.py), and loaded by every Crow card from there. Each card also carries its own copy, and the newest
// loaded on the page is the one used, so a change here ships with any one Crow project.
// When this file changes: raise CROW_SHARED_VERSION above, and the VERSION inside each part that changed.

// ── Crow apps on the Home button (the same file in every Crow project) ──
// Press and hold Home on the bottom bar: the Crow apps sheet slides up, with an icon for each of the other
// Crow projects you have installed, and for each app of a project that has its own (Crow Messenger:
// Messages, Email, Feed, Contacts, Maps, Announce). Tap one to go there. A full page carries on to the
// next: swipe left and right, as on Crow Homescreen. Hold an icon (or tap it while editing) for its menu:
// Move to Page (Page 1, Page 2… or New Page, as for Crow Homescreen's widgets) and Hide. Edit and the icons
// wiggle: drag one to move it on its page, − hides it and + brings it back. The arrangement is kept on each phone, the same in every Crow project there.
// A project is listed when its integration is loaded and its card is on a dashboard: each integration
// finds where (<domain>/crow/where), and the card looks through the dashboards itself if it can't say.
// Where they are is kept on the phone, so the sheet opens at once next time.
// Future Crow projects: each integration tells the others its name, colour and icon (crow_projects.py),
// so a new project shows here without this file being updated; it goes at the end of the last page.
// Every Crow card brings its own copy; the newest version loaded is used by all of them.
(() => {
  // the newest shared code any installed Crow integration has (crow_shared.py), once per page; this copy is the fallback
  if (!window.__crowSharedAsked) {
    window.__crowSharedAsked = true;
    try {
      const sc = document.createElement('script');
      sc.src = '/crow_shared/crow-shared.js';
      sc.async = true;
      sc.onerror = () => sc.remove();
      document.head.appendChild(sc);
    } catch (_) { /* this copy is used */ }
  }
  const VERSION = 8;
  if ((window.__crowProjects?.VERSION || 0) >= VERSION) { window.__crowProjects1 = window.__crowProjects; return; }
  const S = d => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  // id: [name, integration, card, colour, icon] (the ones known when this was written)
  const LIST = {
    messenger: ['Messenger', 'crow_messenger', 'custom:crow-messenger-card', '#34C759', S('<path d="M4 12a8 7 0 1 1 3.5 5.8L4 19l1.2-3.2A6.6 6.6 0 0 1 4 12z"/>')],
    notes: ['Notes', 'crow_notes', 'custom:crow-notes-card', '#FFB800', S('<path d="M6 3.5h9l4 4v13H6z"/><path d="M15 3.5v4h4M9 12h7M9 15.5h7"/>')],
    reminders: ['Reminders', 'crow_reminders', 'custom:crow-reminders-card', '#007AFF', S('<circle cx="6" cy="7" r="1.6"/><circle cx="6" cy="12" r="1.6"/><circle cx="6" cy="17" r="1.6"/><path d="M10.5 7h9M10.5 12h9M10.5 17h9"/>')],
    timetable: ['Timetable', 'crow_timetable', 'custom:crow-timetable-card', '#5E5CE6', S('<rect x="3.5" y="5" width="17" height="15.5" rx="2.6"/><path d="M3.5 10h17M8 3v4M16 3v4M9.5 10v10.5M14.5 10v10.5M3.5 15.2h17"/>')],
    food: ['Food', 'crow_food', 'custom:crow-food-card', '#FF9500', S('<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10"/><path d="M17 21V3c-2.2 1.2-3.5 3.6-3.5 7v3h3.5"/>')],
    diabetes: ['Diabetes', 'crow_diabetes', 'custom:crow-diabetes-card', '#FF2D55', S('<path d="M12 3.2C9.6 6.6 6.5 10.4 6.5 14a5.5 5.5 0 0 0 11 0c0-3.6-3.1-7.4-5.5-10.8z"/>')],
  };
  const ORDER = ['messenger', 'notes', 'reminders', 'timetable', 'food', 'diabetes'];
  const SKIP = new Set(['homescreen']);   // Home itself
  const KEY = 'crowProjectsWhere2';
  let mem = null, asking = null;
  const load = () => { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (_) { return null; } };
  const save = v => { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (_) { /* private browsing */ } };
  const okColour = c => /^#[0-9a-f]{3,8}$/i.test(String(c || '')) ? c : '';
  // an icon from an integration: only drawing elements are kept
  const okIcon = d => {
    const s = String(d || '');
    return /^(\s*<(path|circle|rect|line|polyline|polygon|ellipse)\b[^<>]*\/>\s*)+$/i.test(s) && !/\son\w+\s*=|javascript:/i.test(s) ? S(s) : '';
  };

  // where each project's card is, with what its integration says about it: {id: {path, name, colour, icon, apps}}
  async function ask(hass, ws) {
    const out = {};
    try {
      const r = await hass.callWS({ type: ws });
      Object.entries(r?.projects || {}).forEach(([id, p]) => {
        if (!p || SKIP.has(id)) return;
        out[id] = { path: p.path || '', installed: p.installed !== false, name: p.name || '', colour: okColour(p.colour), icon: p.icon || '',
          apps: Array.isArray(p.apps) ? p.apps.filter(a => a && a.id).map(a => ({ id: String(a.id), name: String(a.name || a.id), colour: okColour(a.colour), icon: a.icon || '' })) : null };
      });
      if (r?.projects) return out;
    } catch (_) { /* an older integration, or one not restarted yet */ }
    try {
      const panels = await hass.callWS({ type: 'get_panels' });
      const dash = Object.values(panels || {}).filter(p => p.component_name === 'lovelace')
        .sort((a, b) => (a.url_path === 'lovelace' ? -1 : b.url_path === 'lovelace' ? 1 : String(a.url_path).localeCompare(String(b.url_path))));
      for (const p of dash) {
        let cfg;
        try { cfg = await hass.callWS({ type: 'lovelace/config', url_path: p.url_path === 'lovelace' ? null : p.url_path }); } catch (_) { continue; }
        (cfg?.views || []).forEach((v, i) => {
          const txt = JSON.stringify(v || {});
          ORDER.forEach(id => { if (!out[id] && txt.includes(`"${LIST[id][2]}"`)) out[id] = { path: `/${p.url_path}/${v.path || i}`, installed: true }; });
        });
      }
    } catch (_) { /* nothing more to try */ }
    return out;
  }
  async function where(hass, ws, fresh) {
    if (!mem) mem = load();
    const stale = !mem || Date.now() - (mem.t || 0) > 60e3;
    if ((stale || fresh) && !asking) {
      asking = ask(hass, ws).then(p => { mem = { t: Date.now(), p }; save(mem); return p; }).finally(() => { asking = null; });
    }
    if (mem?.p && !fresh) return mem.p;
    return asking ? await asking : mem?.p || {};
  }
  const withApp = (path, app) => `${path}${path.includes('?') ? '&' : '?'}crow_app=${encodeURIComponent(app)}`;
  // the projects to offer: installed, on a dashboard, and not the one you're in (a project with its own apps
  // shows its apps instead)
  async function list(hass, ws, here, own) {
    const comps = hass?.config?.components || [];
    const at = await where(hass, ws);
    const ids = [...ORDER, ...Object.keys(at).filter(id => !LIST[id]).sort()];
    const out = [];
    ids.forEach(id => {
      if (SKIP.has(id)) return;
      const p = at[id], known = LIST[id];
      // the project you're in: only its own apps (Crow Messenger's Messages, Email…), opened where you are
      if (id === here) {
        // (the card knows best which of its apps are on: own() gives their ids, in its order)
        let apps = p?.apps || [];
        const ids = own?.();
        if (Array.isArray(ids)) apps = ids.map(x => apps.find(a => a.id === x)).filter(Boolean);
        apps.forEach(a => out.push({ id: `${id}:${a.id}`, name: a.name, colour: a.colour || known?.[3] || '#8E8E93', icon: okIcon(a.icon) || known?.[4] || '', path: p?.path ? withApp(p.path, a.id) : '', here: true, app: a.id, group: id, groupName: p?.name || known?.[0] || '' }));
        return;
      }
      if (!p?.path || (known && !comps.includes(known[1]))) return;
      const name = p.name || known?.[0], colour = p.colour || known?.[3] || '#8E8E93', icon = okIcon(p.icon) || known?.[4] || S('<rect x="4" y="4" width="16" height="16" rx="4"/>');
      if (!name) return;
      if (p.apps?.length) p.apps.forEach(a => out.push({ id: `${id}:${a.id}`, name: a.name, colour: a.colour || colour, icon: okIcon(a.icon) || icon, path: withApp(p.path, a.id), group: id, groupName: name }));
      else out.push({ id, name, colour, icon, path: p.path });
    });
    return out;
  }

  // ── the arrangement, kept on this phone: {pages: [[id…]…], hidden: [id…]} ──
  const LKEY = 'crowAppsLayout1';
  const loadL = () => { try { const v = JSON.parse(localStorage.getItem(LKEY) || 'null'); return v && Array.isArray(v.pages) ? { pages: v.pages.filter(Array.isArray), hidden: Array.isArray(v.hidden) ? v.hidden : [] } : null; } catch (_) { return null; } };
  const saveL = v => { try { localStorage.setItem(LKEY, JSON.stringify(v)); } catch (_) { /* private browsing */ } };

  const CSS = `
.cpa { position: absolute; inset: 0; z-index: 9990; font-family: inherit; -webkit-tap-highlight-color: transparent; -webkit-user-select: none; user-select: none; }
.cpa-bg { position: absolute; inset: 0; background: rgba(0,0,0,.38); -webkit-backdrop-filter: blur(3px); backdrop-filter: blur(3px); opacity: 0; transition: opacity .22s; }
.cpa.open .cpa-bg { opacity: 1; }
.cpa-sh { position: absolute; left: 8px; right: 8px; box-sizing: border-box; border-radius: 34px; overflow: hidden; color: #fff;
  background: rgba(28,28,30,.98); border: 1px solid rgba(255,255,255,.1); box-shadow: 0 24px 60px rgba(0,0,0,.5);
  transform: translateY(24px) scale(.96); opacity: 0; transition: transform .32s cubic-bezier(.2,.9,.3,1.12), opacity .2s; }
/* Glass (only when the card is set to Glass in its editor) */
.cpa.glass .cpa-sh { background: radial-gradient(120% 60% at 25% 0%, rgba(80,160,120,.38), transparent 60%), radial-gradient(90% 70% at 85% 100%, rgba(40,90,230,.5), transparent 70%), linear-gradient(180deg, rgba(64,70,92,.9), rgba(30,36,74,.94));
  -webkit-backdrop-filter: blur(30px) saturate(1.6); backdrop-filter: blur(30px) saturate(1.6); border-color: rgba(255,255,255,.22); box-shadow: 0 24px 60px rgba(0,0,0,.5), inset 0 1px 0 rgba(255,255,255,.3); }
/* light mode */
.cpa.light .cpa-bg { background: rgba(0,0,0,.22); }
.cpa.light .cpa-sh { background: rgba(242,242,247,.98); color: #000; border-color: rgba(0,0,0,.08); box-shadow: 0 24px 60px rgba(0,0,0,.22); }
.cpa.light.glass .cpa-sh { background: linear-gradient(160deg, rgba(255,255,255,.78), rgba(255,255,255,.55)); border-color: rgba(255,255,255,.9); box-shadow: 0 24px 60px rgba(0,0,0,.2), inset 0 1px 0 #fff; }
.cpa.light .cpa-x { background: rgba(120,120,128,.16); color: #3c3c43; }
.cpa.light .cpa-l { text-shadow: none; color: #1c1c1e; }
.cpa.light .cpa-dots i { background: rgba(0,0,0,.2); } .cpa.light .cpa-dots i.on { background: #1c1c1e; }
.cpa.light .cpa-hid { background: rgba(0,0,0,.06); } .cpa.light .cpa-hid > span { color: rgba(60,60,67,.7); } .cpa.light .cpa-hi { color: #1c1c1e; }
.cpa.light .cpa-empty { color: rgba(60,60,67,.6); }
.cpa.light .cpa-mn { background: rgba(250,250,252,.96); border-color: rgba(0,0,0,.08); box-shadow: 0 18px 44px rgba(0,0,0,.2); }
.cpa.light .cpa-mh { color: rgba(60,60,67,.6); } .cpa.light .cpa-mi { color: #000; } .cpa.light .cpa-mi:hover, .cpa.light .cpa-mi:active { color: #fff; }
.cpa.light .cpa-mi.red { color: #FF3B30; } .cpa.light .cpa-ms { background: rgba(0,0,0,.1); }
.cpa.open .cpa-sh { transform: none; opacity: 1; }
.cpa-top { display: flex; align-items: center; justify-content: space-between; padding: 14px 14px 4px; gap: 8px; }
.cpa-x { width: 36px; height: 36px; border-radius: 50%; border: 0; background: rgba(255,255,255,.14); color: #e5e5ea; display: flex; align-items: center; justify-content: center; cursor: pointer; padding: 0; flex-shrink: 0; }
.cpa-x svg { width: 16px; height: 16px; }
.cpa-t { font-size: 18px; font-weight: 800; letter-spacing: -.01em; }
.cpa-ed { min-width: 62px; height: 36px; padding: 0 15px; border-radius: 18px; border: 0; background: var(--cpa-accent, #2F7BF6); color: #fff; font: inherit; font-size: 15px; font-weight: 700; cursor: pointer; flex-shrink: 0; }
.cpa-pages { display: flex; overflow-x: auto; overflow-y: hidden; scroll-snap-type: x mandatory; scrollbar-width: none; -webkit-overflow-scrolling: touch; overscroll-behavior: contain; }
.cpa-pages::-webkit-scrollbar { display: none; }
.cpa-pg { flex: 0 0 100%; scroll-snap-align: start; scroll-snap-stop: always; box-sizing: border-box; padding: 10px 10px 0; display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 94px; align-content: start; }
.cpa-it { display: flex; flex-direction: column; align-items: center; gap: 6px; cursor: pointer; position: relative; min-width: 0; touch-action: pan-x; }
.cpa-ic { position: relative; width: 58px; height: 58px; border-radius: 16px; display: flex; align-items: center; justify-content: center; color: #fff;
  background: linear-gradient(160deg, color-mix(in srgb, var(--k) 72%, #fff), var(--k)); box-shadow: 0 6px 16px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.35); transition: transform .12s; }
.cpa-ic svg { width: 29px; height: 29px; }
.cpa-l { font-size: 12px; font-weight: 600; max-width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; padding: 0 2px; text-shadow: 0 1px 2px rgba(0,0,0,.4); }
.cpa-it:active .cpa-ic { transform: scale(.92); }
.cpa-dots { display: flex; justify-content: center; gap: 8px; height: 26px; align-items: center; }
.cpa-dots i { width: 7px; height: 7px; border-radius: 50%; background: rgba(255,255,255,.35); transition: background .2s; }
.cpa-dots i.on { background: #fff; }
.cpa-hid { display: none; margin: 0 12px 12px; padding: 8px 10px; border-radius: 18px; background: rgba(0,0,0,.24); align-items: center; gap: 10px; overflow-x: auto; scrollbar-width: none; }
.cpa-hid::-webkit-scrollbar { display: none; }
.cpa.edit .cpa-hid.some { display: flex; }
.cpa-hid > span { font-size: 12px; font-weight: 700; color: rgba(255,255,255,.7); flex-shrink: 0; }
.cpa-hi { display: flex; align-items: center; gap: 7px; flex-shrink: 0; position: relative; cursor: pointer; font-size: 12.5px; font-weight: 600; padding-right: 4px; }
.cpa-hi .cpa-ic { width: 34px; height: 34px; border-radius: 10px; }
.cpa-hi .cpa-ic svg { width: 18px; height: 18px; }
.cpa-plus, .cpa-minus { position: absolute; top: -6px; left: -6px; width: 20px; height: 20px; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: #fff; font-size: 16px; font-weight: 800; line-height: 1; z-index: 2; box-shadow: 0 1px 4px rgba(0,0,0,.4); }
.cpa-plus { background: #34C759; }
.cpa-minus { display: none; background: rgba(110,110,118,.95); border: 0; padding: 0; cursor: pointer; }
.cpa.edit .cpa-minus { display: flex; }
.cpa.edit .cpa-pg .cpa-it { touch-action: none; }
.cpa.edit .cpa-pg .cpa-it:nth-child(odd) .cpa-ic { animation: cpa-w1 .26s ease-in-out infinite alternate; }
.cpa.edit .cpa-pg .cpa-it:nth-child(even) .cpa-ic { animation: cpa-w2 .26s ease-in-out infinite alternate; }
@keyframes cpa-w1 { from { transform: rotate(-2.2deg); } to { transform: rotate(1.6deg); } }
@keyframes cpa-w2 { from { transform: rotate(2deg); } to { transform: rotate(-1.8deg); } }
.cpa-it.ghost { opacity: .25; }
.cpa-drag { position: absolute; z-index: 5; pointer-events: none; display: flex; flex-direction: column; align-items: center; gap: 6px; width: 80px; }
.cpa-drag .cpa-ic { transform: scale(1.15); box-shadow: 0 18px 32px rgba(0,0,0,.55); }
.cpa-empty { grid-column: 1 / -1; align-self: center; text-align: center; font-size: 13px; color: rgba(255,255,255,.55); padding: 20px 0; }
.cpa-mn { position: absolute; z-index: 7; min-width: 210px; padding: 5px; border-radius: 15px; background: rgba(38,38,44,.94); border: 1px solid rgba(255,255,255,.16);
  -webkit-backdrop-filter: blur(24px) saturate(1.6); backdrop-filter: blur(24px) saturate(1.6); box-shadow: 0 18px 44px rgba(0,0,0,.55);
  transform: scale(.92); opacity: 0; transition: transform .18s cubic-bezier(.2,.9,.3,1.2), opacity .14s; }
.cpa-mn.on { transform: none; opacity: 1; }
.cpa-mh { padding: 7px 11px 4px; font-size: 12px; font-weight: 700; color: rgba(255,255,255,.55); }
.cpa-mi { display: flex; align-items: center; justify-content: space-between; gap: 14px; width: 100%; padding: 10px 11px; border: 0; border-radius: 10px; background: none; color: #fff; font: inherit; font-size: 15px; font-weight: 500; text-align: left; cursor: pointer; }
.cpa-mi:hover, .cpa-mi:active { background: var(--cpa-accent, #2F7BF6); }
.cpa-mi[disabled] { opacity: .45; background: none; cursor: default; }
.cpa-mi.red { color: #FF6961; } .cpa-mi.red:hover, .cpa-mi.red:active { background: #FF3B30; color: #fff; }
.cpa-mi svg { width: 17px; height: 17px; opacity: .85; flex-shrink: 0; }
.cpa-ms { height: 1px; margin: 4px 8px; background: rgba(255,255,255,.12); }
.cpa-held { transform: scale(1.12); box-shadow: 0 0 0 3px rgba(255,255,255,.35) !important; transition: transform .18s, box-shadow .18s; border-radius: 50%; }
@media (prefers-reduced-motion: reduce) { .cpa-sh, .cpa-bg { transition: none; } .cpa.edit .cpa-pg .cpa-it .cpa-ic { animation: none !important; } }
`;
  const X = S('<path d="M6 6l12 12M18 6 6 18"/>');
  const escT = t => String(t ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // o: { home: CSS selector of the Home button(s), root(): the box the sheet covers, ring(btn): the round part
  //   of the button, here: this project's id, ws: '<domain>/crow/where', hass(), go(path), accent(),
  //   pressing(bool) (optional: the card holds off redrawing its bar), notice(text) (optional),
  //   openApp(id) and apps() (optional: this project's own apps, opened where you are),
  //   look() (optional: {glass, light}; otherwise the card's data-popups/data-style and data-mode) }
  function attach(host, o) {
    if (host.__cpf) return;
    host.__cpf = true;
    let tm = 0, x0 = 0, y0 = 0, heldAt = 0, held = false, sheet = null, touching = false;
    const homeOf = e => e.composedPath().find(n => n instanceof Element && n.matches?.(o.home));
    const ringOf = b => (o.ring ? o.ring(b) : b) || b;
    const sr = () => host.shadowRoot;
    // warm up the list, so the first hold opens at once
    setTimeout(() => { const h = o.hass(); if (h) where(h, o.ws).catch(() => {}); }, 2500);

    const close = now => {
      const f = sheet;
      if (!f) return;
      sheet = null;
      f._ring?.classList.remove('cpa-held');
      f._end?.();
      if (f._bar) f._bar.style.zIndex = f._barZ;
      o.pressing?.(false);
      if (now) return void f.remove();
      f.classList.remove('open');
      setTimeout(() => f.remove(), 260);
    };
    const go = async p => { close(true); if (p.here && o.openApp) return o.openApp(p.app); await o.go(p.path); };

    const open = async btn => {
      const hass = o.hass();
      const items = hass ? await list(hass, o.ws, o.here, o.apps).catch(() => []) : [];
      if (!items.length) { o.notice?.('Install another Crow project and add its card to a dashboard, and it appears here.'); return false; }
      const root = o.root();
      if (!root || !btn.isConnected) return false;
      if (getComputedStyle(root).position === 'static') root.style.position = 'relative';
      const rs = root.getRootNode?.() || sr();
      if (rs && rs.querySelector && !rs.querySelector('style[data-cpa]')) { const st = document.createElement('style'); st.dataset.cpa = '1'; st.textContent = CSS; (rs.head || rs).appendChild(st); }
      close(true);
      const by = {};
      items.forEach(p => { by[p.id] = p; });

      // ── where the sheet goes: above the bar, as tall as the screen allows ──
      const ring = ringOf(btn), rr = root.getBoundingClientRect();
      const bar = btn.closest('nav') || btn.parentElement;
      const barTop = (bar || ring).getBoundingClientRect().top;
      const bottom = Math.max(8, rr.bottom - barTop + 10);
      const visTop = Math.max(rr.top, 0) + 12;
      const room = Math.max(250, barTop - 10 - visTop);
      const cols = 4, ROW = 94;
      const chrome = 54 + 26 + 18;     // the title row, the dots and the space below
      const rows = Math.max(2, Math.min(5, Math.floor((room - chrome - 58) / ROW)));
      const per = rows * cols;

      // ── the arrangement on this phone, with anything new added at the end ──
      let L = loadL() || { pages: [], hidden: [] };
      const known = new Set([...L.pages.flat(), ...L.hidden]);
      const fresh = items.map(p => p.id).filter(id => !known.has(id));
      if (fresh.length) {
        const pages = L.pages.length ? L.pages : [[]];
        fresh.forEach(id => {
          let last = pages[pages.length - 1];
          // (a page counts only what this card shows, as that's what fills it)
          if (last.filter(x => by[x]).length >= per) pages.push(last = []);
          last.push(id);
        });
        L = { pages, hidden: L.hidden };
        saveL(L);
      }
      // what this card shows: the ids it has, page by page (no empty pages)
      const view = () => {
        const out = [];
        L.pages.forEach(pg => {
          const v = pg.filter(id => by[id] && !L.hidden.includes(id));
          // a page fuller than this screen allows carries on to the next
          for (let i = 0; i < v.length; i += per) out.push(v.slice(i, i + per));
        });
        return out.length ? out : [[]];
      };
      let V = view(), edit = false;

      const el = sheet = document.createElement('div');
      // Glass only when the card is set to Glass in its editor; light or dark as the card is
      const lk = o.look?.() || { glass: ['data-popups', 'data-style'].some(a => host.getAttribute(a) === 'glass'), light: host.getAttribute('data-mode') === 'light' };
      el.className = 'cpa' + (lk.glass ? ' glass' : '') + (lk.light ? ' light' : '');
      const acc = o.accent?.();
      if (acc) el.style.setProperty('--cpa-accent', acc);
      el.innerHTML = `<div class="cpa-bg"></div><div class="cpa-sh" role="dialog" aria-label="Crow Apps" style="bottom:${bottom}px">
        <div class="cpa-top"><button type="button" class="cpa-x" aria-label="Close">${X}</button><span class="cpa-t">Crow Apps</span><button type="button" class="cpa-ed">Edit</button></div>
        <div class="cpa-pages"></div><div class="cpa-dots"></div><div class="cpa-hid"></div><div style="height:6px"></div></div>`;
      const sh = el.querySelector('.cpa-sh'), pagesEl = el.querySelector('.cpa-pages'), dotsEl = el.querySelector('.cpa-dots'), hidEl = el.querySelector('.cpa-hid'), edBtn = el.querySelector('.cpa-ed');
      const cell = p => `<div class="cpa-it" data-id="${escT(p.id)}" role="button" aria-label="${escT(p.name)}"><button type="button" class="cpa-minus" aria-label="Hide ${escT(p.name)}">−</button><span class="cpa-ic" style="--k:${p.colour}">${p.icon}</span><span class="cpa-l">${escT(p.name)}</span></div>`;
      const pageNo = () => Math.round(pagesEl.scrollLeft / Math.max(1, pagesEl.clientWidth));
      const dots = () => {
        const n = pagesEl.children.length, k = pageNo();
        dotsEl.innerHTML = n > 1 ? Array.from({ length: n }, (_, i) => `<i class="${i === k ? 'on' : ''}"></i>`).join('') : '';
      };
      const draw = (keepPage = true) => {
        const k = keepPage ? pageNo() : 0;
        // while editing, an empty page at the end to move an icon onto
        const pages = edit && V[V.length - 1].length ? [...V, []] : V;
        // as tall as the fullest page needs (with room for one more while editing)
        const most = Math.max(...pages.map(p => p.length)) + (edit ? 1 : 0);
        pagesEl.style.height = `${Math.max(2, Math.min(rows, Math.ceil(most / cols))) * ROW + 10}px`;
        pagesEl.innerHTML = pages.map((pg, i) => `<div class="cpa-pg" data-pg="${i}">${pg.map(id => cell(by[id])).join('')}${!pg.length && !edit && pages.length === 1 ? '<div class="cpa-empty">Everything is hidden. Tap Edit to bring something back.</div>' : ''}</div>`).join('');
        pagesEl.scrollLeft = Math.min(k, pages.length - 1) * pagesEl.clientWidth;
        const hid = L.hidden.filter(id => by[id]);
        hidEl.classList.toggle('some', hid.length > 0);
        hidEl.innerHTML = '<span>Hidden</span>' + hid.map(id => `<div class="cpa-hi" data-id="${escT(id)}" role="button" aria-label="Show ${escT(by[id].name)}"><span class="cpa-plus">+</span><span class="cpa-ic" style="--k:${by[id].colour}">${by[id].icon}</span>${escT(by[id].name)}</div>`).join('');
        dots();
      };
      // the arrangement saved: what this card shows, with the ids it doesn't (the project you're in, say) kept where they were
      const commit = () => {
        V = V.filter((pg, i) => pg.length || i === 0);
        const shown = new Set(V.flat());
        const pages = V.map((pg, i) => {
          const old = L.pages[i] || [];
          const out = [...pg];
          old.forEach((id, j) => { if (!by[id] && !L.hidden.includes(id)) out.splice(Math.min(j, out.length), 0, id); });
          return out;
        });
        // pages this card had no icons on (only other projects' ones)
        L.pages.slice(V.length).forEach(pg => { const rest = pg.filter(id => !by[id] && !shown.has(id)); if (rest.length) pages.push(rest); });
        L = { pages, hidden: L.hidden };
        saveL(L);
      };
      const setEdit = on => {
        edit = on;
        el.classList.toggle('edit', on);
        edBtn.textContent = on ? 'Done' : 'Edit';
        if (!on) { commit(); V = view(); }
        draw();
      };
      pagesEl.addEventListener('scroll', () => { cancelAnimationFrame(pagesEl._r); pagesEl._r = requestAnimationFrame(dots); }, { passive: true });
      el.querySelector('.cpa-x').addEventListener('click', e => { e.stopPropagation(); close(); });
      el.querySelector('.cpa-bg').addEventListener('click', e => { e.stopPropagation(); edit ? setEdit(false) : close(); });
      edBtn.addEventListener('click', e => { e.stopPropagation(); setEdit(!edit); });
      el.addEventListener('contextmenu', e => e.preventDefault());
      sh.addEventListener('click', e => {
        e.stopPropagation();
        if (el._eat) { el._eat = false; return; }   // (the lift after a hold that opened the menu)
        if (Date.now() - (el._dragEnd || 0) < 350) return;
        const mi = e.target.closest('.cpa-minus');
        if (mi) {
          const id = mi.closest('.cpa-it').dataset.id;
          V = V.map(pg => pg.filter(x => x !== id));
          L.hidden = [...L.hidden.filter(x => x !== id), id];
          commit(); V = view(); draw();
          return;
        }
        const hi = e.target.closest('.cpa-hi');
        if (hi) {
          const id = hi.dataset.id;
          L.hidden = L.hidden.filter(x => x !== id);
          let last = V[V.length - 1];
          if (last.length >= per) V.push(last = []);
          last.push(id);
          commit(); V = view(); draw();
          return;
        }
        if (e.target.closest('.cpa-mn')) return;
        const it = e.target.closest('.cpa-pg .cpa-it');
        if (it && !edit) go(by[it.dataset.id]);
        else if (it && edit) menu(it);
      });

      // ── an icon's menu: Move to Page (as for Crow Homescreen's widgets), Hide ──
      const shut = () => { const m = sh.querySelector('.cpa-mn'); if (m) { m.classList.remove('on'); setTimeout(() => m.remove(), 150); } };
      const moveToPage = (id, to) => {
        V = V.map(pg => pg.filter(x => x !== id));
        const k = to === 'new' ? V.length : +to;
        while (V.length <= k) V.push([]);
        V[k].push(id);
        for (let n = 0; n < V.length; n++) if (V[n].length > per) { (V[n + 1] = V[n + 1] || []).unshift(V[n].pop()); }
        V = V.filter(pg => pg.length);
        commit(); V = view(); draw();
        const pg = Math.max(0, V.findIndex(p => p.includes(id)));
        pagesEl.scrollTo({ left: pg * pagesEl.clientWidth, behavior: 'smooth' });
        o.notice?.(`Moved to Page ${pg + 1}`);
      };
      const menu = it => {
        shut();
        const id = it.dataset.id, p = by[id];
        const k = V.findIndex(pg => pg.includes(id));
        const alone = V[k]?.length === 1 && k === V.length - 1;
        const rows = [
          `<div class="cpa-mh">Move to Page</div>`,
          ...V.map((_, i) => `<button type="button" class="cpa-mi" data-v="page:${i}"${i === k ? ' disabled' : ''}>Page ${i + 1}${i === k ? S('<path d="m5 12 5 5 9-10"/>') : ''}</button>`),
          ...(alone ? [] : [`<button type="button" class="cpa-mi" data-v="page:new">New Page${S('<path d="M12 5v14M5 12h14"/>')}</button>`]),
          '<div class="cpa-ms"></div>',
          ...(edit ? [] : [`<button type="button" class="cpa-mi" data-v="edit">Edit Crow Apps${S('<rect x="4" y="4" width="6" height="6" rx="1.5"/><rect x="14" y="4" width="6" height="6" rx="1.5"/><rect x="4" y="14" width="6" height="6" rx="1.5"/><rect x="14" y="14" width="6" height="6" rx="1.5"/>')}</button>`]),
          `<button type="button" class="cpa-mi red" data-v="hide">Hide ${escT(p.name)}${S('<path d="M3 3l18 18M10.6 6.1A9.8 9.8 0 0 1 12 6c5 0 9 6 9 6a15 15 0 0 1-3.2 3.7M6.6 6.6C4.3 8.1 3 12 3 12s4 6 9 6a8.7 8.7 0 0 0 4-.9"/>')}</button>`,
        ];
        const m = document.createElement('div');
        m.className = 'cpa-mn';
        m.setAttribute('role', 'menu');
        m.innerHTML = rows.join('');
        sh.appendChild(m);
        const sr2 = sh.getBoundingClientRect(), ir = (it.querySelector('.cpa-ic') || it).getBoundingClientRect();
        const mw = m.offsetWidth, mh = m.offsetHeight;
        let left = ir.left - sr2.left + ir.width / 2 - mw / 2;
        left = Math.max(8, Math.min(sr2.width - mw - 8, left));
        let top = ir.bottom - sr2.top + 8;
        if (top + mh > sr2.height - 8) top = Math.max(8, ir.top - sr2.top - mh - 8);
        m.style.left = `${left}px`; m.style.top = `${top}px`;
        m.style.transformOrigin = `${ir.left - sr2.left + ir.width / 2 - left}px ${top > ir.top - sr2.top ? 0 : mh}px`;
        requestAnimationFrame(() => m.classList.add('on'));
        m.addEventListener('click', e => {
          e.stopPropagation();
          const b = e.target.closest('.cpa-mi');
          if (!b || b.disabled) return;
          shut();
          const v = b.dataset.v;
          if (v.startsWith('page:')) moveToPage(id, v.slice(5));
          else if (v === 'edit') setEdit(true);
          else if (v === 'hide') {
            V = V.map(pg => pg.filter(x => x !== id));
            L.hidden = [...L.hidden.filter(x => x !== id), id];
            commit(); V = view(); draw();
          }
        });
      };
      // a tap anywhere else in the sheet closes the menu first
      sh.addEventListener('pointerdown', e => { if (!e.target.closest('.cpa-mn')) shut(); }, true);

      // ── moving an icon: hold it (or in Edit, just drag it) ──
      let drag = null, holdT = 0, edgeT = 0;
      const where2 = (x, y) => {
        // the page showing, and the place on it under the finger
        const k = pageNo(), pg = pagesEl.children[k];
        if (!pg) return null;
        const r = pg.getBoundingClientRect();
        const cw = (r.width - 20) / cols;
        const c = Math.max(0, Math.min(cols - 1, Math.floor((x - r.left - 10) / cw)));
        const rw = Math.max(0, Math.min(rows - 1, Math.floor((y - r.top - 10) / ROW)));
        return { k, i: rw * cols + c };
      };
      const place = (id, k, i) => {
        // take it out, put it in at page k, place i; a page that's too full passes its last on
        let from = -1;
        V = V.map((pg, n) => { if (pg.includes(id)) from = n; return pg.filter(x => x !== id); });
        while (V.length <= k) V.push([]);
        V[k].splice(Math.min(i, V[k].length), 0, id);
        for (let n = 0; n < V.length; n++) if (V[n].length > per) { (V[n + 1] = V[n + 1] || []).unshift(V[n].pop()); }
        return from;
      };
      const startDrag = (it, x, y) => {
        const id = it.dataset.id;
        const shR = sh.getBoundingClientRect();
        const g = document.createElement('div');
        g.className = 'cpa-drag';
        g.innerHTML = `<span class="cpa-ic" style="--k:${by[id].colour}">${by[id].icon}</span><span class="cpa-l">${escT(by[id].name)}</span>`;
        sh.appendChild(g);
        drag = { id, g, shR, last: '' };
        moveDrag(x, y);
        const cur = pagesEl.querySelector(`.cpa-it[data-id="${window.CSS.escape(id)}"]`);
        cur?.classList.add('ghost');
        try { navigator.vibrate?.(8); } catch (_) { /* not on iPhone */ }
      };
      const moveDrag = (x, y) => {
        const { g, shR } = drag;
        g.style.left = `${x - shR.left - 40}px`;
        g.style.top = `${y - shR.top - 34}px`;
        // at the side: the next page along (or the one before) after a moment
        const edge = x < shR.left + 26 ? -1 : x > shR.right - 26 ? 1 : 0;
        if (edge && !edgeT) {
          edgeT = setTimeout(() => {
            edgeT = 0;
            if (!drag) return;
            const k = Math.max(0, Math.min(pagesEl.children.length - 1, pageNo() + edge));
            pagesEl.scrollTo({ left: k * pagesEl.clientWidth, behavior: 'smooth' });
            setTimeout(() => drag && moveDrag(drag.x, drag.y), 380);
          }, 550);
        } else if (!edge && edgeT) { clearTimeout(edgeT); edgeT = 0; }
        drag.x = x; drag.y = y;
        const w = where2(x, y);
        if (!w) return;
        const key = `${w.k}:${w.i}`;
        if (key === drag.last) return;
        const now = V.findIndex(pg => pg.includes(drag.id));
        if (now === w.k && V[now].indexOf(drag.id) === Math.min(w.i, V[now].length - 1)) { drag.last = key; return; }
        drag.last = key;
        place(drag.id, w.k, w.i);
        draw();
        pagesEl.querySelector(`.cpa-it[data-id="${window.CSS.escape(drag.id)}"]`)?.classList.add('ghost');
      };
      const endDrag = () => {
        clearTimeout(edgeT); edgeT = 0;
        if (!drag) return;
        drag.g.remove();
        drag = null;
        el._dragEnd = Date.now();
        V = V.filter((pg, i) => pg.length || i === 0);
        commit();
        draw();
      };
      let pid = null, px = 0, py = 0, pit = null;
      sh.addEventListener('pointerdown', e => {
        const it = e.target.closest('.cpa-pg .cpa-it');
        el._eat = false;
        if (!it || e.target.closest('.cpa-minus') || (e.button || 0) > 0) return;
        pid = e.pointerId; px = e.clientX; py = e.clientY; pit = it;
        clearTimeout(holdT);
        // in Edit an icon moves as soon as it's dragged; otherwise holding one opens its menu
        holdT = setTimeout(() => {
          holdT = 0;
          if (!pit) return;
          if (!edit) { el._eat = true; try { navigator.vibrate?.(8); } catch (_) {} menu(pit); pit = null; return; }
          try { sh.setPointerCapture(pid); } catch (_) {}
          startDrag(pit, px, py);
        }, edit ? 140 : 500);
      });
      sh.addEventListener('pointermove', e => {
        if (e.pointerId !== pid) return;
        if (drag) { e.preventDefault(); px = e.clientX; py = e.clientY; moveDrag(px, py); return; }
        // moved before the hold: a swipe, not a hold
        if (holdT && !edit && Math.hypot(e.clientX - px, e.clientY - py) > 8) { clearTimeout(holdT); holdT = 0; pit = null; }
      });
      const lift = e => {
        if (e.pointerId !== pid) return;
        clearTimeout(holdT); holdT = 0; pit = null; pid = null;
        try { sh.releasePointerCapture(e.pointerId); } catch (_) {}
        endDrag();
      };
      sh.addEventListener('pointerup', lift);
      sh.addEventListener('pointercancel', lift);
      // a swipe between pages isn't a hold
      pagesEl.addEventListener('scroll', () => { if (holdT && !edit) { clearTimeout(holdT); holdT = 0; pit = null; } }, { passive: true });
      el._end = () => { clearTimeout(holdT); clearTimeout(edgeT); if (edit) commit(); };

      root.appendChild(el);
      draw(false);
      // the bar stays above the shade, so Home can close it again
      if (bar) { el._bar = bar; el._barZ = bar.style.zIndex; bar.style.zIndex = '9991'; }
      ring.classList.add('cpa-held');
      el._ring = ring;
      requestAnimationFrame(() => requestAnimationFrame(() => el.classList.add('open')));
      return true;
    };

    // ── a hold on Home opens the sheet; a tap on Home with it open closes it ──
    const start = (b, x, y) => {
      x0 = x; y0 = y;
      o.pressing?.(true);
      clearTimeout(tm);
      tm = setTimeout(async () => {
        tm = 0;
        held = true;
        const cur = b.isConnected ? b : sr()?.querySelector(o.home) || b;
        try { navigator.vibrate?.(10); } catch (_) { /* not on iPhone */ }
        if (!(await open(cur))) o.pressing?.(false);
      }, 450);
    };
    const move = (x, y) => { if (tm && Math.hypot(x - x0, y - y0) > 10) { clearTimeout(tm); tm = 0; o.pressing?.(false); } };
    // (the click that follows letting go of a hold isn't a tap on Home)
    const end = () => { if (tm) { clearTimeout(tm); tm = 0; o.pressing?.(false); } if (held) { held = false; heldAt = Date.now(); } };
    host.addEventListener('keydown', e => { if (e.key === 'Escape' && sheet) close(); });
    host.addEventListener('contextmenu', e => { if (homeOf(e)) e.preventDefault(); });
    host.addEventListener('touchstart', e => {
      const b = homeOf(e);
      if (!b || e.touches.length !== 1) return;
      touching = true;
      start(b, e.touches[0].clientX, e.touches[0].clientY);
    }, { passive: true });
    host.addEventListener('touchmove', e => { if (touching && e.touches[0]) move(e.touches[0].clientX, e.touches[0].clientY); }, { passive: true });
    host.addEventListener('touchend', () => { if (touching) { touching = false; end(); } });
    host.addEventListener('touchcancel', () => { if (touching) { touching = false; end(); } });
    host.addEventListener('pointerdown', e => {
      if (e.pointerType === 'touch') return;
      const b = homeOf(e);
      if (!b || e.button > 0) return;
      start(b, e.clientX, e.clientY);
    });
    host.addEventListener('pointermove', e => { if (e.pointerType !== 'touch') move(e.clientX, e.clientY); });
    host.addEventListener('pointerup', e => { if (e.pointerType !== 'touch') end(); });
    host.addEventListener('pointercancel', e => { if (e.pointerType !== 'touch') end(); });
    // the click that ends a hold isn't a tap on Home; a tap on Home with the sheet open closes it
    host.addEventListener('click', e => {
      if (!homeOf(e)) return;
      if (Date.now() - heldAt < 700) { e.stopPropagation(); e.preventDefault(); return; }
      if (sheet) { e.stopPropagation(); e.preventDefault(); close(); }
    }, true);
    host.__cpfClose = close;
    // (a card can open the sheet with a tap too: Crow Food's Apps button, when Crow Homescreen isn't installed)
    host.__cpfOpen = b => open(b);
  }
  const api = { VERSION, LIST, ORDER, where, list, attach };
  window.__crowProjects = api;
  window.__crowProjects1 = api;
})();

// ── Crow look: messages and questions (the same file in every Crow project) ──
// The short message at the bottom of the card (a toast) and the question in the middle of it (Delete
// this? Cancel / Delete), drawn the same way in every Crow project, as in Crow Media Player: a dark
// rounded message, or a floating glass capsule when the card is Glass; an iPhone-style alert with two
// buttons side by side (Cancel on the left), or stacked when there are more. Light or dark follows the
// card. Every Crow card brings its own copy; the newest version loaded is used by all of them.
(() => {
  const VERSION = 1;
  if ((window.__crowLook?.VERSION || 0) >= VERSION) return;
  const esc = t => String(t ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const CSS = `
/* ── a toast: the short message at the bottom ── */
.crow-toast { position: absolute; left: 50%; bottom: var(--crow-toast-bottom, 20px); transform: translate(-50%, 8px); z-index: 10080; pointer-events: none;
  background: rgba(30,30,32,0.97); border: 1px solid rgba(255,255,255,0.14); border-radius: 14px; padding: 10px 16px;
  display: flex; align-items: center; gap: 10px; box-shadow: 0 4px 24px rgba(0,0,0,0.45);
  -webkit-backdrop-filter: blur(20px); backdrop-filter: blur(20px); min-width: 180px; max-width: 88%; box-sizing: border-box;
  opacity: 0; transition: opacity 0.22s ease, transform 0.26s cubic-bezier(.2,.9,.3,1.15);
  font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', sans-serif; }
.crow-toast.fixed { position: fixed; bottom: calc(var(--crow-toast-bottom, 28px) + env(safe-area-inset-bottom, 0px)); }
.crow-toast.visible { opacity: 1; transform: translate(-50%, 0); }
.crow-toast-icon { flex-shrink: 0; width: 18px; height: 18px; display: flex; align-items: center; justify-content: center; font-size: 15px; line-height: 1; }
.crow-toast-icon svg { width: 18px; height: 18px; fill: rgba(255,180,50,0.9); display: block; }
.crow-toast-text { font-size: 13px; font-weight: 500; color: rgba(255,255,255,0.9); line-height: 1.4; white-space: normal; text-align: left; }
.crow-toast-act { pointer-events: auto; margin-left: auto; flex-shrink: 0; border: 0; background: transparent; color: var(--crow-accent, #0A84FF); font: inherit; font-size: 13px; font-weight: 700; padding: 2px 0 2px 6px; cursor: pointer; -webkit-tap-highlight-color: transparent; }
.crow-toast.glass { background: linear-gradient(160deg, rgba(255,255,255,0.2), rgba(255,255,255,0.07)), rgba(28,28,30,0.35);
  border: 1px solid rgba(255,255,255,0.26); border-radius: 999px; padding: 10px 18px;
  -webkit-backdrop-filter: blur(24px) saturate(2) brightness(0.9); backdrop-filter: blur(24px) saturate(2) brightness(0.9);
  box-shadow: 0 12px 32px rgba(0,0,0,0.38), inset 0 1px 0 rgba(255,255,255,0.38), inset 0 -1px 0 rgba(255,255,255,0.08); }
.crow-toast.glass .crow-toast-text { color: #fff; text-shadow: 0 1px 2px rgba(0,0,0,0.3); }
.crow-toast.glass.light { background: linear-gradient(160deg, rgba(255,255,255,0.82), rgba(255,255,255,0.58)); border-color: rgba(255,255,255,0.95);
  -webkit-backdrop-filter: blur(24px) saturate(1.8) brightness(1.04); backdrop-filter: blur(24px) saturate(1.8) brightness(1.04);
  box-shadow: 0 8px 22px rgba(0,0,0,0.16), inset 0 1px 0 #ffffff, 0 0 0 0.5px rgba(0,0,0,0.06); }
.crow-toast.glass.light .crow-toast-text { color: #1c1c1e; text-shadow: none; }

/* ── an alert: a question in the middle of the card ── */
.crow-ios-backdrop { position: absolute; inset: 0; z-index: 10070; background: rgba(0,0,0,0); transition: background 0.22s ease;
  display: flex; align-items: center; justify-content: center; padding: 20px; border-radius: inherit; box-sizing: border-box;
  font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', sans-serif; }
.crow-ios-backdrop.fixed { position: fixed; border-radius: 0; }
.crow-ios-backdrop.visible { background: rgba(0,0,0,0.42); }
.crow-ios-alert { position: relative; overflow: hidden; width: min(320px, 100%); box-sizing: border-box;
  background: var(--crow-ios-bg, rgba(48,48,52,0.78)); -webkit-backdrop-filter: blur(34px) saturate(1.8); backdrop-filter: blur(34px) saturate(1.8);
  border: 0.5px solid var(--crow-ios-edge, rgba(255,255,255,0.12)); border-radius: 34px;
  box-shadow: 0 24px 60px rgba(0,0,0,0.45), inset 0 1px 0 var(--crow-ios-shine, rgba(255,255,255,0.08));
  padding: 24px 16px 16px; opacity: 0; transform: scale(1.08); transition: opacity 0.2s ease, transform 0.28s cubic-bezier(.2,.9,.3,1.15);
  text-align: center; color: var(--crow-ios-text, #fff); }
.crow-ios-backdrop.visible .crow-ios-alert { opacity: 1; transform: scale(1); }
.crow-ios-alert > * { position: relative; }
.crow-ios-icon { font-size: 30px; line-height: 1; margin-bottom: 12px; }
.crow-ios-title { font-size: 17px; font-weight: 700; line-height: 1.3; padding: 0 8px; color: var(--crow-ios-text, #fff); }
.crow-ios-msg { font-size: 15px; line-height: 1.42; margin-top: 6px; padding: 0 8px; color: var(--crow-ios-dim, rgba(235,235,245,0.62)); }
.crow-ios-alert.big { width: min(340px, 100%); } .crow-ios-alert.big .crow-ios-title { font-size: 19px; } .crow-ios-alert.big .crow-ios-msg { font-size: 16px; font-weight: 600; color: var(--crow-ios-text, #fff); opacity: .8; }
.crow-ios-input { display: block; width: 100%; box-sizing: border-box; margin-top: 16px; padding: 12px 14px; border-radius: 14px; border: 0.5px solid var(--crow-ios-edge, rgba(255,255,255,0.12));
  background: var(--crow-ios-pill, rgba(255,255,255,0.12)); color: var(--crow-ios-text, #fff); font: inherit; font-size: 16px; outline: none; }
.crow-ios-btns { display: flex; flex-direction: column; gap: 9px; margin-top: 20px; }
/* two buttons side by side, as in iOS 26: Cancel on the left, the action on the right; more than two, or a label too long to fit, stacked */
.crow-ios-btns.two { flex-direction: row; gap: 10px; }
.crow-ios-btns.two > button { flex: 1 1 0; min-width: 0; padding: 13px 10px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.crow-ios-btns.two > .crow-ios-cancel { order: -1; }
.crow-ios-btns button { width: 100%; padding: 14px 16px; margin: 0; border: none; border-radius: 999px !important; font-size: 17px; font-weight: 600; font-family: inherit;
  cursor: pointer; -webkit-tap-highlight-color: transparent; transition: transform 0.12s ease, filter 0.12s ease; }
.crow-ios-btns button:active { transform: scale(0.97); filter: brightness(1.15); }
.crow-ios-btns .crow-ios-cancel { background: var(--crow-ios-pill, rgba(255,255,255,0.12)); color: var(--crow-ios-text, #fff); }
.crow-ios-btns .crow-ios-ok { background: var(--crow-accent, #4AA8F5); color: #fff; }
.crow-ios-btns .crow-ios-ok.destructive { background: #FF3B30; color: #fff; }
.crow-ios-backdrop.light { --crow-ios-bg: rgba(250,250,252,0.86); --crow-ios-edge: rgba(0,0,0,0.08); --crow-ios-shine: rgba(255,255,255,0.7);
  --crow-ios-pill: rgba(120,120,128,0.16); --crow-ios-text: #000000; --crow-ios-dim: rgba(60,60,67,0.62); }
/* Glass: iOS 27 Liquid Glass */
.crow-ios-backdrop.glass.visible { background: rgba(0,0,0,0.24); -webkit-backdrop-filter: blur(4px); backdrop-filter: blur(4px); }
.crow-ios-backdrop.glass .crow-ios-alert { background: linear-gradient(160deg, rgba(255,255,255,0.16), rgba(255,255,255,0.05));
  -webkit-backdrop-filter: blur(26px) saturate(2.1) brightness(0.92); backdrop-filter: blur(26px) saturate(2.1) brightness(0.92); border: 1px solid rgba(255,255,255,0.22);
  box-shadow: 0 30px 70px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.38), inset 0 -1px 0 rgba(255,255,255,0.08), inset 0 0 24px rgba(255,255,255,0.05); }
.crow-ios-backdrop.glass .crow-ios-alert::before { content: ''; position: absolute; inset: 0 0 auto 0; height: 55%; pointer-events: none; border-radius: 34px 34px 0 0;
  background: linear-gradient(180deg, rgba(255,255,255,0.12), rgba(255,255,255,0)); }
.crow-ios-backdrop.glass .crow-ios-msg { color: rgba(235,235,245,0.72); }
.crow-ios-backdrop.glass .crow-ios-btns .crow-ios-cancel { background: rgba(255,255,255,0.12); border: 0.5px solid rgba(255,255,255,0.2); box-shadow: inset 0 1px 0 rgba(255,255,255,0.25);
  -webkit-backdrop-filter: blur(12px) saturate(1.6); backdrop-filter: blur(12px) saturate(1.6); }
.crow-ios-backdrop.glass .crow-ios-btns .crow-ios-ok { background: linear-gradient(180deg, color-mix(in srgb, var(--crow-accent, #007AFF) 95%, transparent), color-mix(in srgb, var(--crow-accent, #007AFF) 78%, transparent));
  box-shadow: 0 8px 22px color-mix(in srgb, var(--crow-accent, #007AFF) 35%, transparent), inset 0 1px 0 rgba(255,255,255,0.45), inset 0 -1px 0 rgba(0,0,0,0.12); }
.crow-ios-backdrop.glass .crow-ios-btns .crow-ios-ok.destructive { background: linear-gradient(180deg, rgba(255,69,58,0.92), rgba(220,40,30,0.85));
  box-shadow: 0 8px 22px rgba(255,59,48,0.35), inset 0 1px 0 rgba(255,255,255,0.45), inset 0 -1px 0 rgba(0,0,0,0.12); }
.crow-ios-backdrop.glass.light.visible { background: rgba(255,255,255,0.14); }
.crow-ios-backdrop.glass.light .crow-ios-alert { background: linear-gradient(160deg, rgba(255,255,255,0.62), rgba(255,255,255,0.38));
  -webkit-backdrop-filter: blur(26px) saturate(2.1) brightness(1.05); backdrop-filter: blur(26px) saturate(2.1) brightness(1.05); border-color: rgba(255,255,255,0.75);
  box-shadow: 0 30px 70px rgba(0,0,0,0.22), inset 0 1px 0 rgba(255,255,255,0.95), inset 0 -1px 0 rgba(255,255,255,0.35), inset 0 0 24px rgba(255,255,255,0.25); }
.crow-ios-backdrop.glass.light .crow-ios-alert::before { background: linear-gradient(180deg, rgba(255,255,255,0.45), rgba(255,255,255,0)); }
.crow-ios-backdrop.glass.light .crow-ios-msg { color: rgba(60,60,67,0.7); }
.crow-ios-backdrop.glass.light .crow-ios-btns .crow-ios-cancel { background: rgba(255,255,255,0.62); border-color: rgba(0,0,0,0.07); box-shadow: inset 0 1px 0 #ffffff, 0 1px 3px rgba(0,0,0,0.08); }
@media (prefers-reduced-motion: reduce) { .crow-toast, .crow-ios-alert, .crow-ios-backdrop { transition: none; } }
`;
  // the styles, once, where the message goes (a card's shadow root, or the page)
  const ensure = parent => {
    const root = parent?.getRootNode?.() || document;
    const where = root === document ? document.head : root;
    if (where && !where.querySelector?.(':scope > style[data-crow-look]')) {
      const st = document.createElement('style');
      st.dataset.crowLook = String(VERSION);
      st.textContent = CSS;
      where.appendChild(st);
    }
  };
  const WARN = /\b(couldn[’']?t|can[’']?t|cannot|failed|error|not (?:allowed|found|working)|went wrong|isn[’']?t (?:set up|available))\b/i;

  // o: { ms, glass, light, icon (text or svg), action (label), onAction(), fixed (on the page, not the card), accent }
  let last = new WeakMap();
  function toast(parent, text, o = {}) {
    if (!parent) return null;
    ensure(parent);
    const prev = last.get(parent);
    if (prev) { clearTimeout(prev._t); prev.remove(); }
    const t = document.createElement('div');
    t.className = 'crow-toast' + (o.glass ? ' glass' : '') + (o.light ? ' light' : '') + (o.fixed ? ' fixed' : '');
    t.setAttribute('role', 'status');
    if (o.accent) t.style.setProperty('--crow-accent', o.accent);
    const warn = o.icon === undefined && WARN.test(String(text));
    const icon = o.icon != null ? o.icon : warn ? '<svg viewBox="0 0 24 24"><path d="M12 2 1 21h22L12 2zm1 15h-2v-2h2v2zm0-4h-2V9h2v4z"/></svg>' : '';
    t.innerHTML = (icon ? `<span class="crow-toast-icon">${/^\s*</.test(icon) ? icon : esc(icon)}</span>` : '') + `<span class="crow-toast-text">${esc(text)}</span>`
      + (o.action ? `<button type="button" class="crow-toast-act">${esc(o.action)}</button>` : '');
    if (o.action) t.querySelector('.crow-toast-act').addEventListener('click', e => { e.stopPropagation(); t.remove(); o.onAction?.(); });
    parent.appendChild(t);
    last.set(parent, t);
    requestAnimationFrame(() => requestAnimationFrame(() => t.classList.add('visible')));
    const ms = Math.max(o.ms || 3500, warn ? 6000 : 0);
    t._t = setTimeout(() => { t.classList.remove('visible'); setTimeout(() => t.remove(), 260); }, ms);
    t.dismiss = () => { clearTimeout(t._t); t.classList.remove('visible'); setTimeout(() => t.remove(), 260); };
    return t;
  }

  // o: { title, message (text) or html, icon, ok, cancel ('' for none), destructive, input {type, placeholder, value},
  //   buttons [{text, value, cancel, red}], glass, light, fixed, accent } → Promise (true/false, the input's text, or the button's value)
  function alert(parent, o = {}) {
    return new Promise(resolve => {
      if (!parent) { resolve(false); return; }
      ensure(parent);
      parent.querySelector?.(':scope > .crow-ios-backdrop')?.remove();
      const back = document.createElement('div');
      back.className = 'crow-ios-backdrop' + (o.glass ? ' glass' : '') + (o.light ? ' light' : '') + (o.fixed ? ' fixed' : '');
      if (o.accent) back.style.setProperty('--crow-accent', o.accent);
      const btns = o.buttons || [
        ...(o.cancel === '' || o.cancel === null ? [] : [{ text: o.cancel || 'Cancel', value: o.input ? null : false, cancel: true }]),
        { text: o.ok || 'OK', value: true, red: !!o.destructive },
      ];
      const two = btns.length === 2 && btns.every(b => String(b.text).length <= 14);
      back.innerHTML = `<div class="crow-ios-alert${o.big ? ' big' : ''}" role="alertdialog" aria-modal="true">`
        + (o.icon ? `<div class="crow-ios-icon">${o.icon}</div>` : '')
        + (o.titleHtml ? `<div class="crow-ios-title">${o.titleHtml}</div>` : o.title ? `<div class="crow-ios-title">${esc(o.title)}</div>` : '')
        + (o.html ? `<div class="crow-ios-msg">${o.html}</div>` : o.message ? `<div class="crow-ios-msg">${esc(o.message)}</div>` : '')
        + (o.input ? `<input class="crow-ios-input" type="${esc(o.input.type || 'text')}" ${o.input.type === 'number' ? 'inputmode="decimal" step="any"' : ''} placeholder="${esc(o.input.placeholder || '')}" value="${esc(o.input.value ?? '')}">` : '')
        + `<div class="crow-ios-btns${two ? ' two' : ''}">${btns.map((b, i) => `<button type="button" data-b="${i}" class="${b.cancel ? 'crow-ios-cancel' : 'crow-ios-ok'}${b.red ? ' destructive' : ''}">${esc(b.text)}</button>`).join('')}</div></div>`;
      parent.appendChild(back);
      const inp = back.querySelector('input');
      requestAnimationFrame(() => requestAnimationFrame(() => back.classList.add('visible')));
      if (inp) setTimeout(() => { inp.focus(); inp.select?.(); }, 60);
      let done = false;
      const finish = v => {
        if (done) return;
        done = true;
        document.removeEventListener('keydown', onKey, true);
        back.classList.remove('visible');
        setTimeout(() => back.remove(), 240);
        resolve(v);
      };
      const val = b => (b.value === true && inp ? inp.value : b.value);
      const cancelV = () => { const c = btns.find(b => b.cancel); return c ? val(c) : (inp ? null : false); };
      const onKey = e => {
        if (!back.isConnected) return;
        if (e.key === 'Escape') { e.stopPropagation(); finish(cancelV()); }
        else if (e.key === 'Enter' && (!inp || e.composedPath().includes(inp))) { e.stopPropagation(); e.preventDefault(); const ok = btns.find(b => !b.cancel); finish(ok ? val(ok) : true); }
      };
      document.addEventListener('keydown', onKey, true);
      // the tap that opened it can arrive as a click a moment later: that mustn't close it
      const t0 = Date.now();
      back.addEventListener('click', e => {
        e.stopPropagation();
        if (Date.now() - t0 < 500) return;
        const b = e.target.closest('button[data-b]');
        if (b) return finish(val(btns[+b.dataset.b]));
        if (e.target === back) finish(cancelV());
      });
    });
  }
  window.__crowLook = { VERSION, CSS, toast, alert };
})();
