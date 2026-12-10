# dominiondeck

Claude Code skill, který vylosuje náhodné království 10 karet pro **Dominion Online** (dominion.games) z karet dostupných v Core předplatném a řekne, jestli zapnout **Colony + Platinum**.

## Použití
```
/dominiondeck            # 10 náhodných karet
/dominiondeck Attack     # aspoň 1 karta daného typu (funguje i česky: útok, trvání, reakce, poklad, vítězná, sběr, akce)
```

Skript jde pustit i samostatně: `python deck.py [typ]`

## Instalace
Naklonuj repo do `~/.claude/skills/dominiondeck`.

## Soubory
- `SKILL.md`: instrukce pro Claude
- `deck.py`: losování (Python 3, jen standardní knihovna)
- `cards.json`: 276 karet království (cena, typy, expanze, pool level), staženo z dominion.games → My Table → Select Kingdom Cards dne 2026-12-11. Karty s `firstEditionOnly` jsou ve hře jen pro ruční výběr.

Colony/Platinum se řídí oficiálním pravidlem: náhodně vybraná karta z království (ta „první vylosovaná“) je z Prosperity.
