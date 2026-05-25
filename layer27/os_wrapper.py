# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import os as pyos

from .coding import (
	to_unicode,
	decode_list,
	decode_tuple
)

from .aliases import zip_func

from .encodings import DEFAULT_ENCODING_LAYER27


class os:

	encoding = DEFAULT_ENCODING_LAYER27

	name = to_unicode(pyos.name, encoding)

	sep = to_unicode(pyos.sep, encoding)

	pathsep = to_unicode(pyos.pathsep, encoding)

	defsep = pathsep

	curdir = to_unicode(pyos.curdir, encoding)

	pardir = to_unicode(pyos.pardir, encoding)

	linesep = to_unicode(pyos.linesep, encoding)

	extsep = to_unicode(pyos.extsep, encoding)

	FileNotFoundError = OSError


	@staticmethod
	def getcwd():
		return to_unicode(pyos.getcwd(), os.encoding)

	@staticmethod
	def get_login():
		home_dir = pyos.path.expanduser('~')
		user = home_dir.split(pyos.sep)[-1]
		return to_unicode(user, os.encoding)

	@staticmethod
	def chdir(path=None):
		if path is None:
			path = os.getcwd()
		pyos.chdir(to_unicode(path, os.encoding))

	@staticmethod
	def getenv(varname, default=None):
		return to_unicode(pyos.getenv(varname, default), os.encoding)

	@staticmethod
	def putenv(key, value):
		pyos.putenv(
			to_unicode(key, os.encoding),
			to_unicode(value, os.encoding)
		)

	@staticmethod
	def unsetenv(key):
		pyos.unsetenv(to_unicode(key, os.encoding))

	@staticmethod
	def listdir(path=None):
		if path is None:
			path = os.getcwd()
		return decode_list(pyos.listdir(path), os.encoding)

	@staticmethod
	def mkdir(path, mode=0o777):
		pyos.mkdir(
			to_unicode(path, os.encoding),
			mode
		)

	@staticmethod
	def makedirs(
		path,
		mode=0o777
	):
		pyos.makedirs(to_unicode(path, os.encoding), mode)

	@staticmethod
	def rmdir(path):
		pyos.rmdir(to_unicode(path, os.encoding))

	@staticmethod
	def rename(src, dst):
		pyos.rename(
			to_unicode(src, os.encoding),
			to_unicode(dst, os.encoding)
		)

	@staticmethod
	def remove(path):
		pyos.remove(to_unicode(path, os.encoding))

	@staticmethod
	def stat(path):
		return pyos.stat(to_unicode(path, os.encoding))

	@staticmethod
	def chmod(path, mode):
		pyos.chmod(to_unicode(path, os.encoding), mode)

	@staticmethod
	def chown(path, uid, gid):
		pyos.chown(to_unicode(path, os.encoding), uid, gid)

	@staticmethod
	def utime(path, times=None):
		pyos.utime(to_unicode(path, os.encoding), times)

	@staticmethod
	def link(src, dst): # unix
		pyos.link(
			to_unicode(src, os.encoding),
			to_unicode(dst, os.encoding)
		)

	@staticmethod
	def symlink(
		src, dst,
		target_is_dir=False
	):  # unix
		pyos.symlink(
			to_unicode(src, os.encoding),
			to_unicode(dst, os.encoding),
			target_is_dir
		)

	@staticmethod
	def unlink(path):   # unix
		pyos.unlink(to_unicode(path, os.encoding))

	@staticmethod
	def system(command):
		return pyos.system(to_unicode(command, os.encoding))

	@staticmethod
	def walk(top, topdown=True, onerror=None, followlinks=False):
		for el in pyos.walk(
			to_unicode(top, os.encoding),
			topdown,
			onerror,
			followlinks
		):
			yield el
	
	@staticmethod
	def environ_get(varname, default=None):
		res = pyos.environ.get(varname, default)
		if res is None:
			return res
		return to_unicode(res, os.encoding)
	
	@staticmethod
	def environ_set(varname, value):
		pyos.environ[varname] = value


	class path:


		@staticmethod
		def join(path_, *paths):
			return to_unicode(
				pyos.path.join(path_, *paths),
				os.encoding
			)

		@staticmethod
		def split(path_):
			return decode_tuple(
				pyos.path.split(path_),
				os.encoding
			)
		
		@staticmethod
		def splitext(path_):
			return decode_tuple(
				pyos.path.splitext(path_),
				os.encoding
			)

		@staticmethod
		def dirname(path_):
			return os.path.split(path_)[0]

		@staticmethod
		def basename(path_):
			return os.path.split(path_)[-1]

		@staticmethod
		def expanduser(path_):
			return to_unicode(
				pyos.path.expanduser(path_),
				os.encoding
			)

		@staticmethod
		def abspath(path_):
			return to_unicode(
				pyos.path.abspath(path_),
				os.encoding
			)
		
		@staticmethod
		def realpath(path_):
			return to_unicode(
				pyos.path.realpath(path_),
				os.encoding
			)

		@staticmethod
		def exists(path_):
			return pyos.path.exists(to_unicode(path_, os.encoding))

		@staticmethod
		def isfile(path_):
			return pyos.path.isfile(to_unicode(path_, os.encoding))

		@staticmethod
		def isdir(path_):
			return pyos.path.isdir(to_unicode(path_, os.encoding))

		@staticmethod
		def isabs(path_):
			return pyos.path.isabs(to_unicode(path_, os.encoding))

		@staticmethod
		def getsize(path_):
			return pyos.path.getsize(to_unicode(path_, os.encoding))

		@staticmethod
		def dirsize(path_, recurse=False):
			return sum(
				os.path.getsize(file_)
				for file_
				in os.path.only_files(path_, recurse)
			)

		@staticmethod
		def getmtime(path_):
			return pyos.path.getmtime(to_unicode(path_, os.encoding))

		@staticmethod
		def getatime(path_):
			return pyos.path.getatime(to_unicode(path_, os.encoding))

		@staticmethod
		def normpath(path_):
			return to_unicode(
				pyos.path.normpath(path_),
				os.encoding
			)

		@staticmethod
		def merge_filename(name, ext):
			ext = to_unicode(ext, os.encoding)
			name = to_unicode(name, os.encoding)
			if not ext:
				return name
			return to_unicode(
				'%s%s%s' % (name, os.extsep, ext),
				os.encoding
			)

		@staticmethod
		def get_ext(path_):
			_, ext = os.path.splitext(path_)
			return ext.lstrip(os.extsep)

		@staticmethod
		def add_ext(path_, ext):
			return to_unicode(
				'%s%s%s' % (path_, os.extsep, ext),
				os.encoding
			)
		
		@staticmethod
		def name_noext(path_):
			name, _ = os.path.splitext(path_)
			return name

		@staticmethod
		def replace_ext(path_, ext):
			path_ = to_unicode(path_, os.encoding)
			ext = to_unicode(ext, os.encoding)
			dirname, fname = os.path.split(path_)
			i = fname.rfind(os.extsep)
			if i == -1:
				return os.path.normpath(
					os.path.add_ext(path_, ext)
				)
			return os.path.normpath(
				os.path.join(
					dirname, 
					os.path.add_ext(fname[: i], ext.lstrip('.'))
				)
			)
		
		@staticmethod
		def add(path1, path2):
			return os.path.format_path(
				os.path.join(path1, path2)
			)

		@staticmethod
		def subtract(path1, path2):
			path1 = to_unicode(path1, os.encoding)
			path2 = to_unicode(path2, os.encoding)
			p1, p2 = path1.split(os.sep), path2.split(os.sep)
			len_p1, len_p2 = len(p1), len(p2)
			res = []
			i, j = 0, 0
			while i < len_p1 and j < len_p2:
				if p1[i] != p2[j]:
					res.append(p1[i])
				i += 1
				j += 1
			while i < len_p1:
				res.append(p1[i])
				i += 1
			return os.sep.join(res)
		
		@staticmethod
		def issubpath(path_, subpath):
			if len(path_) < len(subpath):
				return False
			for p1, p2 in zip_func(path_.split(os.sep), subpath.split(os.sep)):
				if p1 != p2:
					return False
			return True
		
		@staticmethod
		def format_path(path_):
			path_ = to_unicode(path_, os.encoding)
			return os.path.normpath(
				os.path.remove_external_parentheses(path_.strip())
			)

		@staticmethod
		def remove_external_parentheses(path_):
			path_ = to_unicode(path_, os.encoding)
			i, j = 0, len(path_)
			if path_.startswith('\'') or path_.startswith('\"'):
				i = 1
			if path_.endswith('\'') or path_.endswith('\"'):
				j = -1
			return os.path.normpath(path_[i : j]).strip()

		@staticmethod
		def only_files(start_dir, recurse=False):
			if not recurse:
				for item in os.listdir(start_dir):
					path = os.path.join(start_dir, item)
					if os.path.isfile(path):
						yield path
			else:
				for root, dirs, files in os.walk(start_dir):
					for file_ in files:
						filepath = os.path.join(root, file_)
						yield filepath

		@staticmethod
		def only_dirs(start_dir, recurse=False):
			if not recurse:
				for item in os.listdir(start_dir):
					path = os.path.join(start_dir, item)
					if os.path.isdir(path):
						yield path
			else:
				for root, dirs, files in os.walk(start_dir):
					for d in dirs:
						path = os.path.join(root, d)
						yield path

		@staticmethod
		def everyone(start_dir, recurse=False):
			if not recurse:
				for item in os.listdir(start_dir):
					path = os.path.join(start_dir, item)
					yield path
			else:
				for root, dirs, files in os.walk(start_dir):
					for file_ in files:
						path = os.path.join(root, file_)
						yield path
					for dir_ in dirs:
						path = os.path.join(root, dir_)
						yield path

		@staticmethod
		def get_directory_size(path, recurse=True):
			s = 0
			for file_ in os.path.only_files(path, recurse):
				s += os.path.getsize(file_)
			return s