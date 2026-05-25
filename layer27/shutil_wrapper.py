# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import shutil as pyshutil

from .os_wrapper import os

from .coding import to_unicode

from .encodings import DEFAULT_ENCODING_LAYER27


class shutil:

	encoding = DEFAULT_ENCODING_LAYER27


	@staticmethod
	def copy(src, dst):
		pyshutil.copy(
			to_unicode(src, shutil.encoding),
			to_unicode(dst, shutil.encoding)
		)
		return dst

	@staticmethod
	def copy2(src, dst):
		pyshutil.copy2(
			to_unicode(src, shutil.encoding),
			to_unicode(dst, shutil.encoding)
		)
		return dst

	@staticmethod
	def copyfile(src, dst):
		pyshutil.copyfile(
			to_unicode(src, shutil.encoding),
			to_unicode(dst, shutil.encoding)
		)
		return dst

	@staticmethod
	def copytree(src, dst, symlinks=False, ignore=None):
		pyshutil.copytree(
			to_unicode(src, shutil.encoding),
			to_unicode(dst, shutil.encoding),
			symlinks,
			ignore
		)
		return dst

	@staticmethod
	def copymode(src, dst):
		pyshutil.copymode(
			to_unicode(src, shutil.encoding),
			to_unicode(dst, shutil.encoding)
		)
		return dst

	@staticmethod
	def copystat(src, dst):
		pyshutil.copystat(
			to_unicode(src, shutil.encoding),
			to_unicode(dst, shutil.encoding)
		)
		return dst

	@staticmethod
	def cp(src, dst):
		in_path = to_unicode(src, shutil.encoding)
		out_path = to_unicode(dst, shutil.encoding)
		if os.path.isfile(in_path):
			shutil.copyfile(in_path, out_path)
		else:
			shutil.copytree(in_path, out_path)
		return dst

	@staticmethod
	def rm(path, recurse=False):
		p = to_unicode(path, shutil.encoding)
		if os.path.isdir(p):
			if recurse:
				shutil.rmtree(p)
			else:
				os.rmdir(p)
		else:
			os.remove(p)
		return p

	@staticmethod
	def rmtree(
		path,
		ignore_errors=False,
		onerror=None
	):
		return pyshutil.rmtree(
			to_unicode(path, shutil.encoding),
			ignore_errors,
			onerror
		)

	@staticmethod
	def move(src, dst):
		pyshutil.move(
			to_unicode(src, shutil.encoding),
			to_unicode(dst, shutil.encoding)
		)
		return dst

	@staticmethod
	def rename(src, dst):
		os.rename(src, dst)
		return dst