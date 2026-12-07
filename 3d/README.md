# Kartička Noční čtvrtmíle pro 3D tisk

Rozměr 76 × 46 × 2,2 mm. Podložka je silná 1,4 mm a nápisy, rámeček i QR kód z ní vystupují o 0,8 mm. V levém horním rohu je otvor na klíčenku.

| Soubor | K čemu |
|---|---|
| `karta-nocni-ctvrtmile.stl` | celá kartička v jednom kuse |
| `karta-podlozka.stl` + `karta-napisy.stl` | dva díly pro tisk ve dvou barvách (vlož oba najednou, zůstanou na sobě) |
| `karta-nocni-ctvrtmile.3mf` | oba díly v jednom souboru, stačí každému přiřadit barvu |
| `karta3d.py` | skript, který soubory vytvoří |

## Tisk
- Tiskni naležato, vrstva 0,2 mm (u QR kódu klidně 0,12–0,16 mm), tryska 0,4 mm, bez podpor.
- **QR kód se načte jen tehdy, když je ve dvou barvách.** Světlá podložka a tmavé nápisy.
- Při tisku z jedné cívky vlož výměnu filamentu ve výšce **1,4 mm**. V PrusaSliceru a Bambu Studiu klikni pravým na posuvník vrstev a zvol „Přidat změnu barvy“; v Cuře je na to plugin „Filament Change“.
- QR kód vede na https://kamen006.github.io/nocni-ctrvrmile/

## Velká verze bez QR kódu
`karta-velka.stl` (celá), `karta-velka.3mf` a `karta-velka-podlozka.stl` + `karta-velka-napisy.stl` (dvě barvy).
Rozměr 100 × 60 × 2,9 mm: podložka 2,000 mm, nejvyšší bod (písmena) 2,900 mm. Velký nápis má 9 mm, adresa 4,6 mm.
Jde vytisknout i z jedné barvy. Pro dvoubarevný tisk vlož výměnu filamentu ve výšce **2,0 mm**. Vytváří ji skript `karta3d-velka.py`.
