import json,re,csv,collections
D='PAD_NAAR_TOOLUITVOER/'
o=[]
for f in ['toolu_011MXJ9xXw4uY4NsCuLdYJug','toolu_01E2XRCiDkaEGjaLMYQosooW','toolu_01WmVtjLsRfHqxZa3GsdamWd','toolu_01Aud7nZHQg7hV1iQnkpPjEX']:
    d=json.load(open(D+f+'.txt')); assert not d.get('errors'); o+=d['data']['a']['nodes'];print(d['data']['a']['pageInfo']['hasNextPage'],d['data'].get('ordersCount'),(d.get('extensions')or{}).get('search'))
o=list({x['name']:x for x in o+json.load(open(D+'toolu_01Xm6zfYzY8xNMvMBuw1fj3Q.txt'))['data']['a']['nodes']}.values());o.sort(key=lambda x:x['createdAt'])
print(len(o),len({x['name'] for x in o}),o[0]['createdAt'],o[-1]['createdAt'], collections.Counter(x['displayFinancialStatus'] for x in o))
o=[x for x in o if not x['cancelledAt'] and not x['test'] and float(x['currentTotalPriceSet']['shopMoney']['amount'])>0]
ads=json.loads(json.load(open(D+'toolu_014wSLaaYRWxmNqT5awEe736.txt'))['ad_entities'])
def n(v):
    if v is None:return 0.0
    if isinstance(v,dict):v=v.get('value')or 0
    try:return float(v)
    except:return 0.0
byid={a['id']:a for a in ads}; byname=collections.defaultdict(list)
for a in ads:byname[a['name']].append(a['id'])
R=collections.defaultdict(list);none=old=viaattr=0; C=collections.Counter()
for x in o:
    ca={c['key']:c['value'] for c in x['customAttributes']}
    i=ca.get('_first_ad_id');via=0
    if not i:
        try:a1=json.loads(ca.get('_attr','{}')).get('ad1')or{}
        except:a1={}
        i=a1.get('ad')
        if not i and a1.get('cnt'):
            b=byname.get(a1['cnt'].replace('+',' '),[]); i=b[0] if len(b)==1 else 'x'
        via=1
    x['via']=via
    if not i:none+=1
    elif i in byid:R[i].append(x);viaattr+=via
    else:old+=1
print('orders',len(o),'gekoppeld',sum(map(len,R.values())),'waarvan attr',viaattr,'zonder ad',none,'oud',old)
def rev(l):return sum(float(x['currentTotalPriceSet']['shopMoney']['amount'])for x in l)
rows=[]
for a in ads:
    l=R[a['id']]; vid=n(a['video_p25_watched_actions'])>0 or n(a['video_thruplay_watched_actions'])>0 or 'generaal' in a['name'].lower()
    rows.append(dict(ad_id=a['id'],ad=a['name'],set=a['adset_name'],sid=a['adset_id'],status=a['effective_status'],video=int(vid),uitgave=n(a['amount_spent']),vertoningen=int(n(a['impressions'])),kijktijd=n(a['video_avg_time_watched_actions']),p25=n(a['video_p25_watched_actions']),p50=n(a['video_p50_watched_actions']),p75=n(a['video_p75_watched_actions']),p100=n(a['video_p100_watched_actions']),thru=n(a['video_thruplay_watched_actions']),klik=n(a['link_click']),pag=n(a.get('landing_page_view',a.get('omni_landing_page_view'))),chk=n(a['omni_initiated_checkout']),orders=len(l),nieuw=len({x['customer']['id'] for x in l if x['customer'] and (x['customerJourneySummary'] or {}).get('customerOrderIndex')==1}),omzet=round(rev(l),2),meta_n=n(a['omni_purchase']),meta_eur=n(a['omni_purchase_values']),freq=n(a['frequency'])))
