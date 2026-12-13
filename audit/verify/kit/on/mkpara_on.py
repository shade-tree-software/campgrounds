# mkpara_on.py SCRATCH p3-NNN -> SCRATCH/p3-NNN_para.txt (on_head.txt + one line per entry)
import json,sys
S,N=sys.argv[1],sys.argv[2]; sys.path.insert(0,'.'); import campground_store; by={x['id']:x for x in campground_store.load('campgrounds.json')}
head=open('audit/verify/kit/on/on_head.txt',encoding='utf-8').read().rstrip('\n')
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
    nl=(e.get('note') or '').lower()+' '+e['name'].lower()
    web=(e.get('website') or '')
    if own=='private':
        if not isinstance(lo,(int,float)): tail.append('find a posted nightly rate or engine quote (C$)')
        elif lo>69: tail.append('stored rate is over the C$69 gate - confirm the cheapest electric night for a 23-ft rig in any season and run gateways.py')
        elif lo>=58: tail.append('rate is near the C$69 gate - confirm a dated base rate')
        tail.append('Google rating, nightly/transient share vs seasonal sites, long-stay tests')
    if own=='local' and ('conservation' in nl or any(k in web for k in ('grca','lprca','npca','scrca','conservationhamilton','kettlecreek','lowerthames','thamesriver','mvca','svca','abca','trca','cvc','quinte','cataraqui','rvca','lsrca','halton'))): tail.append('conservation authority: own camping page or booking engine for the nightly RV rate, seasonal share, season and site types')
    elif own=='local': tail.append('municipal/township: who runs it now, the nightly RV rate and booking route, seasonal share')
    if ('fair' in nl and own=='local') or 'exhibition' in nl: tail.append('fair/exhibition grounds: show ordinary nights outside events')
    if own=='provincial' and 'ontarioparks' in web: tail.append('Ontario Parks: park page (operating dates, alerts) + GoingToCamp maps/site details (electric count and amps, 23-ft fit, loops); confirm stored fees against ontarioparks.ca/fees')
    if own=='provincial' and 'stlawrenceparks' in web: tail.append('St. Lawrence Parks: own booking/fee/stay rules vs the provincial:ON row - recommend policy_ref none with own groups if they differ')
    if own=='provincial' and not ('ontarioparks' in web or 'stlawrenceparks' in web): tail.append('provincial but not an Ontario Parks/SLPC link - confirm the operator and ownership')
    if own=='federal': tail.append('Parks Canada: campground page + fees page (reservation.pc.gc.ca 403s - skip it); RV length limits, electric, season')
    if wf!='not waterfront': tail.append(f'check the stored {wf} value hard (sites, distance, what lies between)')
    if 'koa' in e['name'].lower(): tail.append('KOA: price with koa.py as for any private park')
    if any(k in nl for k in ('lake huron','georgian bay','lake erie','lake ontario','lake superior','north channel','great lake','sauble','wasaga','pinery','sandbanks','presqu','long point','bayfield','grand bend','port elgin','tobermory','manitoulin')): tail.append('Great Lakes: coastal shore (dunes or the lake in sight within ~1 mile) vs coastal inland (easy walk, no highway/town/cottage strip between) vs not')
    if any(k in nl for k in ('reservoir','conestogo','belwood','guelph lake','fanshawe','wildwood','pittock','dam')): tail.append('reservoir: measure to the high-water edge, never the drawn-down water')
    if any(k in nl for k in ('river','creek','st. lawrence','ottawa river','french river','thames','grand river','saugeen','maitland','credit','rideau','trent')): tail.append('river: riverfront/riverview vs creekside by width (~30 m)')
    if any(k in nl for k in ('casino','legion','lodge')): tail.append('casino/lodge/legion: an RV park booking ordinary nights stays; members-only camping = drop candidate')
    if 'ohv' in nl or 'atv' in nl: tail.append('ATV: general campground with trail access = caveat; off-road park/staging = out')
    if any(k in nl for k in ('first nation','band','reserve')) and own!='private': tail.append('First Nation: a band-run commercial campground is ownership private')
    if own=='private': tail.append('long-stay check: age rule (note line, not a drop), park-model/lot sales, seasonal-only or "transient sites limited" wording, nightly share, winter closure')
    parts.append(f"{i} {e['name']} ({', '.join(bits)})"+(': '+'; '.join(tail) if tail else '')+'.')
open(f'{S}/{N}_para.txt','w',encoding='utf-8').write(head+'\nTHIS BATCH: '+' '.join(parts)+'\n'); print(N,len(ids))
