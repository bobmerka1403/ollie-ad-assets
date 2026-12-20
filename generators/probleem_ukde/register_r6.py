# Register ronde 6 (eindkeuring 20-12 laat): echte Meta-uploadtijden, candid DE-tekst, thennow DE caption, format_detail DE.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'register')); sys.path.insert(0, HERE)
from register_ad import load, save
from candid_de import PT_DE
REG = os.path.join(REPO, 'register', 'ads_register.json')
T4 = json.load(open(os.path.join(HERE, 'tekst_r4.json')))
def alltext(cards): return '\n'.join((f'[{lab}]\n' if len(cards) > 1 else '') + '\n'.join(lines) for lab, lines in cards)
rows = load(REG); by = {r['ad_name']: r for r in rows}
U = {  # (hash, Meta-uploadtijd NL, commit)
 'SIT_problem_thennow_UK': ('518ee85de0662b96364d6fa2eeb97fe9', '20-12 21:55', '4ee25f7'),
 'SIT_problem_printed_UK': ('0e70e9ca9e2c540ff56d9e712794a2d0', '20-12 22:11', 'd5b2454'),
 'SIT_problem_annotated_UK': ('81461cfad4125344bf5f4b74ea66396a', '20-12 21:55', '4ee25f7'),
 'SIT_problem_thennow_DE': ('4dc0436cf254421c48eb3da636a9cc00', '20-12 22:25', '190b7eb'),
 'SIT_problem_printed_DE': ('8af9632cf423ad416c89d84dcac9f232', '20-12 22:11', 'd5b2454'),
 'SIT_problem_candid_DE': ('ad9945efbd65c66f92b4d3aaaf12b093', '20-12 22:10', 'd5b2454'),
}
for nm, (h, t, c) in U.items():
    by[nm + '_2026-12-21']['image_commit_live'] = f'{c} (geüpload {t} NL volgens Meta created_time, hash {h})'
by['SIT_problem_memecover_UK_2026-12-21']['image_commit_live'] = 'bcc309a (kaarten 1-5, geüpload 20-12); kaart 6 d5b2454 (geüpload 20-12 22:10 NL, hash 8108df6046a796b42c39267758185225)'
by['SIT_problem_chatcarousel_DE_2026-12-21']['image_commit_live'] = 'kaarten 1, 4-6 eerder; kaarten 2-3 d5b2454 (geüpload 20-12 22:10 NL, hashes d2dc2070f41bb413a5efd5a96cf869e1, 5b6a0f7f6be26e74237c6edb4926fab2)'
cd = by['SIT_problem_candid_DE_2026-12-21']
cd['primary_text'] = PT_DE; cd['hook'] = PT_DE.split('\n')[0]; cd['words_on_image'] = 0
t = by['SIT_problem_thennow_DE_2026-12-21']; t['all_text_on_image'] = alltext(T4['SIT_problem_thennow_DE']); t['words_on_image'] = len(t['all_text_on_image'].split())
t['what_changed'] += ' r6: onderste caption "Ollie hat jede einzelne Nachricht gelesen."'
p = by['SIT_problem_printed_DE_2026-12-21']
p['format_detail'] = ('single 1080x1350: AI-foto van bovenaf (Higgsfield nano_banana_3 job f7c28b4d-09b8-4ab3-9aec-eabbdfb60fd1, 0,75 credit) van een geprinte pagina op een houten keukentafel met thee, telefoon en rode stift; '
    'door ons op de pagina gezet: Ollie-logo + "OLLIES ANALYSE · DU & DEINE SITUATIONSHIP", "Sieben Monate Nachrichten. Ollie hat jede einzelne gelesen.", "Ein Kapitel namens" + "Bist du das Problem?" rood omcirkeld, "Ollies ehrliche Antwort" met vervaagde regels, '
    'rood handschrift "nicht die, mit der sie gerechnet hat…"; rood label PLOT-TWIST + witte kopbalk "SIE WOLLTE BEWEISEN, DASS ALLES AN IHM LIEGT. OLLIES ANALYSE HATTE ANDERE PLÄNE."; witte pil "Die Vorschau ist gratis · ⭐ 4,7 Sterne"; Ollie in blauwe cirkel rechtsonder.')
k = by['SIT_problem_chatcarousel_DE_2026-12-21']
k['format_detail'] = k['format_detail'].replace('Ollies Bericht', 'Ollies Analyse').replace('Bericht', 'Analyse')
if 'Analyse' not in k['format_detail']:
    k['format_detail'] += ' Kaart 2 eindigt met "es gibt eine ganze analyse. guck mal, dieses kapitel"; kaart 3 screenshot "Ollies Analyse / Du & Jonas / Bist du das Problem?".'
save(rows, REG); print('r6 klaar')
