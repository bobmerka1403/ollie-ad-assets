# Bouwt de 8 generaal-video's voor Portugal (Europees Portugees) uit de Italiaanse opbouw.
import re,shutil,os,sys
L='/home/claude/ollie-ad-assets/video/namaak/landen/'
N={1:'hope-ur-good',2:'over-him',3:'toxic-man',4:'im-fine',5:'fridge-space',6:'soon',7:'fights-man',8:'fights-woman'}
def js(rows): return '['+','.join(rows)+']'
def q(t): return "'"+t.replace("'","’")+"'"
def chat(rows): return '['+','.join('['+q(a)+','+q(t)+(',1' if '<br>' in t and W else '')+']' for a,t in rows)+']'
W=False
F=[313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,400]
def st(l):
    assert len(l)==17; return 'const ST=['+','.join('[%d,%s]'%(f,q(t)) for f,t in zip(F,l))+'];'
def build(n,hook,label,who,rows,hi,status,pairs,after=None,long=False):
    global W; W=(n==6)
    d=L+'PT/PT_%d_%s'%(n,N[n]); s0=L+'IT/IT_%d_%s/src'%(n,N[n])
    if not os.path.isdir(d+'/src'): shutil.copytree(s0,d+'/src',ignore=shutil.ignore_patterns('couple_orig.jpg'))
    s=open(s0+'/ad.html',encoding='utf8').read()
    def sub(p,b):
        nonlocal s; s,c=re.subn(p,lambda m:b,s,count=1,flags=re.S|re.M); assert c==1,(n,p)
    def rep(a,b,cnt=1):
        nonlocal s; assert a in s,(n,a); s=s.replace(a,b)
    sub(r'<div id="hook">.*?</div>','<div id="hook">'+'<br>'.join(hook)+'</div>')
    sub(r'<div class="lb">.*?</div>','<div class="lb">WhatsApp com '+label+'.txt</div>')
    sub(r'<small>[^<]*</small>','<small>'+who+'</small>')
    sub(r'^const L=\[.*?\]\];','const L='+chat(rows)+';')
    for h in hi: assert h in [t for _,t in rows],(n,h)
    sub(r"^const HI=\[.*?\];",'const HI=['+','.join(q(h) for h in hi)+'];')
    sub(r'^const ST=\[\[.*?\]\];',st(status))
    for a,b in [('Molla qui la chat','Larga aqui a conversa'),('o clicca per sceglierla','ou clica para escolher'),('Segnale forte','Sinal forte'),('Continua →','Continuar →'),
      ('Invio in corso…','A enviar…'),('Controllo dei messaggi…','A verificar as mensagens…'),
      ('Ogni chat nasconde<br>una storia.','Cada conversa<br>esconde uma história.'),('Indaga sulla tua.','Investiga a tua.')]: rep(a,b)
    s=re.sub(r'Pagina \$\{n\} di 6','Página ${n} de 6',s); assert 'Página ${n} de 6' in s,n
    s=re.sub(r'Il tuo report è pronto','O teu relatório está pronto',s); s=re.sub(r'Leggi il report →','Ler o relatório →',s)
    for a,b in pairs: rep(a,b)
    # gele vertaling altijd direct achter het grijze label; gele strepen op tekstbreedte
    rep("$('rp').innerHTML=PG[k][1];CUR=k","$('rp').innerHTML=PG[k][1];CUR=k;document.querySelectorAll('#rp .yc').forEach(e=>{const c=e.previousElementSibling;if(c&&c.classList.contains('chip'))e.style.left=(c.offsetLeft+c.offsetWidth+9)+'px'})")
    s=s.replace('<html lang="it">','<html lang="pt">')
    if after: s=after(s)
    rep('</style></head>','#file .lb{left:79px!important;width:auto!important;padding:0 7px!important;transform:translateX(-50%) rotate(-3deg)!important}</style></head>')
    s,c=re.subn(r'font-size:[\d.]+px;([^"]*">O teu relatório está pronto)',lambda m:'font-size:25.8px;'+m.group(1),s);assert c==1
    s,c=re.subn(r'font-size:33[\d.]*px;([^"]*">Cada conversa)',lambda m:'font-size:31.4px;'+m.group(1),s);assert c==1,(n,'eind')
    open(d+'/src/ad.html','w',encoding='utf8').write(s)
    print(n,'ok')
