import sys
from PIL import Image, ImageDraw, ImageFont
D='/home/claude/ollie-ad-assets/2026-12-23-de-bestefreund/'; O='/home/claude/docs_out/keuring/'
F='/usr/share/fonts/truetype/dejavu/'
fb=lambda s: ImageFont.truetype(F+'DejaVuSans-Bold.ttf', s); fr=lambda s: ImageFont.truetype(F+'DejaVuSans.ttf', s)
CW, G, M = 600, 20, 20
import json
CUR=['SIT_probleem_exact_NL']
EMO=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
EMOJI={'\u2764','\u2b50','\U0001f440','\U0001f4ac'}
def emoji_img(ch,size):
    im=Image.new('RGBA',(140,140),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=EMO,embedded_color=True)
    im=im.crop(im.getbbox()); return im.resize((size,round(im.height*size/im.width)),Image.LANCZOS)
def dtext(P,d,xy,text,font,fill):
    x,y=xy; text=text.replace('\ufe0f','')
    buf=''
    for ch in text+'\0':
        if ch in EMOJI or ch=='\0':
            if buf: d.text((x,y),buf,font=font,fill=fill); x+=d.textlength(buf,font=font); buf=''
            if ch in EMOJI:
                s=int(font.size*1.0); e=emoji_img(ch,s); P.paste(e,(int(x),int(y+font.size*0.1)),e); x+=s+4
        else: buf+=ch
def wrap(d, text, font, w):
    out=[]
    for para in text.split('\n'):
        if not para: out.append(''); continue
        line=''
        for word in para.split(' '):
            t=(line+' '+word).strip()
            if d.textlength(t,font=font)<=w: line=t
            else: out.append(line); line=word
        out.append(line)
    return out
src=open('/home/claude/ollie-ad-assets/generators/de_bestefreund/gen.py').read().split('def build')[0]
GN={'__file__':'/home/claude/ollie-ad-assets/generators/de_bestefreund/gen.py'}; exec(src.replace("os.makedirs(OUT, exist_ok=True); os.makedirs(DEST, exist_ok=True)","").replace("from PIL import Image\n",""),GN)
PT=('Ist er wirklich nur ein Freund? Ollie liest euren ganzen Chat und sagt es dir in wenigen Minuten. Vorschau gratis, du zahlst nur, wenn sie dir gefällt. \u2764',
    'Is hij echt alleen een vriend? Ollie leest je hele chat en vertelt het je binnen een paar minuten. Gratis preview, je betaalt alleen als je het geweldig vindt. \u2764',
    'Is he really just a friend? Ollie reads your whole chat and tells you in minutes. Free preview, only pay if you love it. \u2764')
HL=('Endlich wissen, was er fühlt','Weet eindelijk wat hij voelt','Finally Know How He Feels')
DS=('\u2b50 4,7 Sterne. Die ehrliche Antwort, nach der du gesucht hast','\u2b50 4,7 sterren. Het eerlijke antwoord waar je naar zocht',"\u2b50 4.7 stars. The honest answer you've been looking for")
def textpanel(w, h):
    P=Image.new('RGB',(w,h),'#f7f7f5'); d=ImageDraw.Draw(P); x=30; y=22
    k=CUR[0]; f=fr(25); fn=ImageFont.truetype(F+'DejaVuSans.ttf',23); fe=ImageFont.truetype(F+'DejaVuSans-Oblique.ttf',22)
    def pair(lbl, de, nl, en):
        nonlocal y
        if lbl: d.text((x,y),lbl,font=fb(24),fill='#141a6e'); y+=34
        for l in wrap(d,de,f,w-60): dtext(P,d,(x,y),l,f,'#111'); y+=32
        for l in wrap(d,'NL: '+nl,fn,w-60): dtext(P,d,(x,y),l,fn,'#1d5c2e'); y+=29
        if en:
            for l in wrap(d,'EN: '+en,fe,w-60): dtext(P,d,(x,y),l,fe,'#7a5a00'); y+=28
        y+=10
    en,nl,de=GN['ADS'][k]
    pair('Kop op beeld:',de,nl,en if k=='BF_compare_nurfreunde_DE_2026-12-23' else en+' (EN-bron = bevinding, daar geen kop)')
    pair('Labels:',GN['LEFT_T'][2]+'  /  '+GN['RIGHT_T'][2],GN['LEFT_T'][1]+'  /  '+GN['RIGHT_T'][1],GN['LEFT_T'][0]+'  /  '+GN['RIGHT_T'][0])
    d.text((x,y),'Was er sagt (4 citaten):',font=fb(24),fill='#141a6e'); y+=34
    for e_,n_,d_ in GN['QUOTES']: pair('',d_,n_,e_)
    d.text((x,y),'Was der Chat sagt (4 bevindingen):',font=fb(24),fill='#141a6e'); y+=34
    for e_,n_,d_ in GN['STATS']: pair('',d_[0]+'  '+d_[1],n_[0]+'  '+n_[1],e_[0]+'  '+e_[1])
    pair('Voetregel:',GN['FOOT'][2],GN['FOOT'][1],GN['FOOT'][0])
    d.line((x,y,w-30,y),fill='#bbb',width=2); y+=16
    pair('Tekst boven (primary text):',*PT)
    pair('Kop onder het beeld:',*HL)
    pair('Beschrijving:',*DS)
    d.text((x,y),'Knop: Mehr dazu (LEARN_MORE) · Link: whatolliethinks.com/de-de/ · AI-label: uit',font=fr(22),fill='#444'); y+=30
    d.text((x,y),'Parent: 2026-12-02_NL_compare_bestevriend (120252679460430354)',font=fr(22),fill='#444'); y+=36
    return P, y
