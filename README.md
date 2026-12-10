# Noční čtvrtmíle

3D simulátor drag racingu v prohlížeči. Založ si tým, vylepšuj auta, vozi je vozíkem, kamionem a letadlem po 29 městech světa a vyhrávej ligy.

**Hrát:** otevři `index.html` v prohlížeči (nebo zapni GitHub Pages).

## Ovládání
- `W` / `↑` plyn · `S` / `↓` brzda · `A` `D` řízení
- `Mezerník` burnout → přistavit → pustit spojku na zelenou
- `E` / `Shift` řadit nahoru · `Q` / `Ctrl` dolů · `N` nitro · `C` kamera · `M` zvuk
- **Herní ovladač:** RT plyn, LT brzda, páčka řízení, A burnout/start, RB/X řadit nahoru, LB dolů, Y nitro. V menu D-pad/páčka pohyb, A potvrdit, B zpět, LB/RB záložky. Ovladač i vibruje.
- Funguje i dotykové ovládání.

## Co hra umí
- 27 aut, tuning, lakovna a setup (stálý převod, tlak v pneu, launch control)
- Fyzika s prokluzem kol, přenosem hmotnosti a teplotou pneumatik
- Burnout, přistavení na start, startovní stromeček
- Časový lístek, telemetrie a rady trenéra po každé jízdě
- Vlastní tým, sponzoři, vozový park a cesty po 29 městech ve 20 zemích

Postup se ukládá do prohlížeče (localStorage). Grafika: Three.js.

## Účty
Při spuštění se můžeš zaregistrovat nebo přihlásit (přezdívka + heslo), nebo hrát bez účtu.
Každý účet má vlastní postup: peníze, auta, tým i trofeje. Účty se ukládají v prohlížeči, ve kterém hraješ (heslo je uložené jen jako otisk PBKDF2).

## Dílny a opotřebení
Každý závod auto opotřebí: burnout a prokluz ničí pneumatiky, nitro a turbo motor, ostré starty spojku a nárazy do svodidel karoserii. Opotřebené auto má menší výkon a přilnavost, a když se některý díl úplně zničí, auto nepojede.
V každém městě jsou tři dílny: opravna, pneuservis a tuningová dílna (díly a lakovna). Auto do nich odvezeš na vozíku v záložce **Dílny**, tam ho opravíš nebo vylepšíš a pak ho odvezeš zpátky na dráhu.
S tahačem s mobilní dílnou můžeš tunit a lakovat přímo v garáži.
