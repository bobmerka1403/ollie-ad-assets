# Maakt teksten/<nr>_<verhaal>.txt uit Brandons lange teksten; elke aanpassing moet precies raak zijn.
import json
d=json.load(open('/home/claude/gen3/txt/brandon_teksten.json'));T='/home/claude/ollie-ad-assets/video/namaak/landen/FR/teksten/'
V={1:'hope-ur-good',2:'over-him',3:'toxic-man',4:'im-fine',5:'fridge-space',6:'soon',7:'fights-man',8:'fights-woman'}
A={1:[],
2:[('Je lui ai posé une seule question, pour passer à autre chose : pourquoi ça s’est fini ?','Je voulais savoir une seule chose, pour passer à autre chose : pourquoi ça s’est fini ?')],
3:[('Alors j’ai demandé à Brandon c’était qui, le toxique.','Alors j’ai donné la conversation à Ollie pour savoir c’était qui, le toxique.')],
4:[('par Brandon','par Ollie'),('Je lui ai dit de tout lire comme si c’était mon avocat.','Je m’attendais à ce qu’il lise tout comme si c’était mon avocat.')],
5:[],6:[],
7:[('et on peut pas l’acheter. J’ai demandé.','et on peut pas l’acheter.'),('une photo de Léa et moi, le poulet entouré en rouge, et une phrase sur nous deux.','une phrase sur nous deux.')],
8:[('T’as dû voir le lien.','T’as dû voir le rapport.')]}
for n,v in V.items():
    s=d[f'FR{n}']['body']
    for a,b in A[n]:assert s.count(a)==1,(n,a);s=s.replace(a,b)
    s=s.replace('de Brandon :','d’Ollie :').replace('de Brandon','d’Ollie').replace('TRIBUNAL DE BRANDON','TRIBUNAL D’OLLIE').replace('Brandon','Ollie')
    assert 'randon' not in s.lower();open(f'{T}{n}_{v}.txt','w').write(s.strip()+'\n')
open(T+'kop.txt','w').write('Kop: Enfin la vérité\nBeschrijving: ⭐ 4,7 étoiles. La réponse honnête que tu cherchais\n')
