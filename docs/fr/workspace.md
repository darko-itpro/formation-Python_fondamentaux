# Préparation de l'environnement

Le contenu de cette formation est destiné à un public ne connaissant pas forcément Python, mais ayant déjà des bases en développement.

## Récupérez les sources du projet

À partir de la page GitHub, récupérez le projet 
[Python, les fondamentaux](https://github.com/darko-itpro/formation-Python_fondamentaux). En fonction de vos compétences Git, vous pouvez soit cloner le projet soit le récupérer sous forme d'une archive zip.

## Les premiers pas

Les premiers pas se feront, pour les premiers exercices, à l'aide de l'environnement [Thonny](https://thonny.org/). Celui-ci est écrit en Python, il peut être installé soit sous forme d'un package complet (voir l'approche débutant) soit sous forme d'une dépendance (voir approche un peu moins débutant). 

### Approche débutant

Vous pouvez le télécharger Thonny à partir de [la page d'accueil](https://thonny.org/) du projet. De cette manière, vous installez un package prêt à l'emploi qui contient déjà un interpréteur.

Vous serez prêts pour les premiers exercices. Vous retrouverez des lanceurs aux endroits habituels en fonction de votre système.

### Approche moins débutant

Thonny étant écrit en Python, si vous disposez déjà d'un interpréteur, vous pouvez l'installer en tant que dépendance. Cependant, il sera nécessaire de l'installer dans un environnement virtuel.

Pour cette approche, vous avez donc deux étapes :

 * Créer [un environnement de travail](#linterpreteur-python)
 * Activez [l'environnement virtuel](#environnement-virtuel)
 * Installez Thonny par l'instruction `pip install thonny`

Vous pourrez par la suite lancer Thonny dans un terminal par la commande :

```bash
python -m thonny
```

## Configuration de l'environnement

### L'interpréteur Python

Vous devez avoir l'interpréteur [Python](https://www.python.org) sur votre poste. Pour la formation, installez une version officielle de [la fondation Python](https://www.python.org) si vous êtes sous Windows ou MacOS ou la version disponible dans vos paquets si vous êtes sous Linux.

La formation est prévue pour toutes les versions de Python maintenues (voir le [statut des versions](https://devguide.python.org/versions/)) et une version de `pip`>= 26.2

Python ainsi que les dépendances doivent être dans le PATH. Vous pouvez vérifier le bon fonctionnement dans un terminal/invite de commande par les instructions du type (pour Windows) :

```
python --version
pip --version
```

ou (pour MacOS ou Linux) :

```
python3 --version
pip3 --version
```

### Environnement virtuel

Il est conseillé de travailler dans un environnement virtuel.

Un environnement virtuel permet d'isoler l'environnement du projet de votre environnement système. Il permet ainsi d'éviter les conflits de dépendance et facilite l'exécution des programmes Python indépendamment des versions de l'interpréteur.

Créer un environnement virtuel n'est pas indispensable dans le cadre de cette formation en particulier si vous utilisez une machine dédiée à la formation.

Si vous avez besoin d'information sur leur création et utilisation, vous pouvez consulter [la documentation](https://docs.python.org/fr/3/library/venv.html).

Pour créer l'environnement virtuel, ouvrez une invite de commande (sous Windows, préférez le dos) et placez-vous à la racine du projet. Exécutez la commande :

```bash
python3.15 -m venv .venv
```

Vous devrez ensuite activer l'environnement virtuel. Pour cela, la commande dépends de votre système, [référez-vous à la documentation](https://docs.python.org/fr/3/library/venv.html#how-venvs-work).

## Installation de dépendances

### Principe général

Il est entendu que vous travaillez dans un environnement virtuel. Lorsque vous installerez des dépendances, celles-ci ne seront connues que de l'environnement actif.

[pip](https://pypi.python.org/pypi/pip) est le gestionnaire de dépendances standard qui va vous permettre d'installer les dépendances nécessaires à ce projet.

**Attention** : `pip` utilise des ports dédiés pour communiquer avec les dépôts. Si vous êtes derrière un Firewall, il sera nécessaire [de lui communiquer le proxy](https://pip.pypa.io/en/stable/user_guide/#using-a-proxy-server).

Commencez par mettre à jour `pip` par :

```bash
pip install --upgrade pip
```

Vous pouvez installer une dépendance spécifique avec l'instruction
```shell
pip install thonny
```

Cette commande permet d'installer la dépendance `thonny`.

### Les dépendances en début de formation

En début de formation, vous n'aurez besoin que d'une ou deux dépendances que vous installerez à la main. Il s'agira de :

 * `Thonny` (si vous optez pour [l'approche moins débutant](#approche-moins-debutant))
 * `pytest` pour [l'introduction aux tests](activities/basics/tests.md)

### Les dépendances de projet

Depuis l'automne 2026, ce projet s'est adapté aux normes en vigueur. Les dépendances sont décrites dans le fichier `pyproject.toml`. Il faudra exécuter deux instructions :

```bash
pip install -e .
pip install --group dev
```

Dans le fichier `pyproject.toml`, les dépendances sont déclarées en trois _groupes_ : les 
dépendances dites _de prod'_ (celles indispensables au projet) et les dépendances dites _de dev'_. Il y a également un groupe dédié aux dépendances pour la _doc_.

La première ligne installe les dépendances indispensables au projet tout en installant le projet en 
mode éditable. La seconde complète avec les dépendances de développement.

**À titre d'illustration**, le projet conserve le fichier `requirements.txt` qui était la manière 
historique de référencer les dépendances. Ce fichier n'est plus maintenu. Vous pouvez tout de même 
l'utiliser avec la commande :

```shell
pip install -r requirements.txt
```

## Environnements de développement
Python ne nécessite aucun IDE en particulier, vous êtes libres d'utiliser les environnements que vous souhaitez. Cependant, les environnements conseillés sont :  

 * [PyCharm](https://www.jetbrains.com/fr-fr/pycharm/)
 * [Visual Studio Code](https://code.visualstudio.com/).

PyCharm est un environnement dédié à Python, il intègre donc un certain nombre
d'outils. PyCharm existe en version licenciée ou Community, cette dernière,
gratuite et complète, convient amplement à la formation.

VS Code nécessite l'installation d'un plug-in pour la prise en charge de
Python.
