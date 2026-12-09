# Un modèle plus complet

Le modèle suivant reprends notre [modèle](modele_objet.md) et ajoute la classe `Playlist`.

```mermaid
classDiagram
    direction LR
    class TvShow{
        +name : str
        +episodes : Episode[*] 
        +add_episode(title, season_number, number, duration, year)
    }
    class Episode{
        +title : str
        +number : int
        +season_number : int
        +duration=None : int
        +year=None : int
    }
    class Playlist{
        +name : str
        +episodes : Episode[*] 
        +add_episode(Episode episode)
        +watch_next_episode()
    }
    TvShow "1" --> "*" Episode : "Contient"
    Playlist "*" --> "*" Episode
```

La classe `Playlist` est similaire à la classe `TvShow`. Après tout, il s'agit dans les deux cas de 
_conteneurs_. Le constructeur de `Playlist` est donc identique à celui de `TvShow`. La méthode 
`add_episode()` accepte un objet de type `Episode` car elle n'a pas les mêmes contraines : un 
épisode n'appartient pas nécessairement à une `PlyList`, il en est donc indépendant ce qui permet 
de passer un objet en argument.
