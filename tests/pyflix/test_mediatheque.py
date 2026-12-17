from pyflix.mediatheque import TvShow

def test_create_show():
    show = TvShow("One piece")

    assert show.name == "One Piece"
    assert show.episodes == []

def test_add_episode():
    show = TvShow("One piece")
    show.add_episode("Episode 1", 1, 2)

    assert len(show.episodes) == 1
    assert show.episodes[0].title == "Episode 1"