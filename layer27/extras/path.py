# -*- coding: utf-8 -*-
from __future__ import unicode_literals


import sys

import string

from .string_utils import random_str

from ..os_wrapper import os

from ..platform_specific import PLATFORM

from ..coding import (
	to_bytes,
	to_unicode
)

from ..aliases import (
	text_type,
	bytes_type
)

from ..strtransform import (
	str_to_c_charstr,
	str_to_c_wcharstr
)


def _path_to_bytes(path_):
	return to_bytes(path_, encoding=os.encoding)


def _path_to_unicode(path_):
	return to_unicode(path_, encoding=os.encoding)


def _get_path(str_or_path):
	if isinstance(str_or_path, (text_type, bytes_type)):
		return _path_to_unicode(str_or_path)
	return str_or_path.path


class Filename(object):
	
	__slots__ = '__name', '__ext'
	
	
	def __init__(self, name, ext):
		self.__ext = to_unicode(ext.lstrip(os.extsep), encoding=os.encoding)
		self.__name = to_unicode(name, encoding=os.encoding)
	
	@property
	def ext(self):
		return self.__ext
	
	@property
	def name(self):
		return self.__name
	
	@property
	def fullname(self):
		return os.path.merge_filename(self.__name, self.__ext)
	
	@property
	def copy(self):
		return Filename(name=self.__name, ext=self.__ext)
	
	def __str__(self):
		r = self.__repr__()
		if sys.version_info.major < 3:
			return to_bytes(r, os.encoding)
		return to_unicode(r, os.encoding)
	
	def __repr__(self):
		return '%s(name=\'%s\', ext=\'%s\')' % (self.__class__.__name__, self.__name, self.__ext)
	
	def __eq__(self, other):
		if hash(other) != self.__hash__():
			return False
		if isinstance(other, (tuple, list)):
			name, ext = other[0], other[1]
		else:
			name, ext = other.name, other.ext
		if ext != self.__ext:
			return False
		return name == self.__name
	
	def __ne__(self, other):
		return not self.__eq__(other)
	
	def __hash__(self):
		return hash(self.__name) + hash(self.__ext)
	
	@staticmethod
	def random_filename(length_, alphabet_=string.ascii_letters, ext='exe'):
		return Filename(random_str(length=length_, alphabet=alphabet_), ext)


class SplittedPath(object):
	
	__slots__ = '__dirname', '__basename'
	
	
	def __init__(self, dirname, basename):
		self.__dirname = to_unicode(dirname, encoding=os.encoding)
		self.__basename = to_unicode(basename, encoding=os.encoding)
	
	@property
	def copy(self):
		return SplittedPath(dirname=self.__dirname, basename=self.__basename)
	
	@property
	def dirname(self):
		return self.__dirname
	
	@property
	def basename(self):
		return self.__basename
	
	@property
	def fullpath(self):
		return os.path.join(self.__dirname, self.__basename)
	
	def __eq__(self, other):
		if hash(other) != self.__hash__():
			return False
		if isinstance(other, (list, tuple)):
			dirname, basename = other[0], other[1]
		else:
			dirname, basename = other.dirname, other.basename
		if basename != self.__basename:
			return False
		return dirname == self.__dirname
	
	def __ne__(self, other):
		return not self.__eq__(other)
	
	def __hash__(self):
		return hash(self.__dirname) + hash(self.__basename)
	
	def __str__(self):
		r = self.__repr__()
		if sys.version_info.major < 3:
			return to_bytes(r, os.encoding)
		return to_unicode(r, os.encoding)
	
	def __repr__(self):
		return '%s(dirname=\'%s\', basename=\'%s\')' % (
			self.__class__.__name__,
			self.__dirname,
			self.__basename
		)


class FullSplittedPath(object):
	
	__slots__ = '__dirname', '__name', '__ext'
	
	
	def __init__(self, dirname, name, ext):
		self.__ext = to_unicode(ext.lstrip(os.extsep), encoding=os.encoding)
		self.__name = to_unicode(name, encoding=os.encoding)
		self.__dirname = to_unicode(dirname, encoding=os.encoding)
	
	@property
	def ext(self):
		return self.__ext
	
	@property
	def name(self):
		return self.__name
	
	@property
	def copy(self):
		return FullSplittedPath(dirname=self.__dirname, name=self.__name, ext=self.__ext)
	
	@property
	def dirname(self):
		return self.__dirname
	
	@property
	def fullpath(self):
		return os.path.join(
			self.__dirname, os.path.merge_filename(self.__name, self.__ext)
		)
	
	def __str__(self):
		r = self.__repr__()
		if sys.version_info.major < 3:
			return to_bytes(r, os.encoding)
		return to_unicode(r, os.encoding)
	
	def __repr__(self):
		return '%s(dirname=\'%s\', name=\'%s\', ext=\'%s\')' % (
			self.__class__.__name__,
			self.__dirname,
			self.__name,
			self.__ext
		)
	
	def __eq__(self, other):
		if hash(other) != self.__hash__():
			return False
		if isinstance(other, (tuple, list)):
			dirname, name, ext = other[0], other[1], other[2]
		else:
			dirname, name, ext = other.dirname, other.name, other.ext
		if ext != self.__ext:
			return False
		if name != self.__name:
			return False
		return dirname == self.__dirname
	
	def __ne__(self, other):
		return not self.__eq__(other)
	
	def __hash__(self):
		return hash(self.__dirname) + hash(self.__name) + hash(self.__ext)