w=csv.DictWriter(open('/home/claude/ollie-ad-assets/video/stand/live_videos_2026-12-30_1920.csv','w'),rows[0].keys());w.writeheader();w.writerows(sorted(rows,key=lambda r:-r['uitgave']))
def s(l,t):
    u=sum(r['uitgave']for r in l);k=sum(r['orders']for r in l);m=sum(r['omzet']for r in l);v=sum(r['vertoningen']for r in l)or 1
    print(f"{t[:48]:48} €{u:8.2f} {k:3} nw{sum(r['nieuw']for r in l):3} €{m:7.2f} {m/u if u else 0:5.2f} Meta {sum(r['meta_n']for r in l):3.0f} {sum(r['meta_eur']for r in l)/u if u else 0:4.2f} | p25 {sum(r['p25']for r in l)/v*100:4.1f}% ctr {sum(r['klik']for r in l)/v*100:4.2f} {sum(r['klik']for r in l):.0f}>{sum(r['pag']for r in l):.0f}>{sum(r['chk']for r in l):.0f}")
sets=collections.defaultdict(list)
for r in rows:sets[r['set']].append(r)
for k,l in sorted(sets.items(),key=lambda t:-sum(r['uitgave']for r in t[1])):
    print('==',k);s([r for r in l if r['video']],' video');s([r for r in l if not r['video']],' static');s(l,' totaal')
print()
G=collections.defaultdict(list)
def scr(r):
    m=re.search(r'generaal_(\d)',r['ad']) or re.search(r'(?:IT|ES|DE|AT|CH|FR|PT|IL|IE|UK|US|NL)_(\d)_',r['ad'])
    if m:return m.group(1)
    if 'namaak_02' in r['ad']:return '7'
    if 'namaak_04' in r['ad']:return '2'
    for k,v in dict(toxic='3',fine='4',fridge='5',soon='6',fights_man='7',**{'fights-man':'7','fights_woman':'8','fights-woman':'8','hope':'1','over_him':'2','over-him':'2'}).items():
        if k in r['ad'].lower():return v
for r in rows:
    if r['video']:G[scr(r)].append(r)
allg=[]
for k in sorted(G,key=str):
    s(G[k],'script '+str(k)); 
    if k:
        allg+=G[k]; s([r for r in G[k] if not r['set'].startswith('IT')],'   zonder IT'); print('     ',{c:(round(sum(r['uitgave']for r in G[k] if r['set'][:2]==c),2),sum(r['orders']for r in G[k] if r['set'][:2]==c)) for c in sorted({r['set'][:2]for r in G[k]})})
s(allg,'REEKS');s([r for r in allg if not r['set'].startswith('IT')],'zonder IT')
print([r['ad'] for r in G[None]])
print();
for r in sorted(rows,key=lambda r:-r['uitgave'])[:45]:s([r],r['ad'][:36]+'|'+r['set'][:8])

nm=sorted(int(x['name'][1:]) for x in o)
print(nm[0],nm[-1],[i for i in range(nm[0],nm[-1]+1) if i not in nm])
print("=== 30-12 VIDEO")
for r in sorted(rows,key=lambda r:-r['uitgave']):
    if '30-12 VIDEO' in r['set']: s([r],r['set'][:2]+' '+r['ad'][:44])
import datetime
print('--- FR/PT/IT/ES/DE per dag video-orders')
for c in ['FR','PT','IT','ES','DE','US']:
    k=collections.Counter()
    for i,l in R.items():
        if byid[i]['adset_name'].startswith(c):
            for x in l:k[(datetime.datetime.fromisoformat(x['createdAt'].replace('Z','+00:00'))+datetime.timedelta(hours=1)).strftime('%d')]+=1
    print(c,sorted(k.items()))
for i,l in R.items():
    if byid[i]['adset_name'].startswith('FR 27'):
        for x in l:print(byid[i]['name'],x['name'],x['createdAt'],x['currentTotalPriceSet']['shopMoney']['amount'],x['discountCodes'],(x['customerJourneySummary']or{}).get('customerOrderIndex'))
