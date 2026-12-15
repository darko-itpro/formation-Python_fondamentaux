# A Python Training - fundamentals

This repository is meant fot my trainings.

A [github documentaion](https://darko-itpro.github.io/formation-Python_fondamentaux/en/) is available.

[![License](https://img.shields.io/github/license/darko-itpro/training-python.svg?style=plastic)](https://github.com/darko-itpro/training-python/blob/master/LICENSE)
[![Static Badge](https://img.shields.io/badge/Github-Documentation-blue?logo=github)](https://darko-itpro.github.io/formation-Python_fondamentaux/en/)

## Download the project

Depending on your skills and the tools available to you, you can either clone the project or download it as an archive.

The project can be placed in any directory structure you choose on your hard drive (except any cloud-synchronized as they randomly delete _unused_ files)

## Project Structure

This is a training project. Therefore, its structure does not follow the conventional structure of a Python project. The directory structure is as follows:

 * `assets`: contains files needed for file browsing and manipulation.
 * `demos`: is a package containing demonstration and illustrative files. This package also contains Tkinter examples.
 * `docs`: documentation currently created using [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).
 * `exos`: is your working directory. It is intended to hold the code you will produce during the course and allow you to find it in this single location.
 * `src`: _normally_ contains the application’s source code, but for the purposes of this training project, it contains _support_ code for the exercises.

## Setting Up the Development Environment

If you are learning about the project through a training course, refer to [the documentation detailing how to set up the development environment](https://darko-itpro.github.io/formation-Python_fondamentaux/en/workspace/).

If you are setting up your environment from scratch, the steps are summarized below.

Here are the steps to follow to set up the environment. These steps do not cover the IDE. You’ll find details on that below.

- Make sure you have a recent version of [Python](https://www.python.org) available in your PATH. Ideally, you should be using the latest or second-to-latest version of Python.
- Create and activate a virtual environment. If needed, follow [the venv documentation](https://docs.python.org/fr/3/library/venv.html). Once created, activate it.
- Update `pip` with `pip install --upgrade pip`.
- Install the projects in editable mode with `pip install -e .`.
- Install the dev dependencies with `pip install --group dev`.

You’re ready to go.