def sheet(title, lines, ads, out):
    rows=[]; H=M+60+len(lines)*40+20
    for t, files, panel, hist in ads:
        if panel: CUR[0]=panel
        ims=[Image.open(f if f.startswith('/') else D+f).convert('RGB') for f in files]
        ims=[im.resize((CW, round(im.height*CW/im.width)), Image.LANCZOS) for im in ims]
        if panel:
            pw=CW*3+G*2; tmp,needed=textpanel(pw,4000); ph=max(ims[0].height,needed+20)
            ims.append(textpanel(pw,ph)[0])
        rows.append((t, ims, hist)); H += 70 + 46 + max(i.height for i in ims) + 30
    W=max(M*2+sum(i.width+G for i in r[1])-G for r in rows); W=max(W,3740)
    S=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(S)
    y=M; d.text((M,y),title,font=fb(44),fill='black'); y+=66
    for l in lines: d.text((M,y),l,font=fr(30),fill='#444'); y+=40
    y+=20
    for t, ims, hist in rows:
        d.text((M,y),t,font=fb(42),fill='#141a6e'); y+=60
        d.text((M,y),'Geschiedenis in dit land: '+hist,font=fr(30),fill='#8a1c1c'); y+=56
        x=M
        for im in ims:
            S.paste(im,(x,y)); d.rectangle((x-1,y-1,x+im.width,y+im.height),outline='#bbbbbb',width=2); x+=im.width+G
        y+=max(i.height for i in ims)+30
    S.save(O+out, quality=88); print(out, S.size)
W1='/home/claude/ollie-ad-assets/2026-12-02-nl/NL_3_compare_bestevriend.jpg'
H=('compare-kaart: SIT_gut_compare_DE €1,28/0 orders (situationship, volle set van 10, <7 dagen). Beste vriend: DE 26-11 BF-chat (WA+Ollie-kaart) €59/6 orders/1,35. '
   'Deze bevindingen nooit in DE. Vraag-1-uitzondering.')
sheet('DE 23-12 beste Freund NL-winner (4) · woensdag 23-12 07:00 · €30/dag ABO · 4 actief (concept, niets gepubliceerd) · set 120252968793690354',
 ['WINNAAR (bovenste rij): 2026-12-02_NL_compare_bestevriend, NL ad 120252679460430354. Meta looptijd €157,81 (21-12) · Shopify _first_ad_id: 16 orders, €253,87, ROAS 1,61 · freq 2,24.',
  'Land-test van één winnaar (kringloop): 4 varianten, één variabele per variant. Ad 1 = exact 1-op-1; ad 2-4 = alleen de kopregel anders (een bevinding van de winnaar, in zijn woorden). Geen opvolger-looks.',
  'Per paneel: Duitse zin, eronder het Nederlandse origineel (NL:) en de Engelse bron (EN: 2026-11-29_T10_US_8_compare_bestfriend). Enige vormverschil: watermerk = echte Ollie i.p.v. zwarte bal.',
  'url_tags nieuw (campaign_id + ad_id) · Advantage+ volledig OPT_OUT (83 + contextual_multi_ads + creative_sourcing_spec) · pixel Purchase · 7d klik/1d weergave · targeting = DE 21-12 SIT probleem.'],
 [('Winnaar: 2026-12-02_NL_compare_bestevriend (compare-kaart, live in NL)',[W1],False,'NL: winnaar. In DE nooit live met deze inhoud.'),
  ('Ad 1: BF_compare_nurfreunde_DE_2026-12-23 · exact (variabele: land) · parent: NL-winnaar',['BF_compare_nurfreunde_DE_2026-12-23.jpg'],'BF_compare_nurfreunde_DE_2026-12-23',H),
  ('Ad 2: BF_compare_nurfreunde_h41_DE_2026-12-23 · kop = bevinding 41× · parent: NL-winnaar',['BF_compare_nurfreunde_h41_DE_2026-12-23.jpg'],'BF_compare_nurfreunde_h41_DE_2026-12-23',H),
  ('Ad 3: BF_compare_nurfreunde_h9von10_DE_2026-12-23 · kop = bevinding 9 von 10 · parent: NL-winnaar',['BF_compare_nurfreunde_h9von10_DE_2026-12-23.jpg'],'BF_compare_nurfreunde_h9von10_DE_2026-12-23',H),
  ('Ad 4: BF_compare_nurfreunde_hhalb_DE_2026-12-23 · kop = bevinding ½ · parent: NL-winnaar',['BF_compare_nurfreunde_hhalb_DE_2026-12-23.jpg'],'BF_compare_nurfreunde_hhalb_DE_2026-12-23',H)], 'SET_DE_bestefreund.jpg')
