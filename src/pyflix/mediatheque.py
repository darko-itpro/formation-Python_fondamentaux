
class Episode:
    def __init__(self, title: str, season_number: int, number: int,
                 duration: int = None, year: int = None):
        self.title = title
        self.number = number
        self.season_number = season_number
        self.duration = duration
        self.year = year

        if self.number < 0:
            raise ValueError(f"The number cannot be negative, got {self.number}")

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, self.__class__):
            return False

        return self.number == other.number and self.season_number == other.season_number


class DuplicateEpisodeError(ValueError):
    pass

class TvShow:
    def __init__(self, name:str):
        self._episodes = []
        self.name = name.title()

    @property
    def duration(self):
        return sum([episode.duration for episode in self._episodes])

    @property
    def episodes(self):
        return self._episodes.copy()

    def add_episode(self, title: str, season_number: int, number: int,
                 duration: int = None, year: int = None):
        new_episode = Episode(title, season_number, number, duration, year)

        if new_episode in self._episodes:
            raise DuplicateEpisodeError(f"Episode {new_episode.title} already exists")

        self._episodes.append(new_episode)

if __name__ == "__main__":
    show = TvShow('One Piece')
    show.add_episode('Grand Line', 1, 2)
    print(show.episodes[0])
#    show.add_episode('Grand Line', 1, 2)

#    print(Episode('Grand Line', 1, 2) == Episode('Grand Line', 1, 2))
