# Keuringsblad NL 23-12 SIT probleem UK-winner -> /home/claude/docs_out/keuring/SET_NL_probleem.jpg
# Toont alleen de ACTIVE ads van de draft-set; de gepauzeerde variant staat in de kop als "op pauze".
# Draaien: python3 generators/nl_probleem/make_sheet.py
import json, os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
D = os.path.join(REPO, '2026-12-23-nl-probleem') + '/'; O = '/home/claude/docs_out/keuring/'
F = '/usr/share/fonts/truetype/dejavu/'
fb = lambda s: ImageFont.truetype(F + 'DejaVuSans-Bold.ttf', s); fr = lambda s: ImageFont.truetype(F + 'DejaVuSans.ttf', s)
fe = ImageFont.truetype(F + 'DejaVuSans-Oblique.ttf', 22)
CW, G, M = 600, 20, 20
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
EMOJI = {'\u2764', '\u2b50'}
T = json.load(open(os.path.join(HERE, 'tekst.json')))

def emoji_img(ch, size):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=EMO, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((size, round(im.height * size / im.width)), Image.LANCZOS)

def dtext(P, d, xy, text, font, fill):
    x, y = xy; text = text.replace('\ufe0f', ''); buf = ''
    for ch in text + '\0':
        if ch in EMOJI or ch == '\0':
            if buf: d.text((x, y), buf, font=font, fill=fill); x += d.textlength(buf, font=font); buf = ''
            if ch in EMOJI:
                s = int(font.size); e = emoji_img(ch, s); P.paste(e, (int(x), int(y + font.size * 0.1)), e); x += s + 4
        else: buf += ch

def wrap(d, text, font, w):
    out = []; line = ''
    for word in text.split(' '):
        t = (line + ' ' + word).strip()
        if d.textlength(t, font=font) <= w: line = t
        else: out.append(line); line = word
    out.append(line); return out

PT = 'Vraag je je nog steeds af “wat zijn wij”? Ollie leest je hele chat en vertelt het je binnen een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. \u2764\ufe0f'
PT_SRC = ('UK-winner (opening 1-op-1): Still asking "what are we"? … | NL-winner 2026-12-02_NL_compare_bestevriend (vervolg letterlijk): '
          'Ollie leest je hele chat en vertelt het je binnen een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. \u2764\ufe0f')
HL, HL_UK = 'Eindelijk duidelijkheid', 'Finally Get Clarity'
DS, DS_UK = '\u2b50 4,7 sterren. Het eerlijke antwoord waar je naar zocht', "\u2b50 4.7 stars. The honest answer you've been looking for"
LBL = ['Kop op beeld:', 'Zin 1:', 'Zin 2:', 'Vet:', 'Afsluiting:']

def panel(k, w, h=4000):
    P = Image.new('RGB', (w, h), '#f7f7f5'); d = ImageDraw.Draw(P); x = 30; y = 22; f = fr(25)
    def pair(lbl, nl, src):
        nonlocal y
        d.text((x, y), lbl, font=fb(24), fill='#141a6e'); y += 34
        for l in wrap(d, nl, f, w - 60): dtext(P, d, (x, y), l, f, '#111'); y += 32
        for l in wrap(d, src, fe, w - 60): dtext(P, d, (x, y), l, fe, '#7a5a00'); y += 28
        y += 10
    for lbl, (uk, nl) in zip(LBL, T[k]['pairs'] if T[k]['pairs'][0][1] == T[k]['hook'] else [(T[k]['hook_uk'], T[k]['hook'])] + T[k]['pairs'][1:]):
        pair(lbl, nl, 'UK: ' + uk)
    d.line((x, y, w - 30, y), fill='#bbb', width=2); y += 16
    pair('Tekst boven (primary text):', PT, PT_SRC)
    pair('Kop onder het beeld:', HL, 'UK: ' + HL_UK)
    pair('Beschrijving:', DS, 'UK: ' + DS_UK)
    d.text((x, y), 'Knop: Meer informatie · Link: whatolliethinks.com/nl-nl/ · AI-label: uit · Kopbron: ' + T[k]['hook_bron'][:70], font=fr(22), fill='#444'); y += 36
    return P, y

