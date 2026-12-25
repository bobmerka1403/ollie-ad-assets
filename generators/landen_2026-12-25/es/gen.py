# Spaanstalige markt (ES), 25-12-2026: drie statics omgebouwd naar What Ollie Thinks.
# Draaien: python3 generators/landen_2026-12-25/es/gen.py
# Schrijft jpg's van 1080x1350 en de contactbladen naar landen/2026-12-25/ES/.
import html, os, re, base64, io
from playwright.sync_api import sync_playwright
from PIL import Image

E = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
OUT = os.path.join(ROOT, 'landen', '2026-12-25', 'ES')
os.makedirs(OUT, exist_ok=True)


def b64(name):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(HERE, 'img', name), 'rb').read()).decode()


def mk(t):
    """Escape en zet ==tekst== om naar een gele markering."""
    return re.sub(r'==(.+?)==', r'<mark>\1</mark>', E(t))


BASE = """*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Inter','Noto Color Emoji',sans-serif}
.ol{position:relative;display:inline-block;width:52px;height:52px;border-radius:50%;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.25);flex:none}
.ol:before,.ol:after{content:'';position:absolute;top:32%;width:13%;height:30%;border-radius:50%;background:#17181C}
.ol:before{left:31%}.ol:after{right:31%}
.ol i{position:absolute;top:60%;width:17%;height:11%;border-radius:50%;background:#FFB3C7}
.ol i:first-child{left:13%}.ol i:last-child{right:13%}
mark{background:#FFE14D;color:#17181C;padding:1px 6px;border-radius:5px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
"""
OL = '<span class="ol"><i></i><i></i></span>'


def doc(css, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}</body></html>'


# ---------------------------------------------------------------- omslag met foto
def cover(photo, lines, foot, pos='top'):
    css = f"""body{{background:#000 url({b64(photo)}) center/cover;position:relative;color:#fff}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.78) 0%,rgba(0,0,0,.45) 34%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 80%,rgba(0,0,0,.7) 100%)}}
h1{{position:absolute;left:60px;right:60px;top:70px;text-align:center;font-family:'Inter Display','Inter',sans-serif;font-weight:900;font-size:78px;line-height:1.08;letter-spacing:-.01em;text-transform:uppercase;transform:scaleX(.9);text-shadow:0 3px 18px rgba(0,0,0,.7)}}
h1 b{{color:#4DA3FF;font-weight:900}}
.ft{{position:absolute;left:0;right:0;bottom:48px;text-align:center;font-size:32px;font-weight:600;opacity:.92;text-shadow:0 2px 10px rgba(0,0,0,.8)}}"""
    h = '<br>'.join(f'<b>{E(t[1:])}</b>' if t.startswith('*') else E(t) for t in lines)
    return doc(css, f'<div class="sh"></div><h1>{h}</h1><div class="ft">{E(foot)}</div>')


# ---------------------------------------------------------------- lichte chat (ad 1)
LIGHT = """body{background:#EFE7DD;position:relative}
.top{height:150px;background:#F7F7F7;border-bottom:2px solid #E2E2E2;display:flex;align-items:center;padding:0 34px;gap:24px}
.back{width:28px;height:28px;border-left:6px solid #007AFF;border-bottom:6px solid #007AFF;transform:rotate(45deg);margin:0 8px 0 12px}
.av{width:96px;height:96px;border-radius:50%;background:linear-gradient(#A8B4BC,#7C8A93);color:#fff;font-size:44px;font-weight:600;display:grid;place-items:center}
.nm{color:#111;font-size:40px;font-weight:600;line-height:1.15}.nm small{display:block;color:#6B7780;font-size:28px;font-weight:400;margin-top:2px}
.th{position:absolute;left:0;right:0;top:150px;bottom:136px;padding:0 34px;display:flex;flex-direction:column;justify-content:flex-end;gap:12px}
.day{align-self:center;background:#fff;color:#5F6B73;font-size:28px;padding:8px 24px;border-radius:14px;margin-bottom:6px;box-shadow:0 1px 2px rgba(0,0,0,.12)}
.b{font-size:40px;line-height:1.26;padding:16px 24px 14px;border-radius:22px;max-width:800px;color:#111;box-shadow:0 1px 2px rgba(0,0,0,.14)}
.b i{font-style:normal;color:#6B7780;font-size:28px;margin-left:18px;float:right;margin-top:12px}
.me{align-self:flex-end;background:#D9FDD3;border-top-right-radius:6px}
.me i:after{content:" ✓✓";color:#34B7F1;letter-spacing:-6px}
.th_{align-self:flex-start;background:#fff;border-top-left-radius:6px}
.gap{height:8px;flex:none}
.fw{align-self:flex-end;width:880px;background:#D9FDD3;border-radius:22px;border-top-right-radius:6px;padding:12px;box-shadow:0 1px 2px rgba(0,0,0,.14)}
.fw .lab{color:#5F6B73;font-size:28px;font-style:italic;padding:2px 8px 10px}
.fw .in{background:#111316;color:#fff;border-radius:14px;padding:26px 30px 28px}
.fw .hd{display:flex;align-items:center;gap:14px;font-size:28px;font-weight:700;color:#C9CDD2;margin-bottom:16px;letter-spacing:.01em}
.fw .hd .ol{width:40px;height:40px}
.fw p{font-size:36px;line-height:1.36;font-weight:500}
.fw p+p{margin-top:14px}
.fw .t{text-align:right;color:#5F6B73;font-size:28px;padding:8px 8px 0}
.fw .t:after{content:" ✓✓";color:#34B7F1;letter-spacing:-6px}
.inp{position:absolute;left:24px;right:24px;bottom:26px;display:flex;gap:18px;align-items:center}
.inp div{flex:1;height:88px;border-radius:46px;background:#fff;color:#8A949B;font-size:36px;display:flex;align-items:center;padding-left:40px}
.inp span{width:88px;height:88px;border-radius:50%;background:#00A884;display:block}
"""


