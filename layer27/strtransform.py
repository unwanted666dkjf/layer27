# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import sys

from ctypes import (
	c_char_p,
	c_wchar_p
)

from .coding import (
	to_bytes,
	to_unicode
)

from .encodings import DEFAULT_ENCODING_LAYER27


def str_to_c_charstr(pystr, coding=DEFAULT_ENCODING_LAYER27):
	byte_str = to_bytes(pystr, encoding=coding)
	end = to_bytes('\0', encoding=coding)
	return c_char_p(byte_str + end)


def str_to_c_wcharstr(pystr, coding=DEFAULT_ENCODING_LAYER27):
	wide_str = to_unicode(pystr, encoding=coding)
	end = to_unicode('\0', encoding=coding)
	return c_wchar_p(wide_str + end)