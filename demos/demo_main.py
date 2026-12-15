episode_viewed = ["The new Project", 1, 98, True]
episode_not_viewed = ['Installing the softwares', 2, 42, False]

import demos.episode_utils
print(demos.episode_utils.is_viewed(episode_viewed))

from demos import episode_utils
print(episode_utils.is_viewed(episode_not_viewed))

import exos.exo_04 as eu
print("before lazy")
print("- ", eu.is_viewed(episode_viewed))


# network = get_network()
#
# if network:
#     import ws_utils as datasource
# else:
#     import local_cache as datasource
#
# datasource.save(data)










