# Maakt per set een overzichtsbeeld (eerste kaart van elke ad) in 2026-12-13-rel-ex-uk/overzicht_<SET>.jpg
# Draaien: python3 overzicht.py
import os, re, glob
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); DEST = os.path.join(os.path.dirname(os.path.dirname(HERE)), '2026-12-13-rel-ex-uk')
TITLES = {'UK-RELATIE2_lang-samen': 'UK RELATIE2 statics: lang samen', 'UK-EX2_uit-het-niets': 'UK EX2 statics: uit het niets',
          'UK-BF2_gewoon-vrienden': 'UK BF2 statics: gewoon vrienden', 'UK-SIT4_geen-label': 'UK SIT4 statics: geen label'}
def font(sz):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()
for s, title in TITLES.items():
    ads = {}
    for f in sorted(glob.glob(os.path.join(DEST, s, '*.png'))):
        m = re.search(r'_(\d\d)_(.+?)(?:_k(\d+))?\.png$', os.path.basename(f)); nn, form, k = m.group(1), m.group(2), int(m.group(3) or 1)
        ads.setdefault(nn, [form, {}])[1][k] = f
    W, TH, LB = 432, 540, 40; sh = Image.new('RGB', (W * 5, 60 + 2 * (TH + LB)), '#161616'); d = ImageDraw.Draw(sh)
    d.text((14, 14), f'{title} ({len(ads)} ads)', fill='#fff', font=font(28))
    for i, nn in enumerate(sorted(ads)):
        form, cards = ads[nn]; x, y = (i % 5) * W, 60 + (i // 5) * (TH + LB)
        d.text((x + 10, y + 6), f'{nn} {form}' + (f'  ({len(cards)} kaarten)' if len(cards) > 1 else ''), fill='#ffd76a', font=font(22))
        sh.paste(Image.open(cards[min(cards)]).resize((W, TH)), (x, y + LB))
    sh.save(os.path.join(DEST, f'overzicht_{s}.jpg'), quality=86); print(s, len(ads))
