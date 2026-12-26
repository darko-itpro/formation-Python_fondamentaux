# Setting Up the Environment

The content of this training course is intended for participants who may not be familiar with Python but who already have a basic understanding of software development.

## Download the project sources

From the GitHub page, download the [Python Fundamentals](https://github.com/darko-itpro/formation-Python_fondamentaux) project. Depending on your Git skills, you can either clone the project or download it as a ZIP archive.

## Getting Started

For the first exercises, we'll use the [Thonny](https://thonny.org/) environment. It is written in Python and can be installed either as a complete package (see the beginner's approach) or as a dependency (see the slightly less beginner-friendly approach).

### Beginner's approach

You can download Thonny from the project's [home page](https://thonny.org/). This way, you'll install a ready-to-use package that already includes an interpreter.

You'll be ready to tackle the first exercises. You'll find launchers in the usual locations for your system.

### An Approach for More Experienced Users

Since Thonny is written in Python, if you already have a Python interpreter, you can install it as a dependency. However, you’ll need to install it in a virtual environment.

For this approach, there are two steps:

 * Create [a working environment](#python-interpreter)
 * Activate [the virtual environment](#virtual-environment)
 * Install Thonny using the command `pip install thonny`

You can then launch Thonny in a terminal using the command:

```bash
python -m thonny
```

## Environment Setup

### The Python Interpreter

You must have the [Python](https://www.python.org) interpreter installed on your computer. For this training, install an official version from [the Python Foundation](https://www.python.org) if you are using Windows or macOS, or the version available in your package repository if you are using Linux.

The course is designed for all maintained versions of Python (see the [version status](https://devguide.python.org/versions/)) and a version of `pip` >= 26.2.

Python and its dependencies must be in the PATH. You can verify that everything is working properly in a terminal or command prompt by running commands such as (for Windows):

```
python --version
pip --version
```

or (for MacOS or Linux) :

```
python3 --version
pip3 --version
```

### Virtual environments

It is advisable to work in a virtual environment.

A virtual environment allows you to isolate the project environment from your system environment. This helps to avoid dependency conflicts and makes it easier to run Python programs regardless of the interpreter version.

Creating a virtual environment is not essential for this course, particularly if you are using a machine dedicated to the course.

If you need information on how to create and use them, you can consult [the documentation](https://docs.python.org/fr/3/library/venv.html).

To create the virtual environment, open a command prompt (on Windows, use the DOS prompt) and navigate to the root of the project. Run the command:

```bash
python3.15 -m venv .venv
```

You will then need to activate the virtual environment. The command for doing this depends on your system; [please refer to the documentation](https://docs.python.org/fr/3/library/venv.html#how-venvs-work).

## Installing dependencies

### General principle

It is assumed that you are working in a virtual environment. When you install dependencies, these will only be recognized by the active environment.

[pip](https://pypi.python.org/pypi/pip) is the standard dependency manager that will allow you to install the dependencies required for this project.

**Please note**: `pip` uses dedicated ports to communicate with the repositories. If you are behind a firewall, you will need to [configure the proxy](https://pip.pypa.io/en/stable/user_guide/#using-a-proxy-server).

Start by updating `pip` using:

```bash
pip install --upgrade pip
```

You can install a specific dependency using the command

```shell
pip install thonny
```

This command installs the `thonny` dependency.

### Dependencies at the start of the course

At the start of the course, you will only need one or two dependencies, which you will install manually. These are:

 * `Thonny` (if you opt for [the less beginner-friendly approach](#less-beginner-friendly-approach))
 * `pytest` for [the introduction to testing](activities/basics/tests.md)

### Project dependencies

Since autumn 2026, this project has been brought into line with current standards. The dependencies are described in the `pyproject.toml` file. You will need to run two commands:

```bash
pip install -e .
pip install --group dev
```

In the `pyproject.toml` file, dependencies are declared in three _groups_: the
so-called _prod_ dependencies (those essential to the project) and the so-called _dev_ dependencies. There is also a group dedicated to dependencies for the documentation.

The first line installs the dependencies essential to the project whilst setting the project to editable mode. The second line adds the development dependencies.

**For illustration purpose**, the project retains the `requirements.txt` file, which was the traditional way of listing dependencies. This file is no longer maintained. You can still use it with the command:

```shell
pip install -r requirements.txt
```

## Development environments

Python does not require any specific IDE; you are free to use whichever environments you wish. However, the recommended environments are:

 * [PyCharm](https://www.jetbrains.com/fr-fr/pycharm/)
 * [Visual Studio Code](https://code.visualstudio.com/).

PyCharm is an IDE specifically designed for Python, so it includes a number of tools. PyCharm is available in both a licensed version and a Community edition; the latter, which is free and fully featured, is perfectly suitable for training purposes.

VS Code requires the installation of a plug-in to support Python.
