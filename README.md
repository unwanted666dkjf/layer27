# layer27

layer27 — a small Python package for writing code compatible with both Python 2.7 and Python 3.x. It is not related to six. The package provides name aliases and additional modules that add Python 3–style functionality to Python 2.

## Features
- Name aliases that let you write code that works on both Python 2.7 and Python 3.x (e.g., text, byte, eval_func, etc...).
- Backport-like modules that implement Python 3 behaviour in Python 2 for:
  - extra decorators;
  - extra string utils;
  - platform specific constants

## Installation
Use a virtual environment when possible.


From source:
```
git clone <repository>
cd layer27
python setup.py install
```