def lines(s,css,w): return s

# ---------- 1 en 2 ----------
p12=[('Il giorno in cui è finita','O dia em que acabou'),('Secondo te','Para ti'),('In realtà','Na verdade'),
 ('Per te è finita a marzo, Giulia, nella sua<br>macchina. È finita a novembre, la sera del<br>primo “ahah” in risposta a un tuo papiro. Si<br>è solo dimenticato di dirtelo.',
  'Para ti acabou em março, Inês, no carro<br>dele. Acabou em novembro, na noite do<br>primeiro “ahah” a um testamento teu. Só<br>se esqueceu de te avisar.'),
 ("'ago','set','ott','nov','dic','gen','feb','mar'","'ago','set','out','nov','dez','jan','fev','mar'"),
 ('Se n’è andato piano.<br>E con educazione.','Foi-se embora devagar.<br>E com boas maneiras.'),('Parole per messaggio di Simone','Palavras por mensagem do Tiago'),
 ('Nessuno sbatte la porta una parola alla<br>volta. Lui sì. A febbraio eri fidanzata con il<br>suo pollice.','Ninguém bate com a porta uma palavra de<br>cada vez. Ele sim. Em fevereiro já namoravas<br>com o polegar dele.'),
 ('Simone, tradotto','Tiago, traduzido'),('devo pensare<br>a me stesso','preciso de<br>pensar em mim'),('“Non con te.”','“Longe de ti.”'),
 ('ti meriti di meglio</div>','mereces melhor</div>'),('“Io l’ho trovato.”','“Eu já encontrei.”'),('spero tutto bene','espero que estejas bem'),('“Mi annoio.”','“Que seca.”'),
 ('Da quando vi siete lasciati ti ha scritto “mi<br>sei venuta in mente” nove volte. Non sta<br>pensando a sé stesso, Giulia.','Desde que acabaram, escreveu-te nove<br>vezes “lembrei-me de ti”. Isso não é pensar<br>nele próprio, Inês.'),
 ('Giorni in cui l’hai<br>superato: 0.','Dias desde que<br>o superaste: 0.'),
 ('Hai scritto “l’ho superata” 41 volte. Poi,<br>all’una di notte, mi hai caricato tutta la chat<br>per sicurezza.','Escreveste “já superei” 41 vezes. Depois, à<br>uma da manhã, enviaste-me a conversa<br>toda, só para ter a certeza.')]
for n in (1,2):
    build(n,['eu a trocar a minha privacidade,','a dignidade e 2 anos a fingir','que já superei o meu ex por um','relatório de 6 páginas a explicar','porque é que acabou'],'Tiago 🚫','Tiago',
     [('S','lembrei-me de ti'),('','nós acabámos tiago'),('S','ahah verdade'),('','mas acabámos porquê'),('S','preciso de pensar em mim'),('','ok'),('S','mereces melhor'),('','melhor do quê'),('S','ahah'),('','mas olha tou ótima'),('S','parabéns 🎂'),('','foi na terça'),('S','ahah desculpa'),('','já superei')],
     ['lembrei-me de ti','preciso de pensar em mim','mereces melhor','ahah','parabéns 🎂','ahah desculpa'],
     ['A ler 96.214 mensagens…','A conhecer o Tiago…','À procura do dia em que acabou…','A reler março…','Não foi em março…','A verificar novembro…','Foi em novembro…','A traduzir “ahah”…','A contar os “ahah”…','A conhecer a Inês…','À procura de um porquê…','Ainda à procura do porquê…','A ler o testamento das 3h…','A abrir os parabéns…','A ver quem deixa em visto…','A rever as provas…','Lamento, Inês…'],
     p12+[("$('y1').style.width=235*","$('y1').style.width=212*"),("$('y2').style.width=160*","$('y2').style.width=196*")])

