# Zet de 8 ES-video's (Brandons Latijns-Amerikaanse Spaans) om naar Spaans uit Spanje. python3 bouw_spanje.py
import os,re,shutil,glob
L=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
G=[('10:14 p. m.','22:14'),('.toLocaleString(\'en-US\')',".toLocaleString('de-DE')")]
V={}
V[1]=V[2]=[
('fingiendo<br>que ya lo superé<br>','fingiendo<br>que ya lo he superado<br>'),
("['A','vi esto y pensé en ti']","['A','esto me ha recordado a ti']"),("HI=['necesito trabajar en mí','vi esto y pensé en ti'","HI=['necesito trabajar en mí','esto me ha recordado a ti'"),
('andrés terminamos','andrés, lo dejamos'),('jaja perdón','jaja perdona'),("'ya te superé'","'ya te he superado'"),
('Acabó el<br>Día de Muertos, cuando empezó a<br>contestarte solo “jaja”. Se le olvidó avisarte.','Acabó en<br>Todos los Santos, cuando empezó a<br>contestarte solo “jaja”. Se le olvidó avisarte.'),
('te mandó nueve veces<br>“vi esto y pensé en ti”. No trabaja en sí<br>mismo, Lucía.','te ha mandado nueve<br>veces “esto me ha recordado a ti”. No<br>trabaja en sí mismo, Lucía.'),
('“ya lo superé” 41 veces','“ya lo he superado” 41<br>veces'),('41<br>veces. Luego<br>me mandaste el chat a la una de la<br>mañana, para estar segura.','41<br>veces. Luego me mandaste el chat a la<br>una de la mañana, para estar segura.'),
('96,214','96.214'),('Perdón, Lucía','Perdona, Lucía')]
V[3]=[('187,412','187.412'),("'¿te hice algo?'","'¿te he hecho algo?'"),('“¿te hice algo?”','“¿te he hecho algo?”'),
('dime que<br>llegaste bien','dime que<br>has llegado bien'),("'te dejé comida en la puerta'","'te he dejado comida en la puerta'"),
('a las 2 a. m.','a las 2:00'),('Tú, 11:40 a. m.','Tú, 11:40'),('perdón, me dormí. ¿luego?','perdona, me dormí. ¿luego?'),
('no quiero pelear','no quiero discutir'),('hoy te pregunté por el domingo y','hoy te he preguntado por el domingo y'),('me mandaste un mapache. me encantó el','me has mandado un mapache. me encanta el'),
('Lo revisé dos veces','Lo he revisado dos veces'),('Lo creyó 388 veces','Lo ha creído 388 veces'),('Perdón, Diego','Perdona, Diego')]
V[4]=[('187,412','187.412'),("'¿qué hice?'","'¿qué he hecho?'"),("'perdón 😔'","'perdona 😔'"),('No te dio regalo.','No te hizo regalo.'),
('perdón por lo que<br>hice en tu sueño','perdona por lo que<br>hice en tu sueño'),('2 días de ley del hielo.','2 días sin hablarle.'),
('Preguntó qué hizo. Le dijiste “tú sabrás”. No<br>sabía. Era un sueño, y aun así te llevó<br>flores.','Preguntó qué había hecho. “Tú sabrás”, le<br>dijiste. No lo sabía. Era un sueño, y aun así<br>te llevó flores.'),
('Buscando qué hizo…','Buscando qué había hecho…'),('No fue él…','No había sido él…'),('Leyendo los perdones de Nico…','Leyendo las disculpas de Nico…'),('Los 91…','Las 91…'),('Perdón, Elena','Perdona, Elena')]
V[5]=[('41,206','41.206'),("'soñé contigo'","'he soñado contigo'"),('>soñé contigo<','>he soñado contigo<'),('11:48 p. m.','23:48'),('Perdón, Iván','Perdona, Iván')]
V[6]=[('41,206','41.206'),('perdón, no lo vi','perdona, no lo vi'),('>hay que vernos<','>a ver si nos vemos<'),('“No hay que”','“No nos vemos”'),('2:14 a. m.','2:14'),
('que él mira su teléfono. No está','que él mira el móvil. No está'),('Perdón, Sara','Perdona, Sara')]
V[7]=V[8]=[('118,340','118.340'),('1,581','1.581'),('pasaron 4','han pasado 4'),('yo SENTÍ 5','yo he SENTIDO 5'),('lavé los platos','he fregado los platos'),('lavaste UN plato','has fregado UN plato'),
('¿sacaste el pollo del congelador?','¿has sacado el pollo del congelador?'),('que leí en mi<br>vida','que he leído en mi<br>vida'),('A las 3 a. m.','A las 3:00'),('11:02 p. m.','23:02'),('10:14 p. m.','22:14'),
('Laura prepara la apelación.','Laura prepara el recurso.'),('Lo dijo 31 veces','Lo ha dicho 31 veces')]

