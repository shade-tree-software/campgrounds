# QC notes p3-1020 (Quebec, 11 entries, 2026-12-17)

## Methods that worked
- reservationpleinair.ca: headless `netcap.py` on `https://www.reservationpleinair.ca/<slug>/fr/choix-unite/CP/liste` captures `api/<slug>/unite/unites?...typeHebergement=CP` (code_unite, description_type_unite, dimension_equipment, description_web 'Site en bordure du lac'). The plain `/fr/reservation` URL does NOT load the unit list.
- reservationcamping.ca (Wigwam): plain POST to secure.reservationcamping.ca/cgi-bin/reservation.cgi with action=10, camping_id, date_arrivee, nuitees, type_equip=7, longueur=23 -> 'N sites disponibles trouvés' + per-site price.
- RéservPro / reservationquebec.net (Camping au Soleil chain): headless `rpro2.py` sets #dt-arrivee + clicks button.btn-sejour and captures `?action=check-disponibilites` JSON. In Dec 2026 the 2027 campsite nights are NOT on sale (St-Côme returns only chalets, St-Paulin 'Aucune disponibilité'), so nightly share can't be measured there until spring.
- Camping Union parks: the plan image link lives in the Divi click JSON (`{"class":"et_pb_text_15","url":".../Plan-Demi-lieue-2024.jpg"}`) on the park's /meilleur-camping/ page; legend orange = seasonal, white = traveller.
- Squarespace operator (aux Bouleaux): map PDF at /s/<NAME>.pdf, render with pdftoppm -r 250 for legend colours.
- Bonjour Québec listing (plain curl) gives 'Site à camper : N unités', 2027 dates, max nightly price, amperage.
- Parks Canada (La Mauricie): camping page lists electricity per campground (none at Wapizagonke); hours page has 2027 dates; fees page dated.

## Calls
- 15017 Val-des-Bois: DROP candidate, 23/265 traveller (8.7%) on operator legend; lakeview -> not waterfront.
- 15139 Vallée Bleue: lakefront kept on nightly 510-514; 58/226 nightly.
- 15016 Vauvert: not waterfront kept (~185 m via forest/creek/beach); ownership lead (town).
- 12476 Wapizagonke: unserviced (electric 0); fees 33.75-36; Jun 18-Sep 5 2027; pin move 46.7349,-73.0405 (242 m); phone 819-538-3232.
- 15354 Wigwam: 25% voyageurs; C$60-62; 2-night min always.
- 15159 St-Côme: ATV caveat; nightly share unmeasurable (2027 not on sale); river ~40 m but sites behind trees.
- 15127 St-Paulin: pin in a field -> 46.4141,-73.0633 (159 m); 142 sites.
- 15034 aux Bouleaux: 62/212 traveller on legend; webrez engine.
- 15031 Flots Bleus: not waterfront -> coastal shore (operator 'En bord de mer' class, campground runs to the shore).
- 15162 de l'Estrie: pond kept on nightly 003-008; pond ~0.8-0.9 ha.
- 15152 Demi-Lieue: riverview -> coastal shore ('bord du fleuve' class, row 500-510); ~190 traveller of ~365.

## Unread / refused
- tourismedolbeaumistassini.ca timed out (one try).
- Esri export 500 twice on a 100 m frame at Flots Bleus.
- No permission refusals.