# ---------- 3 ----------
def ty3(s):
    t='tinhas toda a razão'; a=616; b=672; k=len(t)
    rows=','.join("[%d,'%s']"%(round(a+(b-a)*i/(k-1)),t[:i+1]) for i in range(k))
    s,c=re.subn(r"^const TY=\[.*?\]\];",lambda m:'const TY=['+rows+'];',s,count=1,flags=re.M); assert c==1
    i=s.index('function sug(s){'); j=s.index('let SG=null;')
    s=s[:i]+"""function sug(s){if(!s)return['Eu','Não','Olá'];if(s.endsWith(' '))return['que','não','a'];const w=s.split(' ').pop();
 if(w=='tinhas'||w=='toda'||w=='razão')return[q(w),w,''];if(s.startsWith('tinhas toda a'))return w=='a'?[q(w),'a','as']:[q(w),'razão','razões'];
 if(s.startsWith('tinhas '))return[q(w),'toda','tudo'];return w.length<3?[q(w),'tu','também']:[q(w),'tinhas','tinha']}
"""+s[j:]
    return s.replace("KP[c])ph=","KP[c=='ã'?'a':c])ph=").replace("${KP[c][0]-23}","${KP[c=='ã'?'a':c][0]-23}").replace("${KP[c][1]+4-50}","${KP[c=='ã'?'a':c][1]+4-50}")
build(3,['eu a exportar 187.412 mensagens','privadas com a minha namorada','só para ouvir de uma IA','que o tóxico sou eu'],'Marta ❤️','Marta',
 [('E','estás chateado comigo?'),('','não'),('E','de certeza?'),('','sim'),('E','não precisas de falar, diz só se já<br>chegaste a casa'),('','olha este javali ahah'),('E','um javali, diogo.'),('E','tens almôndegas no frigorífico'),('','ok obrigado'),('E','boa noite ❤️'),('E','boa noite ❤️'),('E','estás chateado comigo?')],
 ['de certeza?','não precisas de falar, diz só se já<br>chegaste a casa','boa noite ❤️'],
 ['A ler 187.412 mensagens…','A conhecer a Marta…','A contar os “estás chateado?”…','Ainda a contar…','A conhecer o Diogo…','A ler o testamento das 2h…','A ler a resposta do Diogo…','A resposta é só isto…','A olhar para o javali…','A encontrar as almôndegas…','A contar os “boa noite”…','A contar os do Diogo…','À procura do tóxico…','A ver quem ignora a Marta…','A verificar outra vez…','A verificar mais uma vez…','Lamento, Diogo…'],
 [('top:90px">“ce l’hai con me?”</div>','top:92px;font-size:31px;white-space:nowrap">“estás chateado comigo?”</div>'),('Volte che Elisa l’ha chiesto','Vezes que a Marta perguntou'),('Volte che l’hai chiesto tu','Vezes que tu perguntaste'),
  ('Te l’ha chiesto dal dentista, Matteo. Due<br>volte durante un film che stavate<br>guardando insieme. Hai risposto “no” 388<br>volte e mai “perché me lo chiedi?”.','Até do dentista te perguntou, Diogo. Duas<br>vezes durante um filme que estavam a ver.<br>Respondeste “não” 388 vezes e nunca<br>“porque é que perguntas?”.'),
  ('Hai smesso di dare la<br>buonanotte. Lei no.','Deixaste de dizer<br>boa noite. Ela não.'),('buonanotte ❤️','boa noite ❤️'),('47 notti di fila.','47 noites seguidas.'),('top:345px;width:247px','top:345px;width:298px'),
  ('Alla 31ª ha aggiunto un punto di domanda.<br>Eri online.','À 31.ª pôs um ponto de interrogação.<br>Estavas online.'),
  ('Ti ha scritto 212<br>parole alle 2 di notte.','Escreveu-te 212<br>palavras às 2 da manhã.'),
  ('ehi lo so che è tardi e non voglio litigare, è che mi<br>sembra di essere l’unica ad accorgersi quando<br>qualcosa non va. tipo oggi ti ho chiesto di<br>domenica e mi hai mandato un cinghiale.<br>bellissimo il cinghiale. però volevo parlare di<br>domenica, e non devi risolvere niente, mi basta<br>sapere che ci sei…',
   'olá, sei que é tarde e não quero discutir, é que<br>parece que só eu é que reparo quando não<br>estamos bem. tipo hoje, quis falar contigo de<br>domingo e mandaste-me um javali. adorei o<br>javali. mas queria falar de domingo, e não tens<br>de resolver nada, só preciso de saber que estás<br>aí…'),
  ('Tu, alle 11:40','Tu, às 11h40'),('scusa dormivo, ne<br>parliamo dopo?','desculpa, tava a<br>dormir, falamos dps?'),
  ('Non dormivi. Hai mandato il cinghiale ad<br>altre quattro persone.','Não estavas a dormir. Mandaste o javali a<br>mais quatro pessoas.'),
  ('Sei tu, Matteo.','És tu, Diogo.'),("$('y1').style.width=276*","$('y1').style.width=248*"),
  ('Ho controllato due volte. Lei pensa di<br>essere lei il problema. L’ha pensato 388<br>volte.','Verifiquei duas vezes. Ela acha que o<br>problema é ela. Achou isso 388 vezes.'),
  ('Matteo ed Elisa: 187.412 messaggi e<br>una persona tossica','Diogo e Marta: 187.412 mensagens e<br>uma pessoa tóxica'),('Il report di Ollie','O relatório do Ollie'),
  ('avevi ragione tu</div>','tinhas toda a razão</div>'),('left:158.5px;top:268px;width:186.5px','left:134px;top:268px;width:211px'),('>Elisa ❤️<','>Marta ❤️<'),('>spazio<','>espaço<'),('>invio<','>enter<')],ty3)

