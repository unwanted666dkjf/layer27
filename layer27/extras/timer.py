# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from ..aliases import timer_func


class Timer(object):

	__slots__ = '__buffer', '__last', '__on'


	def __init__(self):
		self.__on = True
		self.__last = 0
		self.__buffer = 0

	def wait(self):
		if self.__on:
			self.__last = timer_func()
			self.__on = False
		else:
			current = timer_func()
			dt = current - self.__last
			self.__last = current
			self.__buffer += dt
			self.__on = True
		return self.__buffer

	def restart(self):
		buff = self.__buffer
		self.__on = True
		self.__last = 0
		self.__buffer = 0
		return buff

	@property
	def buffer(self):
		return self.__buffer