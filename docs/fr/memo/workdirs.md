# Python et l'accès aux répertoires

Lorsque vous écrivez un programme, vous pouvez avoir besoin d'accéder à des répertoires que ce soit 
pour collecter des données de travail, gérer des configurations, écrire des logs…

Historiquement, nous nous reposions sur le chemin du répertoire d'exécution ou du chemin vers le 
fichier d'entée. Ceci n'est pas possible avec une approche packagée. Il faut donc retrouver les 
chemins système et c'est ce que propose la lib [platformdirs](https://platformdirs.readthedocs.io/en/latest/).

`platformdirs` est dans les dépendances du `../../../pyproject.toml`.

## Utilisation

`platformdirs` propose un ensemble de fonctions qui retournent le chemin cocnerné spécifique à 
votre système. Ansi, un exemple d'usage pour indiquer le répertoire de logs sera le suivant :

```python
import platformdirs

log_dir = platformdirs.user_log_path('MyApp', 'appauthor') 
```

`log_dir` est un objet de type `Path` dont la valeur dépends du système :

 - Windows : `C:\Users\<User>\AppData\Local\appauthor\MyApp\Logs`
 - MacOs : `~/Library/Logs/MyApp`
 - Linux : `~/.local/state/MyApp/log`

Pour cette formation, vos besoins seront certainement limités à 

- `user_log_path()` pour le chemin des logs (chemins réels rappelés ci-dessus)
- `user_data_path()` pour les fichiers créés par l'app (voir le fichier `pyflix.settings`).

## Documentation

La lib propose [une page de documentation](https://platformdirs.readthedocs.io/en/latest/platforms.html) 
détaillant touts les chemins prise en charge et leur chemin en fonction du système. Cette page est 
utile pour retrouver vos fichiers ou savoir où les placer.  
