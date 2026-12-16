

def is_viewed(episode:list) -> bool:
    return len(episode) > 3 and bool(episode[3])

if __name__ == "__main__":
    episode_viewed = ["The new Project", 1, 98, True]
    episode_not_viewed = ['Installing the softwares', 2, 42, False]

    print("episode vu" if is_viewed(episode_viewed) else "episode NON vu")
    print("episode vu" if is_viewed(episode_not_viewed) else "episode NON vu")
