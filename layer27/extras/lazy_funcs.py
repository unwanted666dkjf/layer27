# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import types

import string

from random import randint

from contextlib import contextmanager

from .path import Path

from .string_utils import (
	random_str,
	is_number
)

from ..os_wrapper import os

from ..coding import to_unicode

from ..shutil_wrapper import shutil

from ..aliases import (
	popen,
	int_func
)

from ..encodings import (
	FILE_ENCODING,
	READABLE_ASCII_CODE_MAX,
	READABLE_ASCII_CODE_MIN,
	DEFAULT_ENCODING_LAYER27
)


def eval_copy(value):
	return eval(repr(value))


def write_exception(
	err_msg, 
	filepath,
	mode='a',
	file_encoding=FILE_ENCODING,
	fp_encoding=DEFAULT_ENCODING_LAYER27
):
	if isinstance(filepath, Path):
		filepath = filepath.decode(fp_encoding)
	else:
		filepath = to_unicode(filepath, encoding=fp_encoding)
	with popen(filepath, mode, encoding=file_encoding) as file_:
		file_.write(to_unicode(str(err_msg) + '\n', encoding=file_encoding))


def cast_or(value, to_type, func_except=lambda _: None):
	try:
		return to_type(value)
	except Exception:
		return func_except(value)


def cast_or_default(value, to_type, default=None):
	try:
		return to_type(value)
	except Exception:
		return default


def rgba_to_ascii(r, g, b, a=255, brightness=None):
	if brightness is None:
		brightness = .299 * r + .587 * g + .114 * b
	code = min(READABLE_ASCII_CODE_MAX, int_func(brightness / (1. * 255 / READABLE_ASCII_CODE_MAX)))
	code = int_func(code * 1. * a / 255)
	return chr(max(READABLE_ASCII_CODE_MIN, code))


def is_generator(value):
	return isinstance(value, types.GeneratorType)


def is_hashable(value):
	try:
		hash(value)
		return True
	except TypeError:
		return False


def is_property(obj, attrname):
	for cls in obj.__class__.__mro__:
		if attrname in cls.__dict__:
			return isinstance(cls.__dict__[attrname], property)
	return False


def str_to_bool(str_):
	if not str_:
		return False
	if is_number(str_):
		return float(str_) != 0.
	return bool(str_)


def random2d_point(x1, x2, y1, y2):
	x = randint(x1, x2)
	y = randint(y1, y2)
	return x, y


def random3d_point(x1, x2, y1, y2, z1, z2):
	x, y = random2d_point(x1, x2, y1, y2)
	z = randint(z1, z2)
	return x, y, z


def rand_numgen(min_, max_):
	while True:
		yield randint(min_, max_)


def rand_strgen(length, alphabet=string.ascii_letters):
	while True:
		yield random_str(length, alphabet)


@contextmanager
def tmpfile(path, is_file=True, recurse_create=False, recurse_delete=False):
	try:
		if is_file:
			with open(path, 'wb'):
				pass
		else:
			if recurse_create:
				os.makedirs(path)
			else:
				os.mkdir(path)
		yield path
	finally:
		if os.path.exists(path):
			shutil.rm(path, recurse=recurse_delete)


@contextmanager
def tmpcopy(path, copy_ext='bak'):
	copy_name = os.path.merge_filename(path, copy_ext)
	try:
		if os.path.isfile(path):
			shutil.copyfile(path, copy_name)
		else:
			shutil.copytree(path, copy_name)
		yield copy_name
	finally:
		if os.path.exists(copy_name):
			shutil.rm(copy_name, recurse=True)


def file_processor(
	file_type,
	filter_,
	processor,
	start_dir=os.curdir,
	is_recurse=False,
	stop_on_error=False,
	processor_args=(),
	processor_kwargs=None
):
	file_types = {
		'document': os.path.only_files,
		'directory': os.path.only_dirs,
		'everyone': os.path.everyone
	}
	if processor_kwargs is None:
		processor_kwargs = {}
	if file_type not in file_types.keys():
		raise ValueError(
			'Incorrect file type! Available types: %s. Got: %s.' % (', '.join(file_types.keys()), file_type)
		)
	for item in file_types[file_type](start_dir, recurse=is_recurse):
		if not filter_(item):
			continue
		try:
			processor(item, *processor_args, **processor_kwargs)
		except Exception:
			if stop_on_error:
				raise
			else:
				continue


def file_processor_gen(
	file_type,
	filter_,
	processor,
	none_value=None,
	start_dir=os.curdir,
	is_recurse=False,
	stop_on_error=False,
	processor_args=(),
	processor_kwargs=None
):
	file_types = {
		'document': os.path.only_files,
		'directory': os.path.only_dirs,
		'everyone': os.path.everyone
	}
	if processor_kwargs is None:
		processor_kwargs = {}
	if file_type not in file_types.keys():
		raise ValueError(
			'Incorrect file type! Available types: %s. Got: %s.' % (', '.join(file_types.keys()), file_type)
		)
	for item in file_types[file_type](start_dir, recurse=is_recurse):
		if not filter_(item):
			yield none_value
		try:
			yield processor(item, *processor_args, **processor_kwargs)
		except Exception:
			if stop_on_error:
				raise
			else:
				yield none_value
