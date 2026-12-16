from exos.exo_04 import is_viewed

def test_is_viewed():
    assert is_viewed(["The new Project", 1, 98, True]) is True

def test_is_not_viewed():
    assert is_viewed(['Installing the softwares', 2, 42, False]) is False

def test_is_viewed_as_count():
    assert is_viewed(["The new Project", 1, 98, 5]) is True

def test_is_not_viewed_as_count():
    assert is_viewed(["The new Project", 1, 98, 0]) is False

def test_is_not_viewed_withour_viewed():
    assert is_viewed(['Installing the softwares', 2, 42]) is False
