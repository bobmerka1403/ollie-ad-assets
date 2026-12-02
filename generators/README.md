# Generators voor statics

Scripts waarmee de statics zijn gemaakt (HTML naar 1080x1350 met Playwright). De paden in de scripts wijzen naar /home/claude/<map>; kopieer een map daarheen of pas OUT aan.

- de_mix/gen.py: WhatsApp-chat met kaart. `wa(name, initial, rows, caption=None, sub='online')`, rows: ('me',tekst,tijd) / ('card',kop,tekst,markering) / ('them',tekst,tijd).
- imsg_mix/gen.py: iMessage-versie van dezelfde chat (VS).
- situ_final/: data.py met de teksten (EN/DE) van de zes situationship-chats, gen.py bouwt ze.
- bf_final/, bf2/, ex_final/: beste vriend- en ex-chats.
- notes2/: notitielijst (gen.py + shot.js; `#end` moet boven 1262 px eindigen).
- top10/: compare-kaart (out/c8.html) en andere top 10-concepten.
- nl/: Nederlandse versies (sweetest, notitielijst, compare).
