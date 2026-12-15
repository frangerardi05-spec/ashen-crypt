"""The Game class: the state of one game and its commands.

Module 4 of the plan. Golden rule: this file never calls print() or input().
Game receives a command as text and returns the answer as text, so the same
class works in the terminal (cli.py) and on the web (app.py).
"""

# TODO: Create Game(hero, dungeon, seed=None) with self.rng = random.Random(seed).
# TODO: Write handle(command) that dispatches with a dictionary, not if/elif.
# TODO: Add the commands look, go, attack, take, use, inventory, stats, help, quit.
# TODO: Add is_over() and a final summary (turns, level, gold, enemies defeated).
# TODO (Module 6): add the save and load commands.
# TODO (Module 7): build a RunSummary dataclass when the game ends.
