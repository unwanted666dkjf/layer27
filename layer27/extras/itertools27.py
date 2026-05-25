# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from ..aliases import print_types


def pipe(start_args, funcs):
	res = start_args
	for f in funcs:
		res = f(*res)
		yield res


def pipe_one(start_args, funcs):
	res = start_args
	for f in funcs:
		res = f(*res)
	return res


def identify(x):
	return x


def chain(*iterables):

	def iterate(iterable):
		for el in iterable:
			if hasattr(el, '__iter__') and not issubclass(el.__class__, print_types):
				for it in iterate(el):
					yield it
			else:
				yield el
	for it in iterables:
		for el in iterate(it):
			yield el


def reducer(func, iterable, initial=0):
	for el in iterable:
		initial = func(initial, el)
	return initial


def accumulator(func, iterable, initial=0):
	res = sum(func(el) for el in iterable)
	res += initial
	return res


def imap(func, iterable):
	for el in iterable:
		yield func(el)


def ifilter(func, iterable):
	for el in iterable:
		if func(el):
			yield el