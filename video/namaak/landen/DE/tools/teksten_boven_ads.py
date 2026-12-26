# Schrijft DE/teksten/<nr>_<verhaal>.txt uit Brandons lange teksten, met alleen de vaste Ollie-aanpassingen.
import json,os
D='/home/claude/ollie-ad-assets/video/namaak/landen/DE/teksten/';os.makedirs(D,exist_ok=True)
T=json.load(open('/home/claude/gen3/txt/brandon_teksten.json'))
V={1:'hope-ur-good',2:'over-him',3:'toxic-man',4:'im-fine',5:'fridge-space',6:'soon',7:'fights-man',8:'fights-woman'}
W={2:[('Ich hatte nur eine Frage, damit ich abschließen kann: Warum war Schluss?','Ich wollte nur eins wissen, damit ich abschließen kann: Warum war Schluss?')],
 3:[('Also hab ich Brandon gefragt, wer von uns toxisch ist.','Also hab ich Ollie den Chat gegeben, um zu wissen, wer von uns toxisch ist.')],
 4:[('Ich hab gesagt: Lies das als mein Anwalt.','Ich hab erwartet, dass er das als mein Anwalt liest.')],
 7:[('sagt, was er denkt, und ist nicht käuflich. Ich hab gefragt.','sagt, was er denkt, und ist nicht käuflich.'),('Bekommen hab ich auf der letzten Seite ein Foto von Franzi und mir, rot markiert, mit einem Satz über uns beide.','Bekommen hab ich auf der letzten Seite einen Satz über uns beide.')],
 8:[('den Link kennst du inzwischen.','den Report kennst du inzwischen.')]}
for n,v in V.items():
    b=T[f'DE{n}']['body']
    for a,c in W.get(n,[]):
        assert b.count(a)==1,(n,a);b=b.replace(a,c)
    b=b.replace('BRANDON','OLLIE').replace('Brandon','Ollie');assert 'randon' not in b
    open(f'{D}{n}_{v}.txt','w').write(b+'\n')
open(D+'kop.txt','w').write('Kop: Endlich die Wahrheit wissen\nBeschreibung: ⭐ 4,7 Sterne. Die ehrliche Antwort, die du gesucht hast\n')
