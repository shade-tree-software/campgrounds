# mkpara_ut.py SCRATCH p3-NNN -> SCRATCH/p3-NNN_para.txt (ut_head.txt + one line per entry)
import json,sys
S,N=sys.argv[1],sys.argv[2]; sys.path.insert(0,'.'); import campground_store; by={x['id']:x for x in campground_store.load('campgrounds.json')}
head=open('audit/verify/kit/ut/ut_head.txt',encoding='utf-8').read().rstrip('\n')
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
    if own=='state' and 'stateparks.utah.gov' in (e.get('website') or ''): tail.append('stateparks.utah.gov page + utahstateparks.reserveamerica.com site list (types, lengths, hookups, GIS points) + closure notice')
    if own=='federal' and 'nps.gov' in (e.get('website') or ''): tail.append('NPS: posted RV/combined length limit for this campground + rec.gov window')
    if 'great salt' in (e.get('note') or '').lower()+e['name'].lower() or 'antelope island' in e['name'].lower(): tail.append('Great Salt Lake: measure to the current water and to the high-water line, give both')
    if 'powell' in (e.get('note') or '').lower() or any(k in e['name'] for k in ('Bullfrog','Halls Crossing','Hite')): tail.append('Lake Powell: measure to full pool 3,700 ft, not the drawn-down water')
    if 'casino' in e['name'].lower(): tail.append('casino/tribal RV park: real nightly RV sites with hookups and a rate, not an overnight lot')
    if 'sahara' in e['name'].lower() or 'ohv' in e['name'].lower(): tail.append('OHV: staging camp = out (Little Sahara, Coral Pink OHV side, Paiute Trail)')
    parts.append(f"{i} {e['name']} ({', '.join(bits)})"+(': '+'; '.join(tail) if tail else '')+'.')
open(f'{S}/{N}_para.txt','w',encoding='utf-8').write(head+'\nTHIS BATCH: '+' '.join(parts)+'\n'); print(N,len(ids))
