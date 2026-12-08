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
(function () {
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
      const hit = L.polyline(piece, { pane: style.pane, weight: 18, opacity: 0, color: '#000' }).addTo(g);
      hit.bindTooltip(`${esc(info.title)}: ${esc(figures(info))}`, { sticky: true });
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
})();
