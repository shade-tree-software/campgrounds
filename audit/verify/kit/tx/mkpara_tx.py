# mkpara_tx.py SCRATCH p3-NNN -> SCRATCH/p3-NNN_para.txt (tx_head.txt + one line per entry)
import json,sys
S,N=sys.argv[1],sys.argv[2]; sys.path.insert(0,'.'); import campground_store; by={x['id']:x for x in campground_store.load('campgrounds.json')}
head=open('audit/verify/kit/tx/tx_head.txt',encoding='utf-8').read().rstrip('\n')
ids=[x['entry']['id'] for x in json.load(open(f'audit/verify/batches/{N}.json'))]
parts=[]
for i in ids:
    e=by[i]; wf=e.get('waterfront'); own=e.get('ownership'); r=e.get('rating') or {}; pr=e.get('policy_ref')
    f=e.get('fees') or {}; lo,hi=f.get('nightly_low'),f.get('nightly_high')
    bits=[own+(f' ({pr})' if pr else '')]
    if wf!='not waterfront': bits.append(f'stored {wf}')
    bits.append((f'stored ${lo:g}'+(f'-{hi:g}' if isinstance(hi,(int,float)) and hi!=lo else '')) if isinstance(lo,(int,float)) else 'no rate stored')
    if own=='private': bits.append(f"RV Life {'$'*(r.get('price_tier') or 0) or 'none'}")
    if not e.get('phone'): bits.append('no phone stored')
    tail=[]
    if own=='private':
        if not isinstance(lo,(int,float)): tail.append('find a posted nightly rate or engine quote')
        elif lo>50: tail.append('stored rate is over the US$50 gate - confirm the cheapest electric night for a 23-ft rig and run gateways.py')
        elif lo>=42: tail.append('rate is near the gate - confirm a dated base rate')
        tail.append('Google rating, long-stay tests')
    if ('fair' in e['name'].lower() and own=='local') or 'agricenter' in e['name'].lower(): tail.append('fairgrounds/agricenter: show ordinary nights outside events')
    if 'dyrt' in (e.get('website') or '') or 'dispersed' in e['name'].lower(): tail.append('aggregator-only link / dispersed: find the agency page and confirm designated sites a 23-ft rig fits')
    if own=='federal' and 'dispersed' not in e['name'].lower() and 'recreation.gov' not in (e.get('website') or '')+json.dumps(e.get('booking') or {}): tail.append('no rec.gov link stored - check for a listing (none = first-come)')
    if wf!='not waterfront': tail.append(f'check the stored {wf} value hard')
    if 'koa' in e['name'].lower(): tail.append('KOA: price with koa.py as for any private park')
    if own=='state': tail.append('tpwd.texas.gov park page + alerts and /fees-facilities/campsites (types, counts, amps, prices); per-site lengths from Wayback captures of the reservation system or the 2026-10-12 repo caches (the live system shows a maintenance page)')
    if own=='federal' and 'nps.gov' in (e.get('website') or ''): tail.append('NPS: posted RV/combined length limit for this campground + rec.gov window')
    if any(k in (e.get('note') or '').lower()+e['name'].lower() for k in ('lake','reservoir','texoma','amistad','falcon','choke canyon','meredith','travis','buchanan','rayburn','toledo bend','lewisville','grapevine','whitney','belton','somerville','livingston','conroe','possum kingdom')) or (wf!='not waterfront' and 'lake' in wf): tail.append('lake/reservoir: measure to the conservation-pool / high-water edge (give the published pool elevation used), never the drawn-down water')
    if any(k in e['name'].lower()+(e.get('note') or '').lower() for k in ('galveston','padre','mustang','port aransas','rockport','matagorda','surfside','bolivar','port o','corpus','freeport','seadrift','palacios','kemah','gulf','beach','laguna','port lavaca','sargent','crystal beach','jamaica beach','boca chica','port isabel','aransas')) or wf in ('bayfront','bayview','coastal shore','coastal inland'): tail.append('coastal: apply coastal shore / coastal inland / bayfront / bayview exactly; open-beach sand camping = drop candidate; check hurricane-damage status')
    if 'ohv' in e['name'].lower() or 'atv' in e['name'].lower(): tail.append('OHV: staging camp = out, general campground with OHV access = flag')
    if 'famcamp' in e['name'].lower().replace(' ','') or 'fam camp' in e['name'].lower() or 'military' in (e.get('note') or '').lower(): tail.append('military FamCamp: say whether the public (not just ID-card holders) can book; if not, drop candidate')
    if own=='private': tail.append('long-stay check: age rule (note line, not a drop), Winter Texan / workforce / owner-lot or membership wording, monthly/seasonal-preferred wording, nightly share, summer or winter closure')
    parts.append(f"{i} {e['name']} ({', '.join(bits)})"+(': '+'; '.join(tail) if tail else '')+'.')
open(f'{S}/{N}_para.txt','w',encoding='utf-8').write(head+'\nTHIS BATCH: '+' '.join(parts)+'\n'); print(N,len(ids))
