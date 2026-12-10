---
name: dominiondeck
description: Vylosuje náhodné království 10 karet pro Dominion Online (z karet dostupných v uživatelově předplatném) a řekne, jestli zapnout Colony a Platinum. Volitelný argument je typ karty, který v království musí být aspoň jednou (např. Attack/útok, Duration/trvání, Reaction, Treasure, Victory). Použij, když uživatel napíše /dominiondeck nebo chce náhodný deck/kingdom do Dominionu.
argument-hint: "[typ karty]"
---

# Dominion deck

1. Spusť losovací skript (argument předej tak, jak ho uživatel napsal; bez argumentu nic nepřidávej):

   ```
   python "<adresář tohoto skillu>/deck.py" $ARGUMENTS
   ```

2. Výsledek ukaž uživateli česky jako tabulku: karta, cena, typy, expanze. Pod ni dej výrazně řádek **Colony + Platinum: ANO/NE**. Pokud byl zadán typ, zmiň, že je splněný.
   - Karty nepřelosovávej a neměň. Losování dělá jen skript.
   - Když skript vypíše „Neznámý typ karty“, ukaž uživateli seznam dostupných typů a nic dalšího nelosuj.
   - Karty označené „jen 1. edice“ jsou ve hře normálně k výběru přes Select Kingdom Cards, jen se nedostanou do automatche.

3. Nakonec přidej jednu až dvě krátké věty o tom, čím je království zajímavé: silná kombinace, chybějící +Buy, +Actions, trashing nebo ochrana proti útokům a podobně. Ber v potaz Colony/Platinum.

Data karet jsou v `cards.json` vedle skriptu (276 karet z dominion.games → My Table → Select Kingdom Cards, staženo 2026-12-11). Když se pool karet změní, je potřeba tenhle soubor aktualizovat.
