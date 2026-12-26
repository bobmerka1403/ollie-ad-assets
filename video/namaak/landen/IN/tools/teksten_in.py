# teksten boven de ads (Brandons tekst met de vaste aanpassingen) en teksten-IN.md
import json,re
D=json.load(open('/home/claude/gen3/txt/brandon_teksten.json'));P='/home/claude/ollie-ad-assets/video/namaak/landen/IN/'
V={1:'hope-ur-good',2:'over-him',3:'toxic-man',4:'im-fine',5:'fridge-space',6:'soon',7:'fights-man',8:'fights-woman'}
X={2:[('I asked him one simple question, for closure: why did it end?','I wanted to know one thing, for closure: why did it end?')],
3:[('So I asked Brandon who the toxic one was.','So I gave Brandon the chat to find out who the toxic one was.')],
4:[('I told him to read it as my lawyer.','I expected him to read it as my lawyer.')],
7:[("he can't be bought. I asked.","he can't be bought."),('was a photo of me and Naina, the rajma circled, and one sentence about both of us.','was one sentence about both of us.')],
8:[("By now you've seen the link.","By now you've seen the report.")]}
for n,v in V.items():
    s=D[f'IN{n}']['body']
    for a,b in X.get(n,[]):assert s.count(a)==1,(n,a);s=s.replace(a,b)
    s=s.replace('COURT OF BRANDON','COURT OF OLLIE').replace('Brandon','Ollie');assert 'randon' not in s and 'trustpilot' not in s.lower()
    open(P+f'teksten/{n}_{v}.txt','w').write(s.strip()+'\n')
open(P+'teksten/kop.txt','w').write('Finally know the truth\n⭐ 4.7 stars. The honest answer you were looking for\n')
# tabel uit de gebouwde pagina's
o=['# Generaal-video\'s India (Indiaas Engels): teksten van 1 t/m 8 (26-12-2026)','','Letterlijk overgeschreven van Brandons IN-versies (HD). Enige aanpassingen: merk, "encrypted" -> "private" (3 en 4), foto-bericht met "Ollie\'s report" in plaats van de link.','Vaste teksten: Drop your conversation here / or click to upload / Uploading… / Checking messages… / Strong signal / Continue → / Your report is ready / Read the report → / Page n of 6 / Every chat hides a story. / Investigate yours. / whatolliethinks.com','']
cl=lambda t:re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t.replace('<br>',' '))).strip()
for n,v in V.items():
    s=open(P+f'IN_{n}_{v}/src/ad.html').read();g=lambda p,f=0:re.search(p,s,f).group(1)
    L=json.loads(g(r'(?m)^const L=(.*);$'));ST=json.loads(g(r'(?m)^const ST=(.*);$'));nm=g(r'<small>(\w+)</small>')
    o+=[f'## IN_{n}_{v}','**Hook:** '+cl(g(r'id="hook">(.*?)</div>',re.S)),'','**Bestand:** '+cl(g(r'class="lb">(.*?)</div>')),'','**Chat:**']+[f'- {nm if c[0] else "ik"}: {cl(c[1])}' for c in L]
    pg=s[s.index('const PG=['):s.index('const FIXYC')];pg=re.sub(r'`\+BV\.map.*?`<div','`<div',pg,flags=re.S);T=[cl(t) for t in re.findall(r'(?<!/)>([^<>`]+)<',pg)]
    o+=['','**Laadregels:** '+' / '.join(t for _,t in ST),'','**Rapport:** '+' / '.join(t for t in T if t and t!='0')]
    if 'WhatsApp-scherm' in s:
        i=s[s.index('id="sI"'):s.index('id="sE"')];o+=['','**WhatsApp:** '+' / '.join(cl(t) for t in re.findall(r'(?:white-space:nowrap;color:#111|color:#6f9a76|transform-origin:100% 100%|letter-spacing:-.2px)">(.*?)(?:</div>|<span)',i))]
    o+=['']
open(P+'teksten-IN.md','w').write('\n'.join(o))
