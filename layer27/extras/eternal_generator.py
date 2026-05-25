# -*- coding: utf-8 -*-
from __future__ import unicode_literals


from ..aliases import (
	next_func,
	next_func_ex
)


class EternalGenerator(object):
	
	__slots__ = '__args', '__kwargs', '__default', '__generator', '__generator_func'
	
	
	def __init__(self, generator_func, args=(), kwargs=None, default=None):
		if kwargs is None:
			kwargs = {}
		self.__args = tuple(args)
		self.__kwargs = dict(kwargs)
		self.__generator_func = generator_func
		self.__default = default
		self.__generator = None
	
	def get_next(self):
		if self.__generator is None:
			self.__generator = self.__generator_func(*self.__args, **self.__kwargs)
		try:
			return next_func(self.__generator)
		except StopIteration:
			self.__generator = self.__generator_func(*self.__args, **self.__kwargs)
			return next_func_ex(self.__generator, default=self.__default)
