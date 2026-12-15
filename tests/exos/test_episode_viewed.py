from exos.exo_04 import is_viewed

def test_is_viewed():
    assert is_viewed(["The new Project", 1, 98, True]) is True

def test_is_not_viewed():
    assert is_viewed(['Installing the softwares', 2, 42, False]) is False
