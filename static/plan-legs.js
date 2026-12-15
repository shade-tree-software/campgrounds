// A trip plan's road line, one piece per driving day (AWH 2026-12-08).
//
// Both maps that draw a plan (the plan page and the plan overlay on the
// campground map) ask the router for ONE line through every point of the plan,
// so the browser makes one request however long the trip. This cuts that line
// at the plan's nights and gives each day's piece its own hover tooltip
// ("Day 3: 393 mi · ~6.8 h driving") and click popup (the day's from/to,
// miles, driving, door to door, time at planned stops and roads).
//
//   planLegLayers(map, line, majors, legs, style, opts) -> L.layerGroup
//
// `line`: [[lat, lng], ...] the whole plan, in order. `majors`: the points the
// days run between, in order (home's public anchor when the plan has one, each
// night's campground, the anchor again); the line passes through each of them.
// `legs[k]`: the figures for the piece between majors[k] and majors[k+1], or
// null to draw it without a tooltip. `opts.passClick()`: true while a click
// belongs to something else (the campground map's route tool, the plan page's
// "Pick on map"): the click then bubbles on to the map as Leaflet's do anyway,
// and only otherwise is it stopped here and turned into the day's popup.
//
// Where the hover band lives matters, because the line's own pane sits under
// the map's overlay pane and anything there (the campground map's dots canvas
// covers the whole map) swallows the mouse before it reaches the line:
//   opts.hitPane: 'name'  a pane of its own above the overlay pane, which lets
//                         the mouse through except on the band itself (SVG maps);
//   opts.hitBehind: true  the map's own canvas, sent to the back of it, so a
//                         dot on the line still takes its own click (canvas maps).
(function () {
  // A device that can hover (a mouse or trackpad); a phone can't.
  const CAN_HOVER = window.matchMedia ? window.matchMedia('(hover: hover)').matches : true;
  const esc = t => String(t == null ? '' : t)
    .replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const num = v => typeof v === 'number' && isFinite(v);
  function hm(m) {
    const h = Math.floor(m / 60), mm = Math.round(m % 60);
    return [h ? h + ' h' : '', mm ? mm + ' min' : ''].filter(Boolean).join(' ');
  }

  // Index of the line vertex at each major point, searching forward from the
  // last one so a route that passes a later night early (an out-and-back road)
  // still cuts in order. A vertex within ~50 m ends the search: the router
  // snaps each point onto the line, so the true one is that close.
  function cuts(line, majors) {
    const out = [];
    let from = 0;
    majors.forEach(([lat, lng], k) => {
      if (k === 0) { out.push(0); return; }
      if (k === majors.length - 1) { out.push(line.length - 1); return; }
      const kx = Math.cos(lat * Math.PI / 180);
      let best = from, bd = Infinity;
      for (let i = from; i < line.length; i++) {
        const d = (line[i][0] - lat) ** 2 + ((line[i][1] - lng) * kx) ** 2;
        if (d < bd) { bd = d; best = i; }
        if (d < 2.5e-7) break;
      }
      out.push(best);
      from = best;
    });
    return out;
  }

  function figures(x) {
    if (!num(x.miles)) return 'Not routed yet';
    const bits = [`${x.miles} mi${x.outing ? ' round trip' : ''}`];
    if (num(x.wheel)) bits.push(`~${x.wheel} h driving`);
    if (num(x.door)) bits.push(`~${x.door} h ${x.outing ? 'out' : 'door to door'}`);
    return bits.join(' · ');
  }

  function hitPaneOf(map, name) {
    if (!map.getPane(name)) {
      const p = map.createPane(name);
      p.style.zIndex = 450;               // over the overlay pane (400), under markers (600)
      p.style.pointerEvents = 'none';     // only the band itself takes the mouse
    }
    return name;
  }

  window.planLegLayers = function (map, line, majors, legs, style, opts) {
    opts = opts || {};
    const g = L.layerGroup();
    if (!line || line.length < 2 || majors.length < 2) return g;
    const at = cuts(line, majors);
    for (let k = 0; k + 1 < at.length; k++) {
      const piece = line.slice(at[k], at[k + 1] + 1);
      if (piece.length < 2) continue;
      const vis = L.polyline(piece, Object.assign({ interactive: false }, style)).addTo(g);
      const info = legs[k];
      if (!info) continue;
      // A wide invisible twin takes the hover and the click: a 3-4 px line is
      // hard to hit with a mouse and nearly impossible with a finger.
      const hitStyle = { weight: 18, opacity: 0, color: '#000' };
      if (opts.hitPane) hitStyle.pane = hitPaneOf(map, opts.hitPane);
      else if (!opts.hitBehind) hitStyle.pane = style.pane;
      const hit = L.polyline(piece, hitStyle).addTo(g);
      if (opts.hitBehind) hit.on('add', () => hit.bringToBack());
      // Hover devices only (AWH 2026-12-13): on a phone a tap opened the tooltip
      // AND the click popup below, which says the same and more.
      if (CAN_HOVER) hit.bindTooltip(`${esc(info.title)}: ${esc(figures(info))}`, { sticky: true });
      hit.on('mouseover', () => vis.setStyle({ weight: (style.weight || 3.5) + 2.5, opacity: 1 }));
      hit.on('mouseout', () => vis.setStyle({ weight: style.weight || 3.5, opacity: style.opacity == null ? 1 : style.opacity }));
      hit.on('click', (e) => {
        if (opts.passClick && opts.passClick()) return;      // bubbles to the map's own handler
        L.DomEvent.stopPropagation(e);
        const stopLine = info.stopMin ? `<div>With ${esc(hm(info.stopMin))} at planned stops</div>` : '';
        const html = `<div style="min-width:180px;max-width:280px;">`
          + `<strong>${esc(info.title)}</strong>`
          + (info.from || info.to ? `<div>${esc(info.from || '')} → ${esc(info.to || '')}</div>` : '')
          + `<div>${esc(figures(info))}</div>${stopLine}`
          + (info.route ? `<div style="color:#666;font-size:.9em;margin-top:2px;">${esc(info.route)}</div>` : '')
          + `</div>`;
        L.popup({ maxWidth: 300 }).setLatLng(e.latlng).setContent(html).openOn(map);
      });
    }
    return g;
  };

  // One leg or loop asked of the router with the figures a plan stores
  // (shared by the plan page and the campground map's "Put in plan", AWH
  // 2026-12-13, so both compute them the same way): the line, whole miles,
  // OSRM hours to 0.01 h and the main roads. Cached per tab under 'planLeg:'.
  //   planOsrmRoute([[lat, lng], ...]) -> Promise<{line, miles, hours, route}>
  // "I 95;US 301" -> "I-95"; short connector steps are left out.
  function roadSummary(route) {
    const out = [];
    (route.legs || []).forEach(l => (l.steps || []).forEach(st => {
      const ref = String(st.ref || '').split(';')[0].trim();
      // A numbered road counts from 3 km; a named local road only from 15 km.
      if (st.distance < (ref ? 3000 : 15000)) return;
      let r = ref || st.name || '';
      r = r.replace(/^([A-Z]+) (\d+[A-Z]?)\b/, '$1-$2');
      if (r && out[out.length - 1] !== r) out.push(r);
    }));
    return out.slice(0, 14).join(' → ');
  }
  window.planOsrmRoute = async function (p) {
    const coords = p.map(([lat, lng]) => `${lng.toFixed(5)},${lat.toFixed(5)}`).join(';');
    const key = 'planLeg:' + coords;
    try { const hit = sessionStorage.getItem(key); if (hit) return JSON.parse(hit); } catch (e) { /* off */ }
    const r = await fetch(`https://router.project-osrm.org/route/v1/driving/${coords}?overview=full&geometries=geojson&steps=true`);
    if (!r.ok) throw new Error('router HTTP ' + r.status);
    const j = await r.json();
    const rt = j.routes && j.routes[0];
    if (!rt) throw new Error(j.code || 'no route');
    const out = {
      line: rt.geometry.coordinates.map(([lng, lat]) => [+lat.toFixed(5), +lng.toFixed(5)]),
      miles: Math.round(rt.distance / 1609.344),
      hours: Math.round(rt.duration / 36) / 100,
      route: roadSummary(rt),
    };
    try { sessionStorage.setItem(key, JSON.stringify(out)); } catch (e) { /* full */ }
    return out;
  };

  // The permanent date labels beside a plan's nights, kept from piling up
  // (AWH 2026-12-15: on a phone a whole trip's labels jumbled into one heap).
  // After every zoom/pan each label is measured where it would be drawn, right
  // of its marker and failing that left of it, and shown only if it clears the
  // labels already shown and every other night's marker; the earlier night
  // wins. Zooming in pulls the stops apart, so the hidden ones come back; a big
  // screen with room for all of them hides none.
  //
  //   planDeclutterLabels(map, items) -> undo()
  //
  // items[k] = {label: L.marker with a permanent tooltip, stop: the night's
  // L.marker}, in day order. undo() drops the listeners (the map's Close plan).
  window.planDeclutterLabels = function (map, items) {
    const PAD = 2;
    const hits = (a, b) => a.left < b.right + PAD && b.left < a.right + PAD
      && a.top < b.bottom + PAD && b.top < a.bottom + PAD;
    // Leaflet 1.9 re-reads direction and offset when it places the tooltip.
    function side(tip, dir) {
      if (tip.options.direction === dir) return;
      tip.options.direction = dir;
      tip.options.offset = [dir === 'left' ? -12 : 12, 0];
      if (tip._map) tip._updatePosition();
    }
    function run() {
      const stops = items.map(it => {
        const el = it.stop && it.stop.getElement && it.stop.getElement();
        return el ? el.getBoundingClientRect() : null;
      });
      const shown = [];
      const clear = (r, k) => !shown.some(o => hits(r, o)) && !stops.some((o, j) => j !== k && o && hits(r, o));
      items.forEach((it, k) => {
        const tip = it.label && it.label.getTooltip && it.label.getTooltip();
        const el = tip && tip.getElement && tip.getElement();
        if (!el) return;
        for (const dir of ['right', 'left']) {
          side(tip, dir);
          const r = el.getBoundingClientRect();
          if (clear(r, k)) { el.style.visibility = ''; shown.push(r); return; }
        }
        side(tip, 'right');
        el.style.visibility = 'hidden';
      });
    }
    map.on('zoomend moveend resize', run);
    // Tooltips open once their marker is on the map; measure after that.
    setTimeout(run, 0);
    return () => map.off('zoomend moveend resize', run);
  };
})();