class Path(object):
	
	__slots__ = '__path',
	
	
	def __init__(self, path_):
		self.__path = os.path.format_path(path_)
	
	def join(self, other):
		other = _get_path(other)
		return Path(
			os.path.add(self.__path, other)
		)
	
	def encode(self, encoding=os.encoding):
		return to_bytes(self.__path, encoding)
	
	def decode(self, encoding=os.encoding):
		return to_unicode(self.__path, encoding)
	
	def add_ext(self, ext_):
		dirname_, bname = os.path.split(self.__path)
		path = FullSplittedPath(dirname_, bname, ext_)
		return Path.from_full_splitted_path(path)
	
	def replace_ext(self, ext_):
		dirname_, bname = os.path.split(self.__path)
		name_, _ = os.path.splitext(bname)
		path = FullSplittedPath(dirname_, name_, ext_)
		return Path.from_full_splitted_path(path)
	
	def replace_name(self, name_):
		path = FullSplittedPath(self.dirname, name_, self.ext)
		return Path.from_full_splitted_path(path)
	
	def replace_dirname(self, dirname):
		return Path(os.path.join(dirname, self.basename))
	
	def replace_basename(self, basename):
		return Path(os.path.join(self.dirname, basename))
	
	def is_subpath(self, path_):
		path_ = _get_path(path_)
		return os.path.issubpath(self.__path, path_)
	
	@property
	def ext(self):
		return os.path.get_ext(self.__path)
	
	@property
	def path(self):
		return self.__path
	
	@property
	def copy(self):
		return Path(self.__path)
	
	@property
	def split(self):
		dirname_, bname = os.path.split(self.__path)
		return SplittedPath(dirname_, bname)
	
	@property
	def full_split(self):
		dirname_, bname = os.path.split(self.__path)
		name_, ext_ = os.path.splitext(bname)
		return FullSplittedPath(dirname_, name_, ext_)
	
	@property
	def splitext(self):
		name_, ext_ = os.path.splitext(self.__path)
		return Filename(name_, ext_)
	
	@property
	def exists(self):
		return os.path.exists(self.__path)
	
	@property
	def is_abs(self):
		return os.path.isabs(self.__path)
	
	@property
	def is_dir(self):
		return os.path.isdir(self.__path)
	
	@property
	def is_file(self):
		return os.path.isfile(self.__path)
	
	@property
	def abspath(self):
		return os.path.abspath(self.__path)
	
	@property
	def dirname(self):
		return os.path.dirname(self.__path)
	
	@property
	def basename(self):
		return os.path.basename(self.__path)
	
	@property
	def realpath(self):
		return os.path.realpath(self.__path)
	
	@property
	def name_noext(self):
		return os.path.name_noext(self.__path)
	
	@property
	def as_bytes(self):
		return self.encode()
	
	@property
	def as_unicode(self):
		return self.decode()
	
	@property
	def as_charstr(self):
		return str_to_c_charstr(self.__path, coding=os.encoding)
	
	@property
	def as_wcharstr(self):
		return str_to_c_wcharstr(self.__path, coding=os.encoding)
	
	def __add__(self, other):
		return self.join(other)
	
	def __radd__(self, other):
		other = _get_path(other)
		return Path(
			os.path.add(other, self.__path)
		)
	
	def __iadd__(self, other):
		other = _get_path(other)
		self.__path = os.path.add(self.__path, other)
		return self
	
	def __sub__(self, other):
		other = _get_path(other)
		return Path(
			os.path.subtract(self.__path, other)
		)
	
	def __rsub__(self, other):
		other = _get_path(other)
		return Path(
			os.path.subtract(other, self.__path)
		)
	
	def __isub__(self, other):
		other = _get_path(other)
		self.__path = os.path.subtract(self.__path, other)
		return self
	
	def __div__(self, other):
		return self.__add__(other)
	
	def __rdiv__(self, other):
		return self.__radd__(other)
	
	def __idiv__(self, other):
		return self.__iadd__(other)
	
	def __truediv__(self, other):
		return self.__div__(other)
	
	def __rtruediv__(self, other):
		return self.__rdiv__(other)
	
	def __itruediv__(self, other):
		return self.__idiv__(other)
	
	def __floordiv__(self, other):
		return self.__div__(other)
	
	def __ifloordiv__(self, other):
		return self.__idiv__(other)
	
	def __rfloordiv__(self, other):
		return self.__rdiv__(other)
	
	def __str__(self):
		if sys.version_info.major < 3:
			return self.as_bytes
		return self.as_unicode
	
	def __repr__(self):
		return '%s(path_=\'%s\')' % (self.__class__.__name__, self.__path)
	
	def __bool__(self):
		return self.exists
	
	def __nonzero__(self):
		return self.__bool__()
	
	def __eq__(self, other):
		other = _get_path(other)
		if PLATFORM == 'win32':
			path_ = self.__path.lower()
			other = other.lower()
		else:
			path_ = self.__path
		if hash(other) != self.__hash__():
			return False
		return path_ == other
	
	def __hash__(self):
		if PLATFORM == 'win32':
			return hash(self.__path.lower())
		return hash(self.__path)
	
	def __ne__(self, other):
		return not self.__eq__(other)
	
	@staticmethod
	def from_filename(filename):
		return Path(filename.fullname)
	
	@staticmethod
	def from_splitted_path(splitted_path):
		return Path(splitted_path.fullpath)
	
	@staticmethod
	def from_full_splitted_path(full_splitted_path):
		return Path(full_splitted_path.fullpath)
