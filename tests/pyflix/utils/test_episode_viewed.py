from pyflix.episode_utils import is_viewed

def test_episode_viewed():
    episode = {"title": "The Conjugal Configuration", "duration": 20, "viewed": True}
    assert is_viewed(episode) is True

def test_episode_is_not_viewed():
    episode = {"title": "The Conjugal Configuration", "duration": 20, "viewed": False}
    assert is_viewed(episode) is False

def test_episode_is_viewed_as_count():
    episode = {"title": "The Conjugal Configuration", "duration": 20, "viewed": 3}
    assert is_viewed(episode) is True

def test_episode_is_not_viewed_as_count():
    episode = {"title": "The Conjugal Configuration", "duration": 20, "viewed": 0}
    assert is_viewed(episode) is False

def test_episode_is_viewed_with_year():
    episode = {"title": "The Conjugal Configuration", "duration": 20, "viewed": 3, "year": 2019}
    assert is_viewed(episode) is True

def test_episode_is_not_viewed_without_view():
    episode = {"title": "The Conjugal Configuration", "duration": 20}
    assert is_viewed(episode) is False

def test_episode_is_not_viewed_without_view_with_year():
    episode = {"title": "The Conjugal Configuration", "duration": 20, "year":2018}
    assert is_viewed(episode) is False
