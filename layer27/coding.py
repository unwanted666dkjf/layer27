# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import os

import sys

from .encodings import DEFAULT_ENCODING_LAYER27


def fs_encoding(default_encoding=DEFAULT_ENCODING_LAYER27):
	enc = sys.getfilesystemencoding()
	return enc if enc else default_encoding


def stdout_encoding(default_encoding=DEFAULT_ENCODING_LAYER27):
	enc = sys.stdout.encoding
	return enc if enc else default_encoding


def system_encoding(default_encoding=DEFAULT_ENCODING_LAYER27):
	enc = sys.getdefaultencoding()
	return enc if enc else default_encoding


def to_unicode(text, encoding=DEFAULT_ENCODING_LAYER27):
	if sys.version_info.major < 3:
		if type(text) is str:
			return text.decode(encoding)
		return text
	if type(text) is bytes:
		return text.decode(encoding)
	return text


def to_bytes(text, encoding=DEFAULT_ENCODING_LAYER27):
	if sys.version_info.major < 3:
		if type(text) is unicode:
			return text.encode(encoding)
		return text
	if type(text) is str:
		return text.encode(encoding)
	return text


def encode_set(set_, encoding=DEFAULT_ENCODING_LAYER27):
	return set(to_bytes(i, encoding) for i in set_)


def encode_list(list_, encoding=DEFAULT_ENCODING_LAYER27):
	return [to_bytes(i, encoding) for i in list_]


def encode_tuple(tuple_, encoding=DEFAULT_ENCODING_LAYER27):
	return tuple(to_bytes(i, encoding) for i in tuple_)


def encode_dict(dict_, encoding=DEFAULT_ENCODING_LAYER27):
	return {
		to_bytes(k, encoding): to_bytes(v, encoding)
		for k, v
		in dict_.items()
	}


def encoded_argv(encoding=DEFAULT_ENCODING_LAYER27):
	return encode_list(sys.argv, encoding)


def encoded_environ(encoding=DEFAULT_ENCODING_LAYER27):
	return encode_dict(os.environ, encoding)


def decode_set(set_, encoding=DEFAULT_ENCODING_LAYER27):
	return set(to_unicode(i, encoding) for i in set_)


def decode_list(list_, encoding=DEFAULT_ENCODING_LAYER27):
	return [to_unicode(i, encoding) for i in list_]


def decode_tuple(tuple_, encoding=DEFAULT_ENCODING_LAYER27):
	return tuple(to_unicode(i, encoding) for i in tuple_)


def decode_dict(dict_, encoding=DEFAULT_ENCODING_LAYER27):
	return {
		to_unicode(k, encoding): to_unicode(v, encoding)
		for k, v
		in dict_.items()
	}


def decoded_argv(encoding=DEFAULT_ENCODING_LAYER27):
	return decode_list(sys.argv, encoding)


def decoded_environ(encoding=DEFAULT_ENCODING_LAYER27):
	return decode_dict(os.environ, encoding)