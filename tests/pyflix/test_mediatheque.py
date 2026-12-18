import pytest
from pyflix.mediatheque import TvShow, DuplicateEpisodeError


def test_create_show():
    show = TvShow("One piece")

    assert show.name == "One Piece"
    assert show.episodes == []

def test_add_episode():
    show = TvShow("One piece")
    show.add_episode("Episode 1", 1, 2)

    assert len(show.episodes) == 1
    assert show.episodes[0].title == "Episode 1"

def test_duplicate_episode_must_raise():
    show = TvShow("One piece")
    show.add_episode("Episode 1", 1, 2)

    with pytest.raises(DuplicateEpisodeError):
        show.add_episode("Episode 1", 1, 2)
