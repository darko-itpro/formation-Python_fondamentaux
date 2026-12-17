from pprint import pprint
import pyflix.datasource as ds

import pyflix.episode_utils as eu


season = ds.get_season('The Big Bang Theory', "Sheldon Cooper")

first_unseen_index = eu.first_unseen_episode_index(season)

playlist = eu.get_playlist_from(season)

time_remaining = 120

while playlist[0]["duration"] <= time_remaining:
    episode = playlist.pop(0)
    print(episode["title"])
    time_remaining = time_remaining - episode["duration"]
    episode["viewed"] = True

print('-----')

pprint(season[first_unseen_index:])