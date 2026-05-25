# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from __future__ import print_function
import os

import shutil


def clear():
	for root, dirs, files in os.walk(os.curdir):
		for f in files:
			if not (f.endswith('.pyc') or f.endswith('.pyo')):
				continue
			filepath = os.path.join(root, f)
			os.remove(filepath)
		for d in dirs:
			if not '__pycache__' in d:
				continue
			dirpath = os.path.join(root, d)
			shutil.rmtree(dirpath)


if __name__ == '__main__':
	clear()
