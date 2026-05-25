# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import sys

import traceback

from time import sleep

from functools import wraps

from ..aliases import timer_func


def singleton(func):
	items = []

	@wraps(func)
	def wrapper(*args, **kwargs):
		if items:
			return items[0]
		item = func(*args, **kwargs)
		items.append(item)
		return items[0]
	return wrapper


def singleton_cls(cls):
	items = {}

	@wraps(cls)
	def wrapper(*args, **kwargs):
		if cls not in items:
			items[cls] = cls(*args, **kwargs)
		return items[cls]
	return wrapper


def retry_if(
	out_func_or_open_file=sys.stderr,
	exception_or_exceptions=Exception,
	err_msg='',
	silent=False,
	delay=0.,
	max_retries=3
):

	def retrier(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			r = 0
			last_exception = err_msg
			while r < max_retries:
				try:
					return func(*args, **kwargs)
				except exception_or_exceptions as e:
					exc_type, exc_value, tb = sys.exc_info()
					report = ''.join(traceback.format_exception(exc_type, exc_value, tb)) + '\n'
					if not silent:
						fail_msg = 'Attempt: %s. Max attempts: %s.\nFailed with reason:\n\t%s.\n' % (
							r + 1, max_retries, report
						)
						if callable(out_func_or_open_file):
							out_func_or_open_file(fail_msg)
						else:
							out_func_or_open_file.write(fail_msg)
					r += 1
					sleep(delay)
					last_exception = report
					continue
			raise Exception(str(last_exception))
		return wrapper
	return retrier


def sleeping_function(seconds=0.):

	def sleeper(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			start = timer_func()
			res = func(*args, **kwargs)
			stop = timer_func()
			dt = stop - start
			time_diff = seconds - dt
			if time_diff > 0:
				sleep(time_diff)
			return res
		return wrapper
	return sleeper


def perf_meter(func):

	@wraps(func)
	def wrapper(*args, **kwargs):
		start = timer_func()
		func(*args, **kwargs)
		end = timer_func()
		dt = end - start
		return dt
	return wrapper


def perf_meter_func(
	out_func_or_open_file=sys.stdout,
	silent=False,
	precision=4
):

	def seconds_meter(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			start = timer_func()
			res = func(*args, **kwargs)
			if silent:
				return res
			end = timer_func()
			dt = end - start
			report = '%s completed in %s seconds.\n' % (func.__name__, round(dt, precision))
			if callable(out_func_or_open_file):
				out_func_or_open_file(report)
			else:
				out_func_or_open_file.write(report)
			return res
		return wrapper
	return seconds_meter


def raise_if(exception=Exception, exception_msg='', result_checker=lambda x: True):

	def raiser(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			res = func(*args, **kwargs)
			if not result_checker(res):
				raise exception(exception_msg)
			return res
		return wrapper
	return raiser


def shutup_exception(
	err_out_func_or_open_file=sys.stderr,
	silent=False,
	error_value=None
):

	def shutuper(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			try:
				res = func(*args, **kwargs)
				return res
			except Exception as e:
				if not silent:
					exc_type, exc_value, tb = sys.exc_info()
					report = ''.join(traceback.format_exception(exc_type, exc_value, tb)) + '\n'
					if callable(err_out_func_or_open_file):
						err_out_func_or_open_file(report)
					else:
						err_out_func_or_open_file.write(report)
				return error_value
		return wrapper
	return shutuper


def shutup_exception_or(
	err_out_func_or_open_file=sys.stderr,
	silent=False,
	func_if_exception=lambda *args, **kwargs: None
):

	def shutuper(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			try:
				return func(*args, **kwargs)
			except Exception as e:
				if not silent:
					exc_type, exc_value, tb = sys.exc_info()
					report = ''.join(traceback.format_exception(exc_type, exc_value, tb)) + '\n'
					if callable(err_out_func_or_open_file):
						err_out_func_or_open_file(report)
					else:
						err_out_func_or_open_file.write(report)
				return func_if_exception(*args, **kwargs)
		return wrapper
	return shutuper


def raises(exception_or_exceptions):

	def set_raises(func):
		setattr(func, '__raises__', exception_or_exceptions)

		@wraps(func)
		def wrapper(*args, **kwargs):
			return func(*args, **kwargs)
		return wrapper
	return set_raises


def process_result(func_processor=lambda x: x):

	def processor(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			res = func(*args, **kwargs)
			return func_processor(res)
		return wrapper
	return processor