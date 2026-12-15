"""Characters of the game: Character, Hero, Enemy and their subclasses.

Modules 1 and 2 of the plan.
"""

# --- Module 1: classes and objects --------------------------------------
# TODO: Write the Character class (name, max_hp, attack, a "private" _hp).
#       Add a docstring to the class and to every method.
# TODO: Add a read-only `hp` property (rat.hp = 100 must raise AttributeError).
# TODO: Add is_alive(), take_damage(amount), attack_target(target) and heal(amount).
#       heal() must never go above max_hp and returns the HP actually recovered.
# TODO: Add __str__ and __repr__.
# TODO: Add a class attribute `created` that counts every Character created.

# --- Module 2: inheritance, polymorphism and abstract classes -----------
# TODO: Create Hero(Character) with level, xp, gold and gain_xp(amount).
# TODO: Create the hero classes Warrior, Rogue and Mage (use super()).
# TODO: Create the abstract class Enemy(Character, ABC) with an abstract act(hero).
# TODO: Create Goblin, Skeleton and CryptLord, each with its own act().

# --- Module 3: composition -----------------------------------------------
# TODO: Give Hero an `inventory` and an `equipped_weapon`, plus equip() and use().
# TODO: Make attack_power a @property that adds the weapon bonus.

# --- Module 6: JSON ------------------------------------------------------
# TODO: Add to_dict() and a @classmethod from_dict() to every class.