def light(name, initial, sub, rows):
    h = ''
    for r in rows:
        k = r[0]
        if k in ('me', 'them'):
            h += f'<div class="b {"me" if k == "me" else "th_"}">{E(r[1])}<i>{r[2]}</i></div>'
        elif k == 'gap':
            h += '<div class="gap"></div>'
        elif k == 'day':
            h += f'<div class="day">{E(r[1])}</div>'
        elif k == 'fw':
            ps = ''.join(f'<p>{mk(p)}</p>' for p in r[1])
            h += f'<div class="fw"><div class="lab">↪ Reenviado</div><div class="in"><div class="hd">{OL}<span>Informe de Ollie</span></div>{ps}</div><div class="t">{r[2]}</div></div>'
    top = f'<div class="top"><div class="back"></div><div class="av">{E(initial)}</div><div class="nm">{E(name)}<small>{E(sub)}</small></div></div>'
    return doc(LIGHT, top + f'<div class="th">{h}</div><div class="inp"><div>Mensaje</div><span></span></div>')


# ---------------------------------------------------------------- labelkaart (ad 1, slot)
def labels(head, tags, foot):
    css = """body{background:#000;color:#fff;padding:110px 50px 0;text-align:center}
h1{font-family:'Inter Display','Inter',sans-serif;font-weight:900;font-size:84px;line-height:1.06;letter-spacing:-.015em}
h1 b{color:#4DA3FF}
.tg{margin-top:90px;display:flex;flex-wrap:wrap;justify-content:center;gap:40px 24px}
.tg span{font-size:50px;font-weight:700;padding:20px 34px;border-radius:16px;display:inline-block}
.w{background:#fff;color:#000}.bl{background:#2D8CFF;color:#fff}.g{background:#2A2D33;color:#fff}
.ft{position:absolute;left:0;right:0;bottom:70px;display:flex;justify-content:center;align-items:center;gap:16px;font-size:38px;font-weight:800}"""
    rot = [-4, 3, -2, 5, -5, 2, 4, -3, 3, -4, 2, -2]
    t = ''.join(f'<span class="{c}" style="transform:rotate({rot[i % 12]}deg)">{E(x)}</span>' for i, (x, c) in enumerate(tags))
    return doc(css, f'<h1>{head}</h1><div class="tg">{t}</div><div class="ft">{OL}<span>{E(foot)}</span></div>')


