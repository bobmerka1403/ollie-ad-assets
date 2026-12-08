# Generators voor statics

Scripts waarmee de statics zijn gemaakt (HTML naar 1080x1350 met Playwright). De paden in de scripts wijzen naar /home/claude/<map>; kopieer een map daarheen of pas OUT aan.

- de_mix/gen.py: WhatsApp-chat met kaart. `wa(name, initial, rows, caption=None, sub='online')`, rows: ('me',tekst,tijd) / ('card',kop,tekst,markering) / ('them',tekst,tijd).
- imsg_mix/gen.py: iMessage-versie van dezelfde chat (VS).
- situ_final/: data.py met de teksten (EN/DE) van de zes situationship-chats, gen.py bouwt ze.
- bf_final/, bf2/, ex_final/: beste vriend- en ex-chats.
- notes2/: notitielijst (gen.py + shot.js; `#end` moet boven 1262 px eindigen).
- top10/: compare-kaart (out/c8.html) en andere top 10-concepten.
- nl/: Nederlandse versies (sweetest, notitielijst, compare).
- ex_uk/: ex-statics voor de UK (4-12): drie WhatsApp-chats uit ex_final/data.py, compare-kaart ex en tekstkaart "it's not you, it's me". Paden wijzen naar /home/claude/ex4.
- uitleg/: uitleg-statics (3-12). gen.py maakt reddit-post beste vriend, apology-brief beste vriend en compare-kaart situationship; genI_reddit.py is de reddit-generator (`page(title, paras)`), gen_apology_warning_lock.py de brief/warning/lockscreen-generator. Renderen met Playwright op 1080x1350.
- sit_uk/: UK SIT statics (5-12): compare-kaart v2, notitielijst v2 en warning situationship. `python3 gen.py [map voor html]` schrijft de png's naar 2026-12-05-sit/. Gebruikt top10/out/c8.html, uitleg/gen_apology_warning_lock.py en notes2/gen.py uit deze repo.
- talk_uk/: UK TALK statics (6-12, praatfase): reddit, brief, warning, compare-kaart, kaart op kleurverloop, lockscreen en drie WhatsApp-chats. `python3 gen.py [map voor html]` schrijft de png's naar 2026-12-06-talk/. Gebruikt uitleg/genI_reddit.py, uitleg/gen_apology_warning_lock.py, de_mix/gen.py en top10/out/c8.html.
- pull_uk/: UK PULL statics (7-12, hij trekt zich terug): reddit, brief, warning, compare-kaart, kaart op kleurverloop, lockscreen en drie WhatsApp-chats. `python3 gen.py [map voor html]` schrijft de png's naar 2026-12-07-pull/. Zelfde bouw als talk_uk/. De notitielijst van de set is het bestaande beeld 2026-11-29-notes/NT_7_pullingaway.jpg.
- effort_uk/: UK EFFORT statics (8-12, ik doe al het werk): brief, warning, compare-kaart, kaart op kleurverloop, lockscreen en drie WhatsApp-chats. `python3 gen.py [map voor html]` schrijft de png's naar 2026-12-08-effort/. Zelfde bouw als pull_uk/. De reddit-post en de notitielijst van de set zijn de bestaande beelden reddit/en_rd3_4x5.png en 2026-11-29-notes/NT_8_effort.jpg.
- bf_nl/: NL BF statics (8-12, beste vriend): reddit, brief, warning, kaart op kleurverloop, lockscreen en drie WhatsApp-chats, in het Nederlands. `python3 gen.py [map voor html]` schrijft de png's naar 2026-12-08-nl-bf/. Zelfde bouw als talk_uk/. De notitielijst en de compare-kaart van de set zijn de bestaande beelden 2026-12-02-nl/NL_2_notes_bestevriend.jpg en NL_3_compare_bestevriend.jpg.
- de_win/: DE WIN statics (8-12, Duitsland verbreden): notitielijst, compare-kaart, reddit, brief, kaart op kleurverloop en WhatsApp-chat voor beste vriend in het Duits, plus een nieuwe lockscreen effort. `python3 gen.py [map voor html]` schrijft de png's naar 2026-12-08-de-win/. Zelfde bouw als bf_nl/. De warning, de brief ex en de reddit situationship van de set zijn de bestaande beelden 2026-11-09/v2/C2_warning_de_v1_4x5.png, 2026-11-09/v2/C1_apology_de_ex_4x5.png en reddit/de_rd0_4x5.png.
- sit_de_gut/: DE SIT statics (9-12, situationship, invalshoek "goed nieuws": hij houdt je niet aan het lijntje, hij durft het niet te zeggen). Carrousel (8 kaarten), foto met chat, früher/heute, chat met beste vriendin (Brandons "good news"), notitielijst, compare, reddit, brief, lockscreen en kaart op kleurverloop. `python3 gen.py [map voor html]` schrijft `SIT_gut_*_DE_2026-12-09.png` naar 2026-12-09-sit/. Gebruikt de functies uit sit_nlde/ (gen.py, gen_car_v2.py, gen_toen_nu.py).
