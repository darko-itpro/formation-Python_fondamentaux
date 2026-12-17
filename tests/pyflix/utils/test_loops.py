from pyflix.episode_utils import first_unseen_episode_index, get_playlist_from


def test_find_first_unseen_index():
    show = [{'title': 'The Conjugal Configuration', 'duration': 20, 'viewed': True},
            {'title': 'The Wedding Gift Wormhole', 'duration': 21, 'viewed': True},
            {'title': 'The Procreation Calculation', 'duration': 20, 'viewed': False},
            {'title': 'The Tam Turbulence', 'duration': 19},
            {'title': 'The Planetarium Collision', 'duration': 19, 'viewed': False},
            ]

    assert first_unseen_episode_index(show) == 2

def test_find_first_unseen_index_for_none_viewed():
    show = [{'title': 'The Conjugal Configuration', 'duration': 20, 'viewed': False},
            {'title': 'The Wedding Gift Wormhole', 'duration': 21, 'viewed': True},
            {'title': 'The Procreation Calculation', 'duration': 20, 'viewed': False},
            {'title': 'The Tam Turbulence', 'duration': 19},
            {'title': 'The Planetarium Collision', 'duration': 19, 'viewed': False},
            ]

    assert first_unseen_episode_index(show) == 0

def test_get_playlist_from_second_episode():
    show = [{'title': 'The Conjugal Configuration', 'duration': 20, 'viewed': True},
            {'title': 'The Wedding Gift Wormhole', 'duration': 21, 'viewed': True},
            {'title': 'The Procreation Calculation', 'duration': 20, 'viewed': False},
            {'title': 'The Tam Turbulence', 'duration': 19},
            {'title': 'The Planetarium Collision', 'duration': 19, 'viewed': False},
            ]

    playlist = get_playlist_from(show)
    assert len(playlist) == 3
    assert playlist[0]['title'] == 'The Procreation Calculation'