# ---------------------------------------------------------------- meme-kaart: bijschrift + donkere schermafbeelding (ad 2)
MEME = """body{background:#fff;padding:54px 44px 54px;display:flex;flex-direction:column;justify-content:center}
.cp{font-size:54px;line-height:1.22;color:#111;font-weight:500;margin-bottom:38px;padding:0 6px}
.sc{background:#0B141A;border-radius:34px;overflow:hidden;flex:none}
.top{height:128px;background:#1F2C34;display:flex;align-items:center;padding:0 30px;gap:22px}
.back{width:24px;height:24px;border-left:5px solid #E9EDEF;border-bottom:5px solid #E9EDEF;transform:rotate(45deg);margin:0 6px 0 10px}
.av{width:80px;height:80px;border-radius:50%;background:linear-gradient(#8696A0,#5D6B74);color:#fff;font-size:38px;font-weight:600;display:grid;place-items:center}
.nm{color:#E9EDEF;font-size:38px;font-weight:600}

.th{padding:34px 30px 44px;display:flex;flex-direction:column;gap:16px}
.day{align-self:center;background:#1D2A32;color:#9AA7AF;font-size:28px;padding:8px 24px;border-radius:14px;margin-bottom:8px}
.b{font-size:52px;line-height:1.24;padding:20px 28px 18px;border-radius:26px;max-width:840px;color:#E9EDEF}
.b i{font-style:normal;color:#9AA7AF;font-size:30px;margin-left:20px;float:right;margin-top:22px}
.me{align-self:flex-end;background:#005C4B;border-top-right-radius:6px}.me i{color:#A9CEC5}
.me i:after{content:" ✓✓";color:#53BDEB;letter-spacing:-6px}
.th_{align-self:flex-start;background:#202C33;border-top-left-radius:6px}
.q{background:#17212799;border-left:8px solid #25D366;border-radius:10px;padding:14px 20px;margin-bottom:12px;font-size:36px;line-height:1.3;color:#B9C3C9}
.q b{display:block;color:#25D366;font-weight:600}
.gap{height:14px;flex:none}
.shot{align-self:flex-end;width:760px;background:#005C4B;border-radius:22px;border-top-right-radius:6px;padding:12px}
.shot .lab{color:#A9CEC5;font-size:28px;font-style:italic;padding:2px 6px 10px}
.shot .in{background:#111316;border-radius:14px;padding:30px 30px 34px;color:#fff}
.shot .hd{display:flex;align-items:center;gap:14px;font-size:30px;font-weight:700;color:#C9CDD2;margin-bottom:18px}
.shot .hd .ol{width:44px;height:44px}
.shot h4{font-family:'Lora',serif;font-weight:600;font-size:54px;line-height:1.16}
.shot .t{text-align:right;color:#A9CEC5;font-size:28px;padding:8px 6px 0}
.shot .t:after{content:" ✓✓";color:#53BDEB;letter-spacing:-6px}
.rp{background:#F7F2E8;border-radius:34px;padding:44px 50px 0;flex:1;margin-bottom:0;position:relative;overflow:hidden;color:#1b1b1b}
.rp .hd{display:flex;align-items:center;gap:20px;margin-bottom:26px}
.rp .hd .ol{width:76px;height:76px;box-shadow:0 2px 10px rgba(0,0,0,.18)}
.rp .hd div{font-size:36px;font-weight:700;line-height:1.2}.rp .hd small{display:block;font-size:28px;font-weight:400;color:#77706A}
.rp h2{font-family:'Lora',serif;font-weight:600;font-size:62px;line-height:1.1;margin-bottom:24px}
.rp p{font-size:38px;line-height:1.36;margin-bottom:20px}
.rp .fade{position:absolute;left:0;right:0;bottom:0;height:90px;background:linear-gradient(rgba(247,242,232,0),#F7F2E8)}
"""


def meme(caption, name, initial, rows, day=None):
    h = f'<div class="day">{E(day)}</div>' if day else ''
    for r in rows:
        k = r[0]
        if k in ('me', 'them'):
            h += f'<div class="b {"me" if k == "me" else "th_"}">{E(r[1])}<i>{r[2]}</i></div>'
        elif k == 'q':  # zij reageert op zijn status
            h += f'<div class="b th_"><div class="q"><b>{E(r[1])}</b>{E(r[2])}</div>{E(r[3])}<i>{r[4]}</i></div>'
        elif k == 'gap':
            h += '<div class="gap"></div>'
        elif k == 'shot':
            h += f'<div class="shot"><div class="lab">↪ Reenviado</div><div class="in"><div class="hd">{OL}<span>Informe de Ollie</span></div><h4>{E(r[1])}</h4></div><div class="t">{r[2]}</div></div>'
    top = f'<div class="top"><div class="back"></div><div class="av">{E(initial)}</div><div class="nm">{E(name)}</div></div>'
    return doc(MEME, f'<div class="cp">{E(caption)}</div><div class="sc">{top}<div class="th">{h}</div></div>')


