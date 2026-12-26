# teksten.py : schrijft teksten/<nr>_<verhaal>.txt, kop.txt en teksten-TH.md uit Brandons advertentieteksten en inhoud_th.py
import json,re,os,sys
H=os.path.dirname(os.path.abspath(__file__));sys.argv=['x'];src=open(H+'/bouw_th.py',encoding='utf8').read().split("for n in ([int(x)")[0];exec(src.replace('__file__',repr(H+'/bouw_th.py')))
d=json.load(open('/home/claude/gen3/txt/brandon_teksten.json'))
V={1:[],2:[('เราถามแค่ข้อเดียว จะได้จบๆ: ทำไมถึงเลิกกัน','เราอยากรู้แค่เรื่องเดียว จะได้จบๆ: ทำไมถึงเลิกกัน')],
3:[('เลยถามแบรนดอนว่าใครคือตัวท็อกซิก','เลยส่งแชทให้แบรนดอน จะได้รู้ว่าใครคือตัวท็อกซิก')],
4:[('เราสั่งให้เขาอ่านในฐานะทนายของเรา','เรานึกว่าเขาจะอ่านในฐานะทนายของเรา')],5:[],6:[],
7:[(' และติดสินบนไม่ได้ เราลองแล้ว',' และติดสินบนไม่ได้'),('ที่ได้คือหน้าสุดท้าย รูปเรากับมุก หม้อหุงข้าววงไว้ กับประโยคเดียวถึงเราทั้งคู่','ที่ได้คือประโยคเดียวถึงเราทั้งคู่')],
8:[('คงเห็นลิงก์แล้ว ขออธิบาย','คงเห็นรายงานแล้ว ขออธิบาย')]}
os.makedirs(TH+'/teksten',exist_ok=True)
for n in range(1,9):
    t=d[f'TH{n}']['body']
    for a,b in V[n]:assert t.count(a)==1,(n,a);t=t.replace(a,b)
    t=t.replace('แบรนดอน','Ollie');t=re.sub(r'([\u0e00-\u0e7f])Ollie',r'\1 Ollie',t);t=re.sub(r'Ollie([\u0e00-\u0e7f])',r'Ollie \1',t);assert 'แบรนด' not in t and 'Brandon' not in t
    open(f'{TH}/teksten/{n}_{NAAM[n]}.txt','w',encoding='utf8').write(t+'\n')
open(TH+'/teksten/kop.txt','w',encoding='utf8').write('ได้รู้ความจริงสักที\n⭐ 4.7 ดาว คำตอบตรงๆ ที่คุณตามหา\n')
o=['# TH: alle tekst per video (letterlijk uit Brandons HD-versies; " / " = regelafbreking)','','Vast in alle video\'s: ลากแชทมาวางตรงนี้ · หรือเลือกไฟล์ · กำลังอัปโหลด… · กำลังเช็กข้อความ… · เนื้อหาแน่น · ต่อไป → · รายงานเสร็จแล้ว · อ่านรายงาน → · หน้า n จาก 6 · eindscherm ทุกแชท / มีเรื่องซ่อนอยู่ / แล้วแชทของคุณล่ะ','Aangepast: ที่เข้ารหัสไว้ (versleuteld) wordt ที่เป็นส่วนตัว (privé) in de hook van 3 en 4; What Brandon Thinks wordt What Ollie Thinks; webadres in het berichtenscherm wordt รายงานของ Ollie.','']
kaal=lambda h:re.sub(r'(\s*\|\s*)+',' | ',re.sub(r'<[^>]+>','|',re.sub(r'<br>',' / ',re.sub(r'</?span[^>]*>','',h)))).strip(' |')
for n in range(1,9):
    v=VID[n]();ik=lambda w:v['wie'] if w else 'ik'
    o+=[f'## {n} {NAAM[n]}','- Hook: '+v['hook'].replace('<br>',' / '),'- Bestand: '+v['bestand'],'- Chat: '+' · '.join(f'{ik(a)}: {b}' for a,b in v['chat']),'- Geel in de lader: '+' · '.join(v['hi']),'- Status: '+' · '.join(x+'…' for x in v['st'])]
    o+=[f'- Pagina {a}: '+kaal(b) for a,b in v['pag']]
    if 'lijn' in v:o+=['- Berichtenscherm: '+v['lijn']['naam']+' | '+v['lijn']['titel'].replace('<br>',' / ')+' | รายงานของ Ollie | '+v['lijn']['bubbel']+' | อ่านแล้ว 22:14','- Getypt: '+' · '.join(f'{f} {s}' for f,s,_ in v['lijn']['typ'])]
    o+=['']
open(TH+'/teksten-TH.md','w',encoding='utf8').write('\n'.join(o))
