# Echte achtergrondbeelden (stock)

Ivar 22-12 20:15: de achtergrond achter een chat moet een echte video zijn, geen AI-beeld dat met code beweegt.

Bron: Pexels (pexels.com), gratis licentie, commercieel gebruik toegestaan, geen naamsvermelding nodig. Downloaden kan alleen via Chrome op Ivars pc (de werkomgeving kan pexels niet bereiken); daarna ophalen uit Downloads.

| Bestand | Pexels-ID | Lengte | Gebruikt in |
|---|---|---|---|
| stock_rain_drive_33523298.mp4 (67 MB, niet in de repo; staat in Downloads op Ivars pc) | 33523298 | 1:31, 1080x1920 | video 3 v5 (vanaf 8 s, 9% ingezoomd om het dashboard weg te snijden, koeler en donkerder gemaakt) |
| pexels_19057954_treinraam.mp4 | 19057954 | 0:15, 1080x1920 | kandidaat voor "boss texted" |
| pexels_19057951_treinraam.mp4 | 19057951 | 0:13, 720x1280 | kandidaat voor "boss texted" |

Video 3 v5 bouwen: ffmpeg met de stockvideo als onderlaag, de doorzichtige paneelframes (ch/%04d.png uit de v3-bouw) erover en het geluid van v4.
