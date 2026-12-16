# mkpara_qc.py SCRATCH p3-NNN -> SCRATCH/p3-NNN_para.txt (qc_head.txt + one line per entry)
import json,sys
S,N=sys.argv[1],sys.argv[2]; sys.path.insert(0,'.'); import campground_store; by={x['id']:x for x in campground_store.load('campgrounds.json')}
head=open('audit/verify/kit/qc/qc_head.txt',encoding='utf-8').read().rstrip('\n')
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
        if not isinstance(lo,(int,float)): tail.append('find a posted nightly rate, engine quote or Bonjour Québec maximum (C$, before tax)')
        elif lo>69: tail.append('stored rate is over the C$69 gate - confirm the cheapest electric night for a 23-ft rig in any season and run gateways.py')
        elif lo>=58: tail.append('rate is near the C$69 gate - confirm a dated base rate')
        tail.append('Google rating, nightly/transient share vs seasonal sites, long-stay tests')
    if own=='local': tail.append('municipal/regional/ZEC: who runs it now, the nightly RV rate (tax treatment) and booking route, nightly vs seasonal share, Halte VR = stopover or campground')
    if own=='provincial' and 'sepaq' in web: tail.append('Sépaq: park camping pages, tarifs, camping map PDF and reservation site details (secteurs, 2/3-service count and amps, 23-ft fit, dump, 2026 season); parc national = access fee named in the fees note')
    if own=='provincial' and 'sepaq' not in web: tail.append('provincial but not a sepaq.com link - confirm the operator (réserve faunique run by a Cree/Innu corporation, Crown corporation) and ownership')
    if own=='federal': tail.append('Parks Canada: campground page + fees page (reservation.pc.gc.ca 403s - skip it); RV length limits, electric, season')
    if wf!='not waterfront': tail.append(f'check the stored {wf} value hard (nightly sites, distance, what lies between)')
    if 'koa' in e['name'].lower(): tail.append('KOA: price with koa.py as for any private park')
    nls=nl.replace('bas-saint-laurent','').replace('bas-st-laurent','')
    if any(k in nls for k in ('fleuve','st. lawrence','saint-laurent','st-laurent','estuar','gulf','golfe','gaspé','gaspe','percé','perce','madeleine','chaleur','charlevoix','côte-nord','cote-nord','rimouski','matane','kamouraska','rivière-du-loup','tadoussac','saguenay','havre-saint-pierre','sept-îles','baie-comeau','godbout','montmagny','sainte-flavie','du bic')): tail.append('St. Lawrence: river upstream of Quebec City; estuary/Gulf downstream = coastal shore / coastal inland rules (on-water = bayfront)')
    if any(k in nl for k in ('réservoir','reservoir','baskatong','taureau','kipawa','gouin','barrage',' dam ')): tail.append('reservoir/dam-controlled lake: measure to the high-water edge')
    if any(k in nl for k in ('rivière','riviere','river','ruisseau','creek','richelieu','outaouais','ottawa river','saint-maurice','chaudière','yamaska','rouge')): tail.append('river: riverfront/riverview vs creekside by width (~30 m)')
    if any(k in nl for k in ('golf','ski','marina','pourvoirie','auberge','hôtel','hotel','casino')): tail.append('shared business (golf/ski/marina/pourvoirie/inn): judge the camping on its own; Google rating may be shared')
    if 'vtt' in nl or 'atv' in nl or 'quad' in nl: tail.append('ATV/VTT: general campground with trail access = caveat; off-road park/staging = out')
    if any(k in nl for k in ('première nation','premiere nation','first nation','cree','cri ','innu','mohawk','atikamekw','wendake','mashteuiatsh','kahnawake')) and own!='private': tail.append('First Nation: a band-run commercial campground is ownership private')
    if own=='private': tail.append('long-stay check: voyageurs vs saisonniers share (operator map first), lot sales (terrains à vendre), seasonal-only or limited-voyageurs wording, age rule (note line), minimum stays')
    parts.append(f"{i} {e['name']} ({', '.join(bits)})"+(': '+'; '.join(tail) if tail else '')+'.')
open(f'{S}/{N}_para.txt','w',encoding='utf-8').write(head+'\nTHIS BATCH: '+' '.join(parts)+'\n'); print(N,len(ids))
