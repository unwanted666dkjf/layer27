# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from .mixins.frozen_fields import FrozenFields

from ..aliases import numeric_types


class RangeClass(FrozenFields):

	__slots__ = '__start', '__stop', '__step', '__initialized'


	def __init__(self, start, stop, step):
		RangeClass.slot_validator(start)
		RangeClass.slot_validator(stop)
		RangeClass.slot_validator(step)

		if step < 0:
			if start < stop:
				start, stop = stop, start
		if step > 0:
			if stop < start:
				start, stop = stop, start

		self.__start = start
		self.__stop = stop
		self.__step = step
		self.__initialized = True
	
	@property
	def start(self):
		return self.__start
	
	@property
	def stop(self):
		return self.__stop
	
	@property
	def step(self):
		return self.__step

	@property
	def generate(self):
		start = self.__start
		if self.__step > 0:
			while start < self.__stop:
				yield start
				start += self.__step
		else:
			while start > self.__stop:
				yield start
				start += self.__step

	@staticmethod
	def slot_validator(slot_field):
		if not isinstance(slot_field, numeric_types):
			raise TypeError('Field must be numeric!')
		return slot_field