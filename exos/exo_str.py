import pyflix.datasource as ds

def to_minutes(hours:int|str, minutes:int|str) -> int:
    return int(hours) * 60 + int(minutes)

if __name__ == '__main__':
    distance = 19.7
    duration = 6.892

    speed = distance / duration

    print("Ma vitesse est de {:.2f} m/s".format(speed))
    print(f"Ma vitesse est de {speed:.2f} m/s")

    print("----")

    episode_duraiton = 23
    episodes = 7

    total_duration = episode_duraiton * episodes

    start_time = to_minutes(*ds.get_start_time().split("h"))

    end_time = start_time + total_duration

    print("début à {}h{:02}".format(start_time // 60, start_time % 60))
    print('dodo à {}h{:02}'.format(end_time // 60, end_time % 60))

    print('dodo à {}h{:02}'.format(*divmod(end_time, 60)))

# Pour le fun en 1 ligne + une fonction :

    print('dodo à {}h{:02}'.format(
        *divmod(to_minutes(*ds.get_start_time().split("h")) + total_duration,
                60))
    )
