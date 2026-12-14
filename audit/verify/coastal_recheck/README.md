# Coastal shore re-check (AWH 2026-12-14: "yes, run a dedicated pass")

The 2026-11-28 rename (commit 0209f076) turned 95 big-water `bayview` and 30 Great-Lake
`lakeview` entries into `coastal shore` mechanically. Many of those view calls rested on
operator prose only; Vanderbilt County Park 3963 (MI) turned out to have no view
(coastal inland, 3bbace9d). This pass re-judges the rest from imagery, heights and photos.

- 125 renamed; 3 gone, 2 already down to coastal inland, 2 back to bayview; 3 re-verified
  since with a real sightline (7039, 12684, 13564) - skipped. 115 queued in
  batches/cs-01 .. cs-12 (ten each, by state).
- Per batch: fill brief_template.txt (__BATCH__ = cs-NN, __SCRATCH__ = a scratch dir),
  ONE agent at a time (alternating with phase 7 batches), results/<id>.json, then
  `python3 -I audit/verify/coastal_recheck/apply.py --apply <ids>` (dry run without
  --apply; note lines are printed for a hand edit), commit.

- cs-01 (2026-12-14): 5 kept coastal shore (Garnet Rock, Port Browning, Thunderbird, Crystal Cove Moro, El Capitan), 2 up to bayfront (Meaher, Beachcomber - re-pinned 254 m to the spit), 3 down to coastal inland (Okeover Arm, Oceanside RV, Haydn Turner).

- cs-02 (2026-12-14): 6 kept coastal shore (San Clemente, Port San Luis, Harbor RV Fort Bragg, Woodland Park, Baraga, Lakeport North), 3 down to coastal inland (Gaviota, Reach Knolls, Cheboygan); Lamoine 4173 to coastal inland on AWH's ruling; pins Cheboygan ~2 km, Lakeport North ~450 m.

- cs-03 (2026-12-14): 7 kept coastal shore (Gladstone Bay, Stafford, Caseville, Magnus, Little Girl's Point, L'Anse, Bay Ridge), 2 down to coastal inland (Lexington, St. James), Oak Beach down to not waterfront (M-25 between); pins Little Girl's Point and L'Anse. apply.py now holds --AWH entries.

- cs-04 (2026-12-14): 8 kept coastal shore (Temperance River Lower, Buccaneer, Bay St. Louis Beachfront, Cap Lumiere, Plage Gagnon, Baie des Chaleurs, Murray Beach, Iles Jeannot), Lomond down to coastal inland, Bouctouche Baie down to not waterfront (Route 475 + houses between); pins Temperance River, Baie des Chaleurs.

- cs-05 (2026-12-14): 7 kept coastal shore (Elliston, Landfall, Celtic Rendezvous, Harbour View, Oceanside Port au Choix, Shoal Point, Inverness Beach Village), Ocean View Little Bay to bayfront, Dildo Run and Harbour Light down to coastal inland; pins Shoal Point, Harbour View, Landfall.

- cs-06 (2026-12-14): 6 kept coastal shore (Hide Away, Mavillette, Meat Cove, Plage Saint-Pierre, Seafoam on three sites, Waves End), Norse Cove and Point Cross to bayfront, Hyclass to bayview (Havre Boucher harbour), Mountain Vista down to coastal inland (inclusion re-check: may be cottages only).

- cs-07 (2026-12-14): 5 kept coastal shore (Battery, Caribou-Munroes Island, Five Islands, Lake Erie SP, Long Point NY), Boylston down to not waterfront (wooded, uphill of a small harbour), Graves Island and Indian Island down to coastal inland, River Ryan to bayview (Lingan Bay); Evangola 322 kept coastal shore on AWH's photo check of sites 35, 37, 41; pins Battery, Boylston.

cs-08 trimmed 2026-12-14: 8198 Sturgeon Bay, 8311 Thessalon Lakeside, 8328 Providence Bay and 12714 Victoria Park were already judged under the coastal rules in Ontario phase 7 batches p3-990..993 the same day.

- cs-08 (2026-12-14, six after the trim): 3 kept coastal shore on operator photos (Brookside Beach, Niagara Shores, Sodus Point KOA), 3 down to coastal inland (Sheridan Bay, Perry Township, Rock Point); Rock Point re-pinned off the private trailer park next door.

- cs-09 (2026-12-14): 5 kept coastal shore (Virginia's Beach, Panmure Island, Red Point, Rocher Panet, Soleil Couchant), Cape Croker to bayfront (Dibew beach sites), Chippewa Park to bayview (backwater), Argyle Shore down to coastal inland, St. Peter's Park down to not waterfront; Lampe 660 to bayview on AWH (northern-edge sites see Presque Isle Bay).

- cs-10 (2026-12-14): 6 kept coastal shore (Rivière-Ouelle, Phare à Percé, Nature Océan, Côte Surprise, Griffon, des Étoiles), Levesque to bayfront (low point, not a bluff), Parc de la Rive and Domaine Ensoleillé down to coastal inland (the only water-side sites are open-beach sand / under 21 ft), Fishermen's Memorial to bayview (Point Judith Pond).

- cs-11 (2026-12-14): 4 kept coastal shore (Cape Charles KOA, Salt Creek, Summertide, Swinomish casino RV park), 6 down: Joemma Beach, Bay View, Bruceport, Kayak Point, San Juan County Park to coastal inland, Cap Sante Marina to bayview; Kayak Point re-pinned.

- cs-12 (2026-12-14): 4 kept coastal shore (North and South Nicolet Bay, Herbster, Memorial Park Washburn), North Bay Shore down to coastal inland; Memorial Park website moved.

COMPLETE 2026-12-14: all 12 batches done (111 entries after the cs-08 trim). Owner-rated entries were held and asked (Lamoine -> coastal inland, Evangola kept, Lampe -> bayview).