def report(caption, sub, title, paras):
    ps = ''.join(f'<p>{mk(p)}</p>' for p in paras)
    return doc(MEME, f'<div class="cp">{E(caption)}</div><div class="rp"><div class="hd">{OL}<div>Ollie<small>{E(sub)}</small></div></div><h2>{E(title)}</h2>{ps}</div>')


# ---------------------------------------------------------------- brief (ad 3)
def letter(head, circled, paras, sign, sub):
    css = """body{background:#fff;color:#111;padding:56px 76px 0}
h1{font-size:54px;line-height:1.42;font-weight:800;letter-spacing:-.015em;margin-bottom:30px}
.c{position:relative;display:inline-block;white-space:nowrap}
.c{margin-left:30px}.c svg{position:absolute;left:-46px;top:-14px;width:calc(100% + 92px);height:calc(100% + 34px);overflow:visible}
p{font-size:31px;line-height:1.34;margin-bottom:17px}
p b{font-weight:800}
.s{margin-top:26px;font-size:34px;font-weight:800}
.s small{display:block;font-size:29px;font-weight:400;color:#7A7F86;margin-top:6px}"""
    svg = '<svg viewBox="0 0 400 100" preserveAspectRatio="none"><path d="M14,56 C4,22 96,6 204,5 C316,4 396,20 392,52 C388,86 300,97 196,96 C92,95 10,88 12,50 C13,30 60,14 120,10" fill="none" stroke="#E5322D" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
    ps = ''.join(f'<p>{re.sub(r"==(.+?)==", r"<b>\1</b>", E(p))}</p>' for p in paras)
    return doc(css, f'<h1>{E(head)} <span class="c">{E(circled)}{svg}</span></h1>{ps}<div class="s">{E(sign)}<small>{E(sub)}</small></div>')


# ================================================================ TEKSTEN
S = ('Sergio', 'S', 'en línea')
AD1 = [
    cover('foto1_azotea.jpg', ['Mi ex me contestó', 'en 6 minutos.', '*Subí todo el chat', '*para saber si aún', 'siente algo por mí'], 'desliza para ver más →'),
    light(*S, [
        ('day', 'Hoy'),
        ('me', 'le escribí a Vale por su cumple', '23:08'),
        ('me', 'contestó en 6 minutos 👀', '23:08'),
        ('them', 'ay no, Andrés', '23:09'),
        ('me', 'espera. subí el chat entero a Ollie para saber si todavía siente algo. mira:', '23:10'),
        ('fw', ['Leí los 31.800 mensajes: los dos años y medio que estuvieron juntos y los cinco de esta semana. Sí, Valeria siente algo por ti. ==Solo que no es lo que tú esperas.=='], '23:11'),
        ('them', 'uf', '23:11'),
    ]),
    light(*S, [
        ('them', 'a ver, sigue', '23:12'),
        ('gap',),
        ('fw', ['Vuelve un año atrás. Te mandaba once mensajes seguidos, audios de tres minutos y un apodo tan cursi que no pienso repetirlo. Era ruidosa, desordenada y estaba en cada rincón de tu teléfono.',
                'Ahora lee su respuesta: «ay, gracias, qué detalle. espero que estés súper bien». ==Frases completas, ningún apodo, nada a lo que puedas contestar.=='], '23:13'),
        ('gap',),
        ('them', 'ni un emoji te puso', '23:14'),
    ]),
    light(*S, [
        ('me', 'yo pensé: bueno, pero fue un mensaje bonito', '23:15'),
        ('gap',),
        ('them', 'lo fue, no?', '23:15'),
        ('gap',),
        ('me', 'pues eso es justo lo malo', '23:16'),
        ('fw', ['Fue un mensaje precioso. Ese es el problema. Quien todavía te quiere no escribe tan correcto: contesta demasiado rápido, demasiado seco o raro.',
                '==Así se ve un final: con buenos modales.=='], '23:16'),
        ('gap',),
        ('them', 'auch', '23:17'),
    ]),
    light(*S, [
        ('me', 'pero si el que pedía espacio era yo', '23:18'),
        ('gap',),
        ('them', 'eso es lo que cuentas siempre', '23:18'),
        ('gap',),
        ('me', 'ya. mira', '23:19'),
        ('fw', ['Esa es la historia que tú cuentas. El chat dice lo contrario: le pediste que no te llenara el teléfono de mensajes y después, cada noche que ella estuvo de viaje, querías tu llamada de buenas noches.',
                '==No eras el distante. Estabas rendido, disfrazado de hombre ocupado.=='], '23:19'),
        ('gap',),
        ('them', 'te leyó entero', '23:20'),
    ]),
    light(*S, [
        ('me', 'es que ella nunca dijo que estuviéramos tan mal', '23:22'),
        ('gap',),
        ('them', 'seguro?', '23:22'),
        ('gap',),
        ('fw', ['Sí lo dijo. Una madrugada, a las 2:07, te mandó un mensaje largo: «no puedo ser la única que lo diga».',
                'Tú respondiste al día siguiente, casi a la una de la tarde: «perdón, semana de locos, ¿te llamo esta noche?». ==Esa noche no llamaste.=='], '23:23'),
        ('gap',),
        ('them', 'Andrés…', '23:24'),
    ]),
    light(*S, [
        ('me', 'o sea que ya se fue', '23:26'),
        ('gap',),
        ('fw', ['Ella hizo lo que tú nunca hiciste: decir en voz alta que dolía y después hacer el trabajo de irse. Tú seguiste ocupado, con la puerta entreabierta.',
                'No la estás esperando. ==Te convertiste en su museo: abres todos los días y el único que entra eres tú.=='], '23:27'),
        ('gap',),
        ('them', 'un museo 💀', '23:28'),
    ]),
    light(*S, [
        ('me', 'y ahora qué hago con esto', '23:30'),
        ('gap',),
        ('fw', ['No le vuelvas a escribir para comprobarlo. Ya tienes tu respuesta, y fue amable: déjala así.',
                'Después sé ese hombre con alguien que todavía te hable a gritos: ==el que pedía la llamada de buenas noches, esta vez sin hacerse el ocupado.=='], '23:31'),
        ('gap',),
        ('them', 'oye, tiene razón', '23:33'),
        ('gap',),
        ('me', 'ya sé', '23:34'),
    ]),
    labels('¿Qué diría Ollie<br>de <b>tu chat</b>?', [
        ('tu pareja', 'w'), ('casi algo', 'bl'), ('tu ex', 'g'), ('tu crush', 'w'),
        ('recién saliendo', 'g'), ('a distancia', 'bl'), ('amor nuevo', 'w'), ('casados', 'g'),
        ('amigos con derechos', 'bl'), ('volvimos', 'w'), ('nos dimos un tiempo', 'g'), ('años juntos', 'bl'),
    ], 'whatolliethinks.com'),
]