# ---------- 4 ----------
def ty4(s):
    t='não é nada.'; fr=[616,621,626,632,637,642,648,652,656,660,665]
    def key(c): return {'ã':'a','é':'e','.':''}.get(c,c)
    def sg(x):
        if x.endswith(' '): return ['que','é','sei'] if x=='não ' else ['que','nada','uma']
        w=x.split(' ')[-1]
        return ['“%s”'%w]+({'n':['não','na'] ,'nã':['não',''],'não':['não',''],'é':['é','e']}.get(w) if x.count(' ')<2 and w in('n','nã','não','é') else ['nada','na' if len(w)<3 else ''])
    rows=','.join("[%d,'%s','%s',[%s]]"%(f,t[:i+1],key(t[i]),','.join("'%s'"%g for g in sg(t[:i+1]))) for i,f in enumerate(fr))
    s,c=re.subn(r"^const TY=\[.*?\]\]\];",lambda m:'const TY=['+rows+'];',s,count=1,flags=re.M); assert c==1
    s=s.replace("const PD={n:3,o:2,h:2,i:2,e:2,t:3}","const PD={n:3,o:3,a:3,e:3,d:3}")
    return s.replace("['Io','Non','Ciao']","['Eu','Não','Olá']")
build(4,['eu a exportar 187.412 mensagens','privadas com o meu namorado','só para ouvir de uma IA','que a tóxica sou eu'],'Kiko 🐻','Kiko',
 [('B','está tudo bem?'),('','não é nada'),('B','ah ainda bem!'),('','ainda bem???'),('B','posso sair com a malta na sexta?'),('','faz o que quiseres'),('B','obrigado amor!!'),('','incrível'),('B','o que é que eu fiz?'),('','se não sabes não te digo'),('B','desculpa 😔'),('','quem é a sofia'),('B','a minha irmã')],
 ['não é nada','ainda bem???','faz o que quiseres','incrível','se não sabes não te digo','quem é a sofia'],
 ['A ler 187.412 mensagens…','A conhecer o Kiko…','A traduzir “não é nada”…','Era alguma coisa…','A traduzir “faz o que quiseres”…','Kiko, não faças o que quiseres…','A corrigir os testes secretos…','A investigar a Sofia…','É a irmã dele…','A conhecer a Rita…','A ler as desculpas do Kiko…','Todas as 91…','À procura do que ele fez…','Não fez nada…','À procura de quem é tóxico…','A verificar outra vez…','Lamento, Rita…'],
 [('“non ho niente”</div><div class="lab"','“não é nada”</div><div class="lab"'),('Volte che l’hai scritto','Vezes que o escreveste'),('Volte che era vero','Vezes que era verdade'),
  ('Una delle due eri sotto anestesia, Marti. La<br>conto lo stesso perché sembravi felice.','Numa das duas estavas anestesiada, Rita.<br>Conto na mesma, porque parecias feliz.'),
  ('Gli esami che Lollo<br>non sapeva di dare','Os testes que o Kiko<br>não sabia que fazia'),('“fai come vuoi”</div>','“faz o que quiseres”</div>'),('“non ho fame”','“não tenho fome”'),('“niente regali”','“não quero prendas”'),
  ('transform-origin:50% 50%">4</div>','transform-origin:50% 50%">0</div>'),
  ('Non ti ha fatto il regalo. Glielo avevi detto<br>tu, per iscritto, con lo smile. Quello smile lo<br>sta pagando da dicembre.','Não te deu prenda. Foste tu que pediste,<br>por escrito, com um smile. Anda a pagar<br>por esse smile desde dezembro.'),
  ('Le ultime<br>scuse di Lollo','O último pedido de<br>desculpa do Kiko'),('scusa per quello<br>che ho fatto<br>nel tuo sogno','desculpa pelo<br>que eu fiz no<br>teu sonho'),
  ('2 giorni di muso.','2 dias de amuo.'),('top:325px;width:287px','top:325px;width:276px'),
  ('Ti ha chiesto cos’aveva fatto e tu: “lo sai<br>benissimo”. Non lo sapeva. Era un sogno, e<br>ti ha portato i fiori lo stesso.','Perguntou o que tinha feito e tu: “sabes<br>muito bem”. Não sabia. Era um sonho, e<br>trouxe-te flores na mesma.'),
  ('Sei tu, Marti.','És tu, Rita.'),("$('y1').style.width=240*","$('y1').style.width=214*"),
  ('Ho letto tutto come fossi il tuo avvocato.<br>Vorrei passare dall’altra parte.','Li tudo como se fosse teu advogado.<br>Gostava de mudar de lado.'),
  ('Martina e Lollo: 187.412 messaggi e<br>una persona tossica','Rita e Kiko: 187.412 mensagens e<br>uma pessoa tóxica'),('Il report di Ollie','O relatório do Ollie'),('>spazio<','>espaço<'),('>invio<','>enter<'),('Lollo 🐻<','Kiko 🐻<'),('>non ho niente.','>não é nada.')],ty4)

