
def is_viewed(episode:dict) -> bool:
    try:
        return bool(episode["viewed"])
    except KeyError:
        return False


def episodes_duration(episodes:list, episode_duration:int) -> int:
    return len(episodes) * episode_duration


def evening_playlist(episodes:list, remaining_time:int, episode_duration:int) -> list:
    return episodes[:remaining_time // episode_duration]


def first_unseen_episode_index(show: list[dict]) -> int:
    for index, episode in enumerate(show):
        if not is_viewed(episode):
            return index


def get_playlist_from(show: list[dict]) -> list[dict]:
    return show[first_unseen_episode_index(show):]