C = ('Cami', 'C')
AD2 = [
    cover('foto2_mesa.jpg', ['Las que un día', 'te adoran y al otro', '*ni te conocen', 'sueltan cada joya ↓'], 'desliza →'),
    meme('me mandó otra de las suyas 🙃', *C, [
        ('them', 'por qué siempre termino hablando contigo a estas horas', '1:52 a. m.'),
        ('them', 'en serio eres mi persona favorita', '1:54 a. m.'),
        ('gap',),
        ('me', 'y tú la mía', '1:55 a. m.'),
        ('gap',),
        ('them', 'no te acostumbres', '2:03 a. m.'),
    ]),
    meme('y a la mañana siguiente me sale con esto 🤡', *C, [
        ('me', 'qué bonita la charla de anoche', '10:41 a. m.'),
        ('gap',),
        ('them', 'cuál charla jajaja', '12:16 p. m.'),
        ('gap',),
        ('me', 'dijiste que yo era tu persona favorita', '12:17 p. m.'),
        ('gap',),
        ('them', 'ya estaba medio dormida', '12:40 p. m.'),
    ]),
    meme('5 días sin dar señales y de la nada esto 👻', *C, [
        ('q', 'Tú · Estado', '📷 Foto', 'y esa foto quién te la tomó', '9:14 p. m.'),
        ('gap',),
        ('me', 'mi prima', '9:16 p. m.'),
        ('gap',),
        ('them', 'ah, menos mal', '9:16 p. m.'),
        ('gap',),
        ('me', 'cómo que menos mal', '9:17 p. m.'),
    ]),
    meme('así que se lo pregunté directo 🫠', *C, [
        ('me', 'oye, tú y yo qué somos?', '7:02 p. m.'),
        ('gap',),
        ('them', 'por qué a todo hay que ponerle nombre', '7:20 p. m.'),
        ('them', 'no podemos solo ver qué pasa?', '7:20 p. m.'),
        ('gap',),
        ('me', 'yo así no puedo seguir', '7:23 p. m.'),
        ('gap',),
        ('them', 'bueno, pues no sigas', '7:31 p. m.'),
    ]),
    meme('2 días después, la última 🚩', *C, [
        ('them', 'estás despierto?', '2:21 a. m.'),
        ('them', 'te extraño', '2:21 a. m.'),
        ('them', 'pero no te vayas a poner raro eh', '2:22 a. m.'),
    ]),
    report('así que subí el chat entero a Ollie y la mejor frase la soltó él 👇', 'Informe de tu chat',
           'No eres su pareja. Eres el que calienta en la banda.', [
               'Nico, lo leí todo. Ella no está confundida contigo: sabe perfectamente qué lugar ocupas. Eres el jugador al que manda a calentar cuando el partido se le complica y que vuelve a sentarse en cuanto todo se arregla.',
               'Tú das un paso atrás, ella da uno adelante. Y al revés.',
               '¿Le gustas? ==Le alcanza para no soltarte. No le alcanza para quedarse contigo.==',
               'Le preguntas qué son y ella te contesta todo el tiempo. Solo que la respuesta no te gusta: quiere lo bonito de ti sin cargar con todo lo demás.',
           ]),
    meme('y se lo mandé a ella 💀', *C, [
        ('shot', 'No eres su pareja. Eres el que calienta en la banda.', '11:48 p. m.'),
        ('gap',),
        ('them', 'JAJAJAJAJAJAJAJA', '11:51 p. m.'),
        ('them', 'no, esto es buenísimo', '11:51 p. m.'),
        ('them', 'lo voy a leer otra vez', '11:52 p. m.'),
    ]),
]

