# 21-12 r5 (keurder 2): DE-versie van SIT_problem_candid_UK (Brandon K: foto zonder tekst + lang verhaal boven), vervangt de DE-groepschat.
# Foto = de UK-candidfoto (Higgsfield nano_banana_3, AI) horizontaal gespiegeld: in de UK-foto zit ze rechts achter het stuur
# (rechtsgestuurd); gespiegeld zit ze links, zoals in een Duitse auto. Geen tekst in beeld.
# Tekst boven = 1-op-1 Duitse vertaling van de UK-candidtekst; "report" -> "Analyse" (DE-site noemt het product Analyse).
import os
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
D = os.path.join(REPO, '2026-12-21-uk-de-probleem')
PT_DE = '''Maya hatte die Screenshots schon bereit, bevor sie die Seite überhaupt geöffnet hatte.
Sieben Monate Nachrichten mit ihrer Situationship. „Mal schauen“, „heute kann ich nicht“, „du denkst zu viel nach“. Alles seine Schuld.

Also gab sie an einem Sonntagabend, im Auto vor ihrer Wohnung, ihren ganzen Chat an Ollie, eine KI, die jede einzelne Nachricht liest und dir sagt, was sie ehrlich sieht.

Sie wollte Beweise.

Ihre Analyse hatte ein Kapitel namens „Bist du das Problem?“

Sie hat es zweimal gelesen. Dann saß sie noch zwanzig Minuten im Auto.

Ollies ehrliche Antwort war nicht die, mit der sie gerechnet hatte. Sie war nicht gemein. Sie war einfach wahr.

An diesem Abend hat sie die Screenshots nicht an ihre Freundinnen geschickt.

So funktioniert’s:
1. Geh auf whatolliethinks.com/de-de/
2. Lade deinen WhatsApp-Chat hoch (die Seite zeigt dir, wie)
3. Ollie liest jede Nachricht und schreibt deine Analyse

Die Vorschau ist gratis. Du zahlst nur, wenn sie dir gefällt. ❤️

Also… lag es wirklich nur an ihm?'''
if __name__ == '__main__':
    im = Image.open(os.path.join(D, 'SIT_problem_candid_UK.jpg')).convert('RGB')
    ImageOps.mirror(im).save(os.path.join(D, 'SIT_problem_candid_DE.jpg'), quality=95, subsampling=0)
    open(os.path.join(HERE, 'candid_de_tekst.txt'), 'w').write(PT_DE)
    print('ok', im.size)
