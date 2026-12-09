# Rappel sur le modèle objet que nous utiliserons.

## Le modèle simple
Pour la partie objet, nous allons travailler sur ce modèle objet destiné à gérer une notion de
*série télévisée*. Ce modèle se veut didactique, il n'est donc pas exhaustif pour ce type de gestion
mais couvre tout ce qui sera abordé pendant la formation.

```mermaid
classDiagram
    direction LR
    class TvShow{
        +name : String
        +episodes : Episode[*] 
        +add_episode(title : String, season_number : Integer, number : Integer, duration : Integer = None, year : Integer = None)
    }
    class Episode{
        +title : String
        +number : Integer
        +season_number : Integer
        +duration=None : Integer
        +year=None : Integer
    }
    TvShow "1" --> "*" Episode : "Contient"
```

Ce diagramme ne décrit cependant pas les constructeurs. Ceux-ci doivent être :
```python
TvShow(name:str)
Episode(title:str, season_number:int, number:int, duration:int=None, year:int=None)
```
Notez que les attributs ne sont pas forcément attendus comme paramètres du constructeur et que leur 
ordre dans le diagramme et en tant que paramètres du constructeur peuvent n'avoir aucun rapport 
entre eux.

Une implémentation est présente dans le fichier `src/pyflix/mediatheque`. Mais elle est incomplète.

## Exercice

Vous allez compléter la classe `TvShow`. Pour cela :

 * Complétez l'initialiseur comme décrit ci-dessus.
 * Ajoutez le contenu de la méthode `add_epiosode()` selon la déscription du diagramme. Cette 
   méthode doit ajouter un épisode à la liste de l'attribut `episodes`.

Essayez d'avoir une approche dirigée par les tests
