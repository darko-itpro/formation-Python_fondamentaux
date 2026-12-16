from pyflix.episode_utils import episodes_duration, evening_playlist

def test_episodes_duration():
    episodes = ['The Conjugal Configuration',
                'The Wedding Gift Wormhole',
                'The Procreation Calculation',
                'The Tam Turbulence',
                'The Planetarium Collision',
                'The Imitation Perturbation',]

    assert episodes_duration(episodes, 10) == 60

def test_episodes_duration_without_episodes():

    assert episodes_duration([], 20) == 0

def test_evening_playlist():
    episodes = ['The Conjugal Configuration',
                'The Wedding Gift Wormhole',
                'The Procreation Calculation',
                'The Tam Turbulence',
                'The Planetarium Collision',
                'The Imitation Perturbation', ]

    episode_duration = 15

    evening_duration = 65

    playlist = evening_playlist(episodes, evening_duration, episode_duration)
    assert len(playlist) == 4
    assert playlist[0] == 'The Conjugal Configuration'
    assert playlist[-1] == 'The Tam Turbulence'

def test_evening_playlist_all_viewed():
    episode_duration = 15

    evening_duration = 65
    playlist = evening_playlist([], evening_duration, episode_duration)
    assert len(playlist) == 0

def test_evening_playlist_too_much_time():
    episodes = ['The Conjugal Configuration',
                'The Wedding Gift Wormhole',
                'The Procreation Calculation',
                'The Tam Turbulence',
                'The Planetarium Collision',
                'The Imitation Perturbation', ]

    episode_duration = 15

    evening_duration = 250

    playlist = evening_playlist(episodes, evening_duration, episode_duration)
    assert len(playlist) == 5
    assert playlist[0] == 'The Conjugal Configuration'
    assert playlist[-1] == 'The Imitation Perturbation'

