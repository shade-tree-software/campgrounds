// Editing a trip plan's route by its waypoints (AWH 2026-12-07; shared with the
// campground map's plan overlay 2026-12-18).
//
//   planRouteEditor(map, o) -> { start(), stop(), active() }
//
// Each driving day ("leg") is drawn as its own line while editing: click the
// line to add a waypoint there, drag a waypoint to move it, click one and
// choose Remove. Every change is routed and handed to `o.save`, which stores it.
// Planned stops (`stop: true`) ride along untouched; they are edited elsewhere.
//
// o.count        number of legs (leg i = the drive INTO night i; the last, home)
// o.ends(leg)    [[lat, lng], [lat, lng]] the leg runs between, or null to skip
// o.vias         per leg, [{name, pt: [lat, lng], stop?, ...}]; replaced in place on save
// o.label(leg)   "Day 3" / "Drive home", for the line's tooltip
// o.save(leg, vias, r) -> Promise; r is {miles, hours, route, line} or null
// o.status(text) a one-line hint
// o.busy()       true while a map click belongs to something else
// o.parent       the layer group to draw into (default: the map)
// o.pane / o.renderer  where the edit lines go (a map whose dots are on a
//                canvas needs them in an SVG pane above it, or the canvas eats the click)
(function () {
  if (!document.getElementById('plan-route-edit-css')) {
    const st = document.createElement('style');
    st.id = 'plan-route-edit-css';
    st.textContent = '.via-icon { width: 12px; height: 12px; border-radius: 50%; background: #fff; border: 3px solid #002868;'
      + ' box-shadow: 0 1px 3px rgba(0,0,0,.4); box-sizing: border-box; cursor: grab; }'
      + ' .leaflet-interactive.plan-leg-edit { cursor: copy; }';
    document.head.appendChild(st);
  }
  const HINT = 'Click a line to add a waypoint; drag a waypoint to move it, or click it and choose Remove.';

  // Index of the line vertex nearest a point.
  function nearestIdx(line, [lat, lng]) {
    let best = Infinity, bi = 0;
    line.forEach(([a, b], i) => { const d = (a - lat) ** 2 + ((b - lng) * Math.cos(lat * Math.PI / 180)) ** 2; if (d < best) { best = d; bi = i; } });
    return bi;
  }
  // `quick`: one geocoder call, not the POI fallbacks (which pause a second
  // each and can take 10 s or more on a highway). A waypoint's label is the
  // road and town anyway.
  async function placeName([lat, lng], quick) {
    try {
      const j = await (await fetch(`/api/reverse-geocode?lat=${lat}&lng=${lng}${quick ? '&quick=1' : ''}`)).json();
      const bits = [j.name, j.locale].filter(Boolean);
      return [...new Set(bits)].join(', ') || 'Waypoint';
    } catch (e) { return 'Waypoint'; }
  }

  function planRouteEditor(map, o) {
    const viaIcon = L.divIcon({ className: '', html: '<div class="via-icon"></div>', iconSize: [12, 12], iconAnchor: [6, 6] });
    const parent = o.parent || map;
    const layers = [];
    let on = false;
    const route = (leg, vias) => {
      const ends = o.ends(leg);
      if (!ends) return Promise.reject(new Error('no route anchor'));
      return window.planOsrmRoute([ends[0], ...vias.map(v => v.pt), ends[1]]);
    };

    // `naming`: a waypoint's name still on its way; the route doesn't need it,
    // so the two run side by side and only the save waits for both.
    async function change(leg, vias, naming) {
      o.status('Rerouting…');
      let r = null;
      const routing = route(leg, vias).then(x => { r = x; },
        () => { o.status('Router unavailable; waypoint saved, distance will update later.'); });
      await Promise.all([routing, naming]);
      try { await o.save(leg, vias, r); } catch (e) { window.toast(e.message, 'error'); o.status(''); draw(leg, null); return; }
      o.vias[leg] = vias;
      draw(leg, r);
      if (r) o.status(HINT);
    }

    function draw(leg, r) {
      if (layers[leg]) layers[leg].remove();
      if (!on) return;
      const g = L.layerGroup().addTo(parent);
      layers[leg] = g;
      const ends = o.ends(leg);
      const line = r ? r.line : [ends[0], ...o.vias[leg].map(v => v.pt), ends[1]];
      const style = { color: '#002868', weight: 5, opacity: .75, className: 'plan-leg-edit', dashArray: r ? null : '6 6' };
      if (o.pane) style.pane = o.pane;
      if (o.renderer) style.renderer = o.renderer;
      const pl = L.polyline(line, style).addTo(g);
      pl.bindTooltip(o.label(leg), { sticky: true });
      pl.on('click', (e) => {
        if (o.busy && o.busy()) return;
        L.DomEvent.stop(e);                 // the click is the waypoint's, not the map's
        const pt = [+e.latlng.lat.toFixed(5), +e.latlng.lng.toFixed(5)];
        const at = nearestIdx(line, pt);
        const vias = o.vias[leg].slice();
        let k = vias.findIndex(v => nearestIdx(line, v.pt) > at);
        if (k < 0) k = vias.length;
        // Show it at once; the name and the route follow.
        const via = { name: 'Waypoint', pt };
        vias.splice(k, 0, via);
        L.marker(pt, { icon: viaIcon, interactive: false }).addTo(g);
        o.status('Adding a waypoint…');
        change(leg, vias, placeName(pt, true).then(nm => { via.name = nm; }));
      });
      o.vias[leg].forEach((v, k) => {
        if (v.stop) return;                 // a planned stop is a star, edited from its day card
        const m = L.marker(v.pt, { icon: viaIcon, draggable: true, zIndexOffset: 900 }).addTo(g);
        m.bindTooltip(v.name);
        m.on('dragend', () => {
          const ll = m.getLatLng(), pt = [+ll.lat.toFixed(5), +ll.lng.toFixed(5)];
          const vias = o.vias[leg].slice();
          const via = { name: 'Waypoint', pt };
          vias[k] = via;
          o.status('Moving the waypoint…');
          change(leg, vias, placeName(pt, true).then(nm => { via.name = nm; }));
        });
        m.on('click', (e) => {
          L.DomEvent.stop(e);
          const box = document.createElement('div');
          box.innerHTML = '<strong></strong><br><button type="button">Remove waypoint</button>';
          box.querySelector('strong').textContent = v.name;
          box.querySelector('button').addEventListener('click', () => {
            map.closePopup();
            change(leg, o.vias[leg].filter((_, x) => x !== k));
          });
          L.popup().setLatLng(v.pt).setContent(box).openOn(map);
        });
      });
    }

    return {
      active: () => on,
      async start() {
        if (on) return;
        on = true;
        o.status('Loading each day’s route…');
        for (let leg = 0; leg < o.count; leg++) {
          if (!o.ends(leg)) continue;
          let r = null;
          try { r = await route(leg, o.vias[leg]); } catch (e) { /* dashed */ }
          if (!on) return;
          draw(leg, r);
        }
        o.status(HINT);
      },
      stop() {
        on = false;
        layers.forEach(g => g && g.remove());
        layers.length = 0;
        o.status('');
      },
    };
  }

  planRouteEditor.nearestIdx = nearestIdx;
  planRouteEditor.placeName = placeName;
  window.planRouteEditor = planRouteEditor;
})();