AD3 = [
    letter('Nuestro informe puede', 'terminar con una relación', [
        'Suena raro que lo digamos nosotros. Pero preferimos que lo sepas antes de subir tu chat.',
        'Somos el equipo de What Ollie Thinks. Ollie es una IA: le subes el chat con tu pareja, de WhatsApp o de Instagram, lo lee entero y escribe un informe con lo que ve, sin adornos.',
        'Una pareja puede leerlo junta en la cama y acabar hablando hasta las tres de la mañana, de todo eso que lleva años sin decirse.',
        'Otra puede leerlo, mirarse y decir: bueno, hasta aquí llegamos.',
        'Parece algo horrible de lo que estar orgullosos. Nosotros no lo vemos así. Muchas parejas siguen juntas por costumbre y nunca se preguntan hacia dónde van.',
        'Ollie no le dice a nadie que se vaya ni toma partido. Qué hacer con lo que lee es cosa de cada pareja.',
        'La que se queda, se queda sabiendo lo que hay. La que se separa, entiende por qué. ==En los dos casos, se acabó el adivinar.==',
        'Hicimos a Ollie para que las relaciones mejoren. A veces mejorar es arreglar. A veces es terminar.',
    ], 'El equipo de What Ollie Thinks', 'whatolliethinks.com · la vista previa es gratis'),
]

SETS = [
    (1, 'ex-cumple', AD1),
    (2, 'joyas', AD2),
    (3, 'carta-equipo', AD3),
]


def main():
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={'width': 1080, 'height': 1350})
        for n, slug, cards in SETS:
            files = []
            for i, h in enumerate(cards, 1):
                name = f'ES_{n}_{slug}.jpg' if len(cards) == 1 else f'ES_{n}_{slug}_k{i:02d}.jpg'
                pg.set_content(h)
                pg.evaluate('document.fonts.ready')
                pg.wait_for_timeout(150)
                # controle: valt er iets buiten het canvas?
                ov = pg.evaluate("""() => [...document.querySelectorAll('.th,.sc,.tg,.s,.inp,.rp,.rp p:last-of-type')].map(e => {const r=e.getBoundingClientRect();return [e.className,Math.round(r.top),Math.round(r.bottom)]})""")
                png = pg.screenshot(type='png')
                Image.open(io.BytesIO(png)).convert('RGB').save(os.path.join(OUT, name), quality=92)
                files.append(name)
                print(name, ov)
            sheet = Image.new('RGB', (432 * len(files), 540), '#fff')
            for i, f in enumerate(files):
                sheet.paste(Image.open(os.path.join(OUT, f)).resize((432, 540), Image.LANCZOS), (432 * i, 0))
            sheet.save(os.path.join(OUT, f'overzicht_{n}.jpg'), quality=88)
        br.close()


if __name__ == '__main__':
    main()
