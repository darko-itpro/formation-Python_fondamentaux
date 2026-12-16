from pprint import pprint

import pyflix.datasource as ds
import pyflix.episode_utils as eu

episode_duraiton = 23
bbt_s12 = ds.get_season()

print(eu.episodes_duration(bbt_s12, episode_duraiton))

pprint(eu.evening_playlist(bbt_s12, 120, episode_duraiton))

playlist = bbt_s12.copy()

print(playlist.pop(0))

print(eu.episodes_duration(playlist, episode_duraiton), eu.episodes_duration(bbt_s12, episode_duraiton))

print(id(playlist) == id(bbt_s12))
print(playlist is bbt_s12)