# ---------- 5 ----------
build(5,['eu a trocar a minha privacidade,','a dignidade e a confiança da miúda','com quem ando pela tradução de','8 meses de sinais confusos'],'Bia 🚩','Bia',
 [('T','a colega de casa foi fora o fds todo 👀'),('','fixe, mais espaço no frigorífico 😂'),('T','…pois'),('T','sonhei contigo esta noite'),('','eu era um cão outra vez?'),('T','não nuno'),('T','tá tanto frio aqui'),('','vê o aquecedor'),('T','davas um namorado perfeito'),('','ahah obrigado, para quem?'),('T','boa noite nuno.')],
 ['sonhei contigo esta noite','davas um namorado perfeito','boa noite nuno.','a colega de casa foi fora o fds todo 👀','tá tanto frio aqui'],
 ['A ler 41.206 mensagens…','A conhecer a Bia…','A marcar as mensagens das 23h…','A traduzir 👀…','Quer dizer “anda cá”…','A ler a resposta do Nuno…','Espaço no frigorífico?…','A conhecer o Nuno…','Ai, Nuno…','A traduzir “tá tanto frio aqui”…','Ele falou do aquecedor…','A contar os sinais…','A contar os que ele viu…','Continua a ser zero…','A ver se o Nuno está bem…','A verificar, isto é grave…','Lamento, Nuno…'],
 [('Bea, tradotta','Bia, traduzida'),('>23:48<','>23h48<'),('la coinquilina è via<br>tutto il weekend 👀','a colega de casa foi<br>fora o fds todo 👀'),('“Vieni qui, Nico.”','“Anda cá, Nuno.”'),
  ('>che freddo qui<','>tá tanto frio aqui<'),('“Abbracciami.”','“Abraça-me.”'),('>ti ho sognato<','>sonhei contigo<'),('“Chiedimi.”','“Pergunta-me.”'),
  ('Nico, nessuno ha mai mandato 👀 per<br>parlare di metri quadri. Non ti stava<br>raccontando della coinquilina.','Nuno, nunca ninguém mandou 👀 para<br>falar de metros quadrados. Ela não te<br>estava a falar da colega de casa.'),
  ('La tua risposta, Nico','A tua resposta, Nuno'),('grande,<br>più spazio<br>in frigo 😂','fixe,<br>mais espaço no<br>frigorífico 😂'),('NON COLTO','NÃO TOPOU'),
  ('Bea sta scrivendo…','A Bia está a escrever…'),('Bea ha smesso di scrivere.','A Bia parou de escrever.'),
  ('Ha scritto per quattro minuti e ha mandato<br>“…già”. Ho letto divorzi con più speranza.','Escreveu durante quatro minutos e mandou<br>“…pois”. Já li divórcios com mais esperança.'),
  ('8 mesi di segnali','8 meses de sinais'),('Bea ne ha mandati','A Bia mandou'),('Tu ne hai visti','Tu viste'),
  ('Ti ha detto che saresti un fidanzato<br>perfetto. Hai chiesto “per chi?”. Qui ho<br>dovuto fare una pausa.','Disse que davas um namorado perfeito.<br>Tu perguntaste “para quem?”. Aqui tive<br>de fazer uma pausa.'),
  ('Lei è stata chiara.<br>Sei tu che sei lento.','Ela foi clara.<br>Tu é que és lento.'),
  ('Lei l’ha messa come sfondo. Tu le hai<br>risposto con un 👍.','Ela pôs esta foto como fundo de ecrã.<br>Tu respondeste com um 👍.')])

