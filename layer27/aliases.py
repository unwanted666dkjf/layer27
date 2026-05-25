# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import os

import io

import sys

import time

import itertools

from .coding import (
	to_bytes,
	to_unicode
)

from .encodings import DEFAULT_ENCODING_LAYER27


if sys.version_info.major < 3:

	popen = io.open

	prange = xrange

	prename = os.rename	# ?

	bytes_type = str

	text_type = unicode

	integer_type = long

	timer_func = time.time

	chr_func = unichr

	zip_func = itertools.izip

	map_func = itertools.imap

	filter_func = itertools.ifilter
	
	input_func = raw_input
	
	reduce_func = reduce
	
	try:
		int_type = int

		long_type = long

		numeric_types = int, long, float
	except NameError:
		int_type = int

		long_type = int

		numeric_types = int, float

	print_types = str, unicode, bytearray

else:
	from functools import reduce


	popen = open

	prange = range

	prename = os.rename

	bytes_type = bytes

	text_type = str

	integer_type = int

	timer_func = time.perf_counter

	chr_func = chr

	zip_func = zip

	map_func = map

	filter_func = filter
	
	input_func = input
	
	reduce_func = reduce

	int_type = int

	long_type = int

	numeric_types = int, float

	print_types = str, bytes, bytearray


def goal():
	sys.stdout.write('Convenience is more important than speed.\n')


def is_int(value):
	return isinstance(value, (int_type, long_type)) and not isinstance(value, bool)


def is_float(value):
	return type(value) is float


def is_numeric(value):
	return isinstance(value, numeric_types) and not isinstance(value, bool)


def next_func(generator):
	if sys.version_info.major < 3:
		return generator.next()
	return generator.__next__()


def next_func_ex(generator, default=None):
	try:
		return next_func(generator)
	except StopIteration:
		return default


def print_func(str_, end_='\n', file_=sys.stdout, encoding_=DEFAULT_ENCODING_LAYER27):
	str_ = to_unicode(str_, encoding=encoding_)
	try:
		print(str_, end=end_, file=file_)
		return len(str_)
	except UnicodeDecodeError:
		if sys.version_info.major >= 3:
			raise
		str_ = to_bytes(str_, encoding=encoding_)
		print(str_, end=end_, file=file_)
		return len(str_)


def eval_input(prompt=''):
	res = input_func(prompt)
	try:
		return eval(res)
	except Exception:
		return res


def pure_int_func(value='0', base=10):
	if sys.version_info.major < 3:
		try:
			return long(value, base)
		except NameError:
			return int(value, base)
	return int(value, base)


def format_as_numstr(value):
	return (
		str(value)
		.replace(' ', '')
		.replace('_', '')
	).strip()


def int_func(value='0', base=10):
	if not value:
		return 0
	if is_int(value):
		return value
	value = format_as_numstr(value)
	i = value.find('.')
	if i != -1:
		value = value[: i]
	return pure_int_func(value, base)


def math_round(value, precision=4):
	if not value:
		return 0.
	if precision == 0:
		return 1. * int_func(value)
	if precision < 0:
		raise ValueError('Precision cannot be less than zero!')
	value = str(value)
	parts = value.split('.')
	parts_len = len(parts)
	if parts_len > 2:
		raise ValueError('Incorrect value! Got: %s.' % value)
	if parts_len == 1:
		return float(value)
	if parts[0][0] in '+-':
		sign = parts[0][0]
		parts[0] = parts[0][1: ]
	else:
		sign = ''
	fract_len = len(parts[1])
	if fract_len <= precision:
		return float(value)
	fract = parts[1][: precision]
	if pure_int_func(parts[1][precision]) >= 5:
		i = -1
		last_digit = pure_int_func(fract[i]) + 1
		while last_digit >= 10:
			i -= 1
			if abs(i) >= fract_len:
				break
			last_digit = pure_int_func(fract[i]) + 1
		if abs(i) < fract_len:
			fract = fract[: i] + str(last_digit)
		else:
			fract = ''
			parts[0] = pure_int_func(parts[0]) + 1
	return float('%s.%s' % (sign + str(parts[0]), fract))


def pure_float_func(value='0', precision=4):
	return math_round(value, precision)


def float_func(value='0', precision=4):
	if not value:
		return 0.
	if is_int(value):
		return 1. * value
	if is_float(value):
		return math_round(value, precision)
	value = format_as_numstr(value)
	return pure_float_func(value, precision)