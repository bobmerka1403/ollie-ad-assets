# 21-12 r5 (keurder 2): DE-versie van SIT_problem_candid_UK (Brandon K: foto zonder tekst + lang verhaal boven), vervangt de DE-groepschat.
# Foto = de UK-candidfoto (Higgsfield nano_banana_3, AI) horizontaal gespiegeld: in de UK-foto zit ze rechts achter het stuur
# (rechtsgestuurd); gespiegeld zit ze links, zoals in een Duitse auto. Geen tekst in beeld.
# Tekst boven = 1-op-1 Duitse vertaling van de UK-candidtekst; "report" -> "Analyse" (DE-site noemt het product Analyse).
import os
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
D = os.path.join(REPO, '2026-12-21-uk-de-probleem')
# r7 (bron-audit 20-12 nacht): tekst boven = Brandon K DE 1127425740162328 ("Mal sehen 🙂") met onze bevinding; vraagfunctie-regel geschrapt.
PT_DE = '''Es ist 2 Uhr nachts, und sie hat seine Nachricht fünfmal gelesen: „Mal sehen 🙂“
Sieben Monate „mal sehen“. Ihre Freundinnen sind sich nicht einig, wessen Schuld das ist.

Also hat sie ihren ganzen Chat bei Ollie hochgeladen, um zu beweisen, dass alles an ihm liegt …

Eine Situationship ist seltsam.
Niemand sagt dir die Regeln.
Und eine kleine Nachricht kann einen die ganze Nacht wach halten.

Ihre Schwester sagte: „Der ist interessiert.“
Ihre beste Freundin: „Der ist nur höflich.“
Keine wusste es wirklich, denn keine hatte den ganzen Chat gelesen.

Ollie schon.
Ollie hat jede Nachricht gelesen, bis zur allerersten.
Dann hat Ollie ihr eine ausführliche Analyse über die beiden geschrieben.
Wie er mit ihr redet. Wie sich das verändert hat. Und ein Kapitel namens „Bist du das Problem?“

Sie hat sie zweimal gelesen.
Dann hat sie das Handy weggelegt.
Ollies ehrliche Antwort war nicht die, mit der sie gerechnet hatte.

Leute geben Ollie:
💬 die Situationship, die immer noch „mal sehen“ ist
💬 den Ehemann, der immer stiller wird
💬 den Ex, der sich zu Geburtstagen noch meldet

Eine Nachricht allein sagt nichts.
Der ganze Chat sagt alles.

Die Vorschau ist gratis. Du zahlst nur, wenn sie dir gefällt. ❤️'''
if __name__ == '__main__':
    im = Image.open(os.path.join(D, 'SIT_problem_candid_UK.jpg')).convert('RGB')
    ImageOps.mirror(im).save(os.path.join(D, 'SIT_problem_candid_DE.jpg'), quality=95, subsampling=0)
    open(os.path.join(HERE, 'candid_de_tekst.txt'), 'w').write(PT_DE)
    print('ok', im.size)