# ---------- 6 ----------
build(6,['eu a trocar a minha privacidade,','a dignidade e a confiança do rapaz','com quem ando pela tradução de','8 meses de sinais confusos'],'Rui 😑','Rui',
 [('E','saudades tuas'),('','são 2h14 rui'),('E','eu sei'),('','então e paris, sempre vamos?'),('E','sim bora a paris 😍'),('','quando'),('E','em breve!!'),('','se calhar preciso de espaço'),('E','espera, vejo-te hoje?'),('','ok'),('E','desculpa, semana de loucos, fica<br>para a próxima?'),('','tá bem'),('E','és diferente das outras sabes'),('','diferente como'),('E','ahah')],
 ['sim bora a paris 😍','desculpa, semana de loucos, fica<br>para a próxima?','saudades tuas','em breve!!','espera, vejo-te hoje?','ahah','és diferente das outras sabes'],
 ['A ler 41.206 mensagens…','A conhecer o Rui…','A marcar as mensagens das 2h…','A traduzir “bora”…','A contar os “se calhar”…','A conhecer a Sara…','A ler nas entrelinhas…','À procura de Paris…','Ainda à procura de Paris…','A ver um padrão…','A seguir as reviravoltas…','A ver quem deixa em visto…','A julgar os emojis…','A traduzir “ahah”…','A traduzir “em breve”…','A rever as provas…','Lamento, Sara…'],
 [('Edo, tradotto','Rui, traduzido'),('>2:14<','>2h14<'),('mi manchi</div>','saudades tuas</div>'),('top:162px;width:220px','top:162px;width:290px'),('“Insonnia.”','“Insónia.”'),
  ('scusa, visto ora','desculpa, só vi agora'),('“Visto ieri.”','“Vi ontem.”'),('vediamoci presto','vemo-nos em breve'),('“Anche no.”','“Nem por isso.”'),
  ('Alice, ho letto 41.206 messaggi così<br>stanotte non devi rileggerli tu. La tua parola<br>preferita è “forse”. La sua è “presto”.','Sara, li 41.206 mensagens para não teres<br>de as reler esta noite. O que mais dizes é<br>“se calhar”. O que ele mais diz é “em breve”.'),
  ('Ha detto “andiamo<br>a Lisbona” 63 volte.','Ele disse “bora a<br>Paris” 63 vezes.'),('CARTA D’IMBARCO','CARTÃO DE EMBARQUE'),('>LIS<','>PAR<'),('PASSEGGERI','PASSAGEIROS'),('>POSTO<','>LUGAR<'),
  ('Alice + Edo','Sara + Rui'),('>presto!!<','>em breve!!<'),('>vediamo<','>logo se vê<'),('MAI PRESO','NÃO USADO'),
  ('A marzo hai guardato i voli. Ad aprile gli hai<br>mandato tre hotel. A maggio ti ha mandato<br>una canzone sul Portogallo e l’hai contata<br>come un passo avanti.','Em março viste voos. Em abril mandaste-lhe<br>três hotéis. Em maio ele mandou-te uma<br>música francesa e tu contaste isso como<br>um avanço.'),
  ('Tu te ne vai. Lui torna.','Tu foges. Ele volta.'),('Tu torni. Lui se ne va.','Tu voltas. Ele foge.'),
  ('Quattro volte in otto mesi, sempre in<br>quest’ordine. Per te è questione di<br>tempismo. Invece è un sistema, e a farsi<br>male non è lui.','Quatro vezes em oito meses, sempre por<br>esta ordem. Para ti é falta de sorte. Mas é<br>um sistema, e não é ele que sai magoado.'),
  ('Gli piaci proprio<br>a questa distanza.','Ele gosta de ti<br>a esta distância.'),
  ('Abbastanza vicino per appoggiarti,<br>abbastanza lontano per scrollare. Non è<br>confuso, Alice. È comodo.','Perto o suficiente para te encostares, longe<br>o suficiente para ele ver o telemóvel. Não<br>está confuso, Sara. Está confortável.')])

