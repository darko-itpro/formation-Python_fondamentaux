
def is_viewed(episode:dict) -> bool:
    return "viewed" in episode and bool(episode["viewed"])


def episodes_duration(episodes:list, episode_duration:int) -> int:
    return len(episodes) * episode_duration


def evening_playlist(episodes:list, remaining_time:int, episode_duration:int) -> list:
    return episodes[:remaining_time // episode_duration]
