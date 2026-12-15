"""A first "smoke test": it only checks that the package can be imported.

Run all the tests with:  pytest
In Module 5 you will add test_characters.py, test_items.py and test_game.py here.
"""

import ashen_crypt


def test_package_can_be_imported():
    assert ashen_crypt.__version__ == "0.1.0"