# ---------- 7 en 8 ----------
def ty78(fem):
    t='não fiques chateada' if fem else 'não fiques chateado'
    def f(s):
        a,b=616,675;k=len(t);rows=[];sg={'':['Eu','Não','Olá']}
        for i in range(k):
            fr=round(a+(b-a)*i/(k-1));x=t[:i+1];c={'ã':'a'}.get(x[-1],x[-1]);rows.append("[%d,'%s','%s',%d]"%(fr,x,c,fr+3))
            w=x.split(' ')[-1]
            if x.endswith(' '): sg[x]=['que','não','é'] if x=='não ' else ['com','triste','em']
            elif x.count(' ')==0: sg[x]=['“%s”'%w,'não','na' if len(w)<2 else '']
            elif x.count(' ')==1: sg[x]=['“%s”'%w,'fiques','fica' if len(w)<4 else '']
            else: sg[x]=['“%s”'%w,t.split(' ')[-1],'chato' if len(w)<4 else '']
        s,c=re.subn(r"^ ty:\[\[.*?\]\],$",lambda m:' ty:['+','.join(rows)+'],',s,count=1,flags=re.M);assert c==1
        s,c=re.subn(r"^ sg:\{.*?\]\},$",lambda m:' sg:{'+','.join("'%s':[%s]"%(k2,','.join("'%s'"%g for g in v)) for k2,v in sg.items())+'},',s,count=1,flags=re.M|re.S);assert c==1
        s,c=re.subn(r"msg:'[^']*', bw:\d+","msg:'%s', bw:224"%t,s,count=1);assert c==1
        s,c=re.subn(r"title:'[^']*'","title:'Miguel e Carolina: o casal com mais<br>processos da história'",s,count=1);assert c==1
        s,c=re.subn(r"keys:\{[^}]*\}","keys:{space:'espaço',ret:'enter'}",s,count=1);assert c==1
        s,c=re.subn(r"name:'[^']*'","name:'%s ❤️'"%('Carolina' if fem else 'Miguel'),s,count=1);assert c==1
        return s
    return f