HIST = 'excuusbrief in NL: 2026-11-17_NL_apology (ex, oude lange brief) €150,98, 7 orders, ROAS 0,73 = verliezer. Situationship-brief nooit live in NL. Vraag-1-uitzondering (zoals UK/DE).'
ROWS = [('Winnaar: SIT_apology_problem_UK_2026-12-05 (korte excuusbrief, live in UK)', os.path.join(REPO, '2026-12-04-uitleg/2026-11-25_L_situ.png'), None, 'UK: winnaar. In NL nooit live met deze inhoud.'),
        ('Ad 1: SIT_probleem_exact_NL_2026-12-23 · exact (variabele: land) · ACTIVE', D + 'SIT_probleem_exact_NL.jpg', 'SIT_probleem_exact_NL', HIST),
        ('Ad 2: SIT_probleem_hkvraag_NL_2026-12-23 · kop = hoofdstukvraag + persoon · ACTIVE', D + 'SIT_probleem_hkvraag_NL.jpg', 'SIT_probleem_hkvraag_NL', HIST),
        ('Ad 3: SIT_probleem_hkschuld_NL_2026-12-23 · kop = zin 1 "bewijzen dat het aan hem lag" · ACTIVE', D + 'SIT_probleem_hkschuld_NL.jpg', 'SIT_probleem_hkschuld_NL', HIST)]
LINES = ['WINNAAR (bovenste rij): SIT_apology_problem_UK_2026-12-05, UK ad 120252722984160354. Meta looptijd €247,65 (21-12) · Shopify _first_ad_id 26-11 t/m 21-12: 21 orders, €370,46, ROAS 1,50 · freq 30d 2,24 = slijt.',
         'Land-test van één winnaar: exacte vertaling + 2 kopvarianten ACTIVE. Op pauze (niet getoond): SIT_probleem_hkmaanden_NL_2026-12-23 (120252968797460354).',
         'Tekst boven (21-12 13:00): openingsvraag UK-winner 1-op-1 + vervolg letterlijk van de NL-winnaar (creative 1439838394886560, vers gelezen). Beelden en hashes ongewijzigd.',
         'url_tags nieuw (campaign_id + ad_id) · Advantage+ volledig OPT_OUT (83 + contextual_multi_ads + creative_sourcing_spec) · AI-label uit · alle ads VALIDATED · start 23-12 07:00.']

rows = []; H = M + 60 + len(LINES) * 40 + 20
for t, f, k, hist in ROWS:
    im = Image.open(f).convert('RGB'); im = im.resize((CW, round(im.height * CW / im.width)), Image.LANCZOS); ims = [im]
    if k:
        pw = CW * 3 + G * 2; _, need = panel(k, pw); ims.append(panel(k, pw, max(im.height, need + 20))[0])
    rows.append((t, ims, hist)); H += 70 + 46 + max(i.height for i in ims) + 30
W = 3740
S = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(S); y = M
d.text((M, y), 'NL 23-12 SIT probleem UK-winner (4) · woensdag 23-12 07:00 · €30/dag ABO · 3 actief + 1 op pauze (hkmaanden) · concept, niets gepubliceerd · set 120252968784860354', font=fb(38), fill='black'); y += 66
for l in LINES: d.text((M, y), l, font=fr(30), fill='#444'); y += 40
y += 20
for t, ims, hist in rows:
    d.text((M, y), t, font=fb(42), fill='#141a6e'); y += 60
    d.text((M, y), 'Geschiedenis in dit land: ' + hist, font=fr(30), fill='#8a1c1c'); y += 56
    x = M
    for im in ims:
        S.paste(im, (x, y)); d.rectangle((x - 1, y - 1, x + im.width, y + im.height), outline='#bbbbbb', width=2); x += im.width + G
    y += max(i.height for i in ims) + 30
S.save(O + 'SET_NL_probleem.jpg', quality=88); print('SET_NL_probleem.jpg', S.size)
