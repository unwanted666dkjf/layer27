# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from functools import wraps

from subprocess import (
	Popen,
	PIPE
)

from .coding import to_unicode

from .encodings import DEFAULT_ENCODING_LAYER27


def run_command(command, shell_=True, encoding=DEFAULT_ENCODING_LAYER27):
	try:
		proc = Popen(
			to_unicode(command, encoding),
			shell=shell_,
			stdout=PIPE,
			stderr=PIPE
		)
		out, err = proc.communicate()
		out = to_unicode(out, encoding)
		err = to_unicode(err, encoding)
		return out.strip(), err.strip()
	except Exception as e:
		return to_unicode(''), to_unicode(str(e))


def command_exception_raiser(func_success_checker):

	def exception_raiser(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			out, err = func(*args, **kwargs)
			if not func_success_checker(out, err):
				raise Exception(
					'''
					Failed to execute %s!\n
					stdout:\n%s\n\n
					stderr:\n%s\n\n
					''' % (func.__name__, out, err)
				)
			return out, err
		return wrapper
	return exception_raiser