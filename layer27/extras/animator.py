# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from ..aliases import int_func


class Animator(object):

	__slots__ = '__speed', '__is_loop', '__num_frames', '__current_ind'


	def __init__(self, speed, num_frames, is_loop):
		self.__speed = speed
		self.__current_ind = 0.
		self.__is_loop = is_loop
		self.__num_frames = num_frames

	def animate(self):
		self.__current_ind += self.__speed
		ind = int_func(self.__current_ind)
		last_ind = self.__num_frames - 1
		if ind > last_ind:
			if self.__is_loop:
				ind = 0
				self.__current_ind = 0.
			else:
				ind = last_ind
				self.__current_ind = 1. * last_ind
		return ind

	def reset(self):
		self.__current_ind = 0.

	@property
	def speed(self):
		return self.__speed

	@property
	def num_frames(self):
		return self.__num_frames

	@property
	def is_going(self):
		return self.__current_ind > 0 and self.__current_ind < self.__num_frames - 1

	@property
	def is_ended(self):
		return self.__current_ind >= self.__num_frames - 1

	@property
	def is_started(self):
		return self.__current_ind <= 0