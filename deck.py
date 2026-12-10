"""Draw a random 10-card Dominion kingdom from the user's Dominion Online pool.

Usage: python deck.py [card type]
"""
import json
import random
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

CARDS = json.loads((Path(__file__).parent / "cards.json").read_text(encoding="utf-8"))

ALIASES = {
    "action": "Action", "akce": "Action", "akcni": "Action",
    "attack": "Attack", "utok": "Attack", "utocna": "Attack", "utocne": "Attack",
    "reaction": "Reaction", "reakce": "Reaction",
    "treasure": "Treasure", "poklad": "Treasure", "penize": "Treasure",
    "victory": "Victory", "vitezna": "Victory", "vitezne": "Victory", "body": "Victory", "vitezstvi": "Victory",
    "duration": "Duration", "trvani": "Duration", "trvajici": "Duration",
    "gathering": "Gathering", "sber": "Gathering", "sberna": "Gathering",
}

CZ = {"Action": "akce", "Attack": "útok", "Reaction": "reakce", "Treasure": "poklad",
      "Victory": "vítězná", "Duration": "trvání", "Gathering": "sběr"}


def norm(s):
    s = unicodedata.normalize("NFKD", s.strip().lower())
    return "".join(ch for ch in s if not unicodedata.combining(ch))


def main():
    arg = " ".join(sys.argv[1:]).strip()
    required = None
    if arg:
        key = norm(arg)
        if key.endswith("s") and key[:-1] in ALIASES:  # "attacks" -> "attack"
            key = key[:-1]
        required = ALIASES.get(key)
        if not required:
            print(f"Neznámý typ karty: '{arg}'.")
            print("Dostupné typy: " + ", ".join(f"{en} ({cz})" for en, cz in CZ.items()))
            sys.exit(1)

    if required:
        first = random.choice([c for c in CARDS if required in c["types"]])
        rest = random.sample([c for c in CARDS if c is not first], 9)
        kingdom = [first] + rest
    else:
        kingdom = random.sample(CARDS, 10)

    # Official rule: Colony/Platinum if a randomly chosen ("first drawn") card is from Prosperity.
    decider = random.choice(kingdom)
    colony = decider["expansion"] == "Prosperity"
    n_prosp = sum(c["expansion"] == "Prosperity" for c in kingdom)

    kingdom.sort(key=lambda c: (c["cost"], c["name"]))
    print("KINGDOM (10 karet)")
    print(f"{'Karta':<20} {'Cena':>4}  {'Typy':<26} Expanze")
    for c in kingdom:
        exp = c["expansion"] + (" (jen 1. edice)" if c.get("firstEditionOnly") else "")
        print(f"{c['name']:<20} {'$' + str(c['cost']):>4}  {', '.join(c['types']):<26} {exp}")
    print()
    if required:
        print(f"Povinný typ: {required} ({CZ[required]}), splněno")
    print(f"Colony + Platinum: {'ANO' if colony else 'NE'}  "
          f"(karet z Prosperity: {n_prosp}/10, rozhodla karta {decider['name']})")


if __name__ == "__main__":
    main()