# maatwerk na controle op stilbeelden
for n in (1,2): V[n]+=[('<u>NOV</u><s>2</s>','<u>NOV</u><s>1</s>')]
V[3]+=[('estamos bien. hoy te he preguntado por el domingo y<br>me has mandado un mapache. me encanta el<br>mapache. pero yo quería hablar del domingo, y<br>no tienes','estamos bien. hoy te he preguntado por el<br>domingo y me has mandado un mapache. me<br>encanta el mapache. pero yo quería hablar del<br>domingo, y no tienes'),
('que arreglar nada, solo quiero saber<br>que estás conmigo en esto…','que arreglar nada, solo<br>quiero saber que estás conmigo en esto…'),
('left:43px;top:362px;width:293px','left:36px;top:362px;width:300px'),('Lo he revisado dos veces, porque ella me lo pidió.<br>Cree que es ella. Lo ha creído 388 veces.','Lo he revisado dos veces, porque ella me lo<br>pidió. Cree que es ella. Lo ha creído<br>388 veces.')]
V[4]+=[('top:283px;width:262px','top:283px;width:206px')]
V[5]+=[('style="left:138px;top:378px">“Preg','style="left:171px;top:378px">“Preg')]
V[6]+=[('style="left:200px;top:388px">“No nos','style="left:186px;top:388px">“No nos'),('top:340px">“Lo vi”','top:340px">“Lo vi”')]
for n in (7,8): V[n]+=[('más juicios que he leído en mi<br>vida. Una pelea por un tenedor duró nueve<br>días y acabó en empate.','más juicios que he leído en<br>mi vida. Una pelea por un tenedor duró<br>nueve días y acabó en empate.'),('casi siempre justo antes<br>de quejarse de algo.','casi siempre justo<br>antes de quejarse de algo.')]
V[7]+=[('Todos de pie…','Todos en pie…')]
for n in (3,4,7,8): V[n]+=[('color:#111">10:14<','color:#111">22:14<')]

# onafhankelijke taalcontrole 26-12
V[1]=V[1]+[("andrés, lo dejamos","andrés, lo hemos dejado"),('Leyendo los borradores de las 3…','Leyendo los mensajes de las 3…')];V[2]=list(V[1])
V[4]+=[('No te hizo regalo.','No te regaló nada.'),('Lo leí todo como tu abogado.','Lo he leído todo como tu abogado.'),('tu abogado. Me gustaría<br>cambiar de bando.','tu abogado. Me<br>gustaría cambiar de bando.')]
V[5]+=[('salir a tomar aire.','salir a tomar el aire.'),('Escribió cuatro minutos y mandó','Tardó cuatro minutos y mandó')]
V[6]+=[('Siguiendo la telenovela…','Siguiendo el culebrón…'),('Sara, leí los 41.206 mensajes para que hoy<br>no los leas otra vez. Tu palabra favorita es<br>“quizá”.','Sara, he leído los 41.206 mensajes para que<br>hoy no los leas otra vez. Tu palabra favorita<br>es “quizá”.'),('NUNCA FUE','CANCELADO'),('eres diferente ¿sabes?','eres distinta ¿sabes?'),('¿diferente cómo?','¿distinta cómo?')]
V[7]+=[('Entrevistando a la esponja…','Entrevistando al estropajo…'),('No quedó nadie vivo.','No hubo supervivientes.')]
for n in range(1,9):
    s=glob.glob(f'{L}/ES/ES_{n}_*/src')[0];nm=s.split('/')[-2];d=f'{L}/ES-Spanje/{nm}/src'
    os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copytree(s,d,dirs_exist_ok=True)
    for x in glob.glob(d+'/*.py.txt'):os.remove(x)
    t=open(d+'/ad.html',encoding='utf-8').read().replace('\u00a0',' ').replace('&nbsp;',' ')
    for a,b in V[n]+G:
        if a not in t: a!='10:14 p. m.' and print('MIST',n,a[:60]);continue
        t=t.replace(a,b)
    extra=f'{L}/ES-Spanje/tools/maten_{n}.py'
    if os.path.exists(extra): ns={'t':t};exec(open(extra).read(),ns);t=ns['t']
    open(d+'/ad.html','w',encoding='utf-8').write(t)
