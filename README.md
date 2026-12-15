# Ashen Crypt

A text-based dungeon crawler written in Python, built while learning object-oriented programming, testing, databases and data analysis.

> **Status:** work in progress. The game is being built module by module (see the roadmap below).

<!-- TODO (Module 9): add a "Play online" link here. -->
<!-- TODO (Module 10): add the CI badge here. -->

## The game

You choose a name and a hero class, explore the rooms of an old crypt, fight enemies turn by turn, collect weapons and potions, and win by defeating the Crypt Lord in the last room.

```text
You are in the Flooded Hall. Exits: north, east.
A Skeleton (HP 18) blocks the way.
> attack
You hit the Skeleton for 7 damage. Skeleton HP: 11
The Skeleton hits you for 4 damage. Your HP: 26/30
```

<!-- TODO (Module 4): add a screenshot or GIF of a real game. -->

## How to install

You need Python 3.11 or newer.

```bash
git clone https://github.com/frangerardi05-spec/ashen-crypt.git
cd ashen-crypt
python3 -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -e .
pip install -r requirements-dev.txt
```

Check that everything works:

```bash
python -c "import ashen_crypt"
pytest
```

## How to play

```bash
python cli.py
```

<!-- TODO (Module 4): list the commands (look, go, attack, take, use, inventory, stats, help, quit). -->

## Project structure

```text
ashen-crypt/
├── data/                  # game content in JSON (Module 6)
├── src/ashen_crypt/       # game logic (no print or input here)
│   ├── characters.py      # Character, Hero, Enemy and subclasses
│   ├── items.py           # Item, Weapon, Potion, Inventory
│   ├── world.py           # Room, Dungeon
│   ├── combat.py          # combat rules
│   ├── game.py            # Game: state and commands
│   ├── errors.py          # custom exceptions
│   ├── storage.py         # save and load games (JSON)
│   ├── scores.py          # high scores (SQLite)
│   └── stats.py           # statistics (pandas)
├── tests/                 # automated tests (pytest)
├── pages/                 # Streamlit pages: ranking and stats
├── cli.py                 # terminal version
└── app.py                 # web version (Streamlit)
```

## Roadmap

- [ ] Module 0: repository ready for GitHub
- [ ] Module 1: classes and objects
- [ ] Module 2: inheritance and polymorphism
- [ ] Module 3: composition, dataclasses and Enum
- [ ] Module 4: world and game loop (playable version, `v0.1.0`)
- [ ] Module 5: tests with pytest
- [ ] Module 6: save games and content in JSON
- [ ] Module 7: high scores with SQLite
- [ ] Module 8: statistics and balance with pandas
- [ ] Module 9: web version with Streamlit (`v0.2.0`)
- [ ] Module 10: type hints, linting, CI and release (`v1.0.0`)

<!-- TODO (Module 2): explain in two or three sentences why Hero and Enemy inherit from Character. -->
<!-- TODO (Module 8): add a "Balance notes" section. -->
<!-- TODO (Module 10): add "What I learned". -->

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