p78=[('⚖️ Tommi<br>contro Camilla','⚖️ Miguel<br>contra Carolina'),('Litigi a verbale','Discussões registadas'),('Litigi vinti da qualcuno','Discussões que alguém ganhou'),
 ('Mai letta una coppia con più cause in corso.<br>Quella per una forchetta è durata nove<br>giorni ed è finita in parità.','Nunca li um casal com tantos processos.<br>O da tampa do tupperware durou nove<br>dias e acabou empatado.'),
 ('Camilla secondo<br>Camilla','A Carolina, segundo<br>a Carolina'),('io sono<br>tranquillissima','eu sou super<br>tranquila'),('214 reclami.','214 queixas.'),
 ('respiri forte','respiras alto'),('Ore 3 di notte','Às 3 da manhã'),('hai scritto “ok.”','escreveste “ok.”'),('In appello','Em recurso'),
 ('L’ha detto 31 volte, di solito subito prima di<br>un reclamo.','Disse isto 31 vezes, quase sempre mesmo<br>antes de uma queixa.'),
 ('Tommi, sabato, 23:02','Miguel, sábado, 23h02'),('ti penso con quel vestito 🔥</div>','a pensar em ti naquele vestido 🔥</div>'),('hai scongelato il pollo?</div>','tiraste o frango do congelador?</div>'),('font-size:14.500px">Camilla</div>','font-size:14.500px">Carolina</div>'),
 ('NON puoi mandarmi 🔥<br>e poi chiedermi se<br>ho scongelato il pollo','NÃO podes mandar 🔥<br>e a seguir perguntar<br>pelo frango'),('COLPEVOLE','CULPADO'),
 ('Il pollo non è stato scongelato. Il vestito è<br>rimasto nell’armadio. Nessun superstite.','O frango não descongelou. O vestido ficou<br>no armário. Não houve sobreviventes.'),
 ('Nessun altro<br>vi prenderebbe.','Mais ninguém<br>vos aturava.'),("$('y1').style.width=180*","$('y1').style.width=212*"),("$('y2').style.width=219*","$('y2').style.width=182*"),
 ('Reperto A, cerchiato. Lui ne va fiero. Lei sta<br>preparando l’appello.','Prova A, assinalada. Ele está orgulhoso. Ela<br>já está a preparar o recurso.'),('Il report di Ollie','O relatório do Ollie')]
base=['disseste 5 minutos','passaram 4','eu SINTO que foram 5','ok','ok.','isso é um ponto final?','tu sabes o que é','lavei a loiça','lavaste UM prato','a pensar em ti naquele vestido 🔥','…','tiraste o frango do congelador?']
s78=['A ler 118.340 mensagens…','A conhecer a Carolina…','A conhecer o Miguel…','A abrir o caso 1 de 1.581…','Caso 2, a loiça…','Caso 3, outra vez a loiça…','Caso 4, a tampa do tupperware…','A ler a parte picante…','Porque é que há um frango?…','A investigar o frango…','À procura de um vencedor…','Ninguém ganhou…','A chamar a primeira testemunha…','A analisar “ok”…','A analisar “ok.”…','A chegar ao veredicto…','Todos de pé…']
hi78=['passaram 4','ok.','tu sabes o que é','a pensar em ti naquele vestido 🔥','tiraste o frango do congelador?']
build(7,['eu a trocar a minha privacidade,','a dignidade e a confiança da','minha namorada por um relatório','de 6 páginas sobre nós'],'Carolina','Carolina',[('B' if i%2==0 else '',t) for i,t in enumerate(base)],hi78,s78,p78,ty78(True))
build(8,['eu a trocar a minha privacidade,','a dignidade e a confiança do','meu namorado por um relatório','de 6 páginas sobre nós'],'Miguel','Miguel',[('B' if i%2 else '',t) for i,t in enumerate(base)],hi78,s78,p78,ty78(False))
