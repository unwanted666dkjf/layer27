# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


class FrozenFields(object):


	def __setattr__(self, name, value):
		if name.startswith('__'):
			name = '_%s%s' % (self.__class__.__name__, name)
		if not hasattr(self, '_%s__initialized' % self.__class__.__name__):
			object.__setattr__(self, name, value)
			return
		initialized = getattr(self, '_%s__initialized' % self.__class__.__name__)
		if not initialized:
			object.__setattr__(self, name, value)
			return
		err_msg = 'Fields of %s instance are frozen!' % self.__class__.__name__
		if hasattr(self.__class__, '__slots__') and self.__class__.__slots__:
			res = False
			for field in self.__class__.__slots__:
				if field.startswith('__'):
					field = field.replace('__', '_%s' % self.__class__.__name__)
				if name == field:
					res = True
					break
			if not res:
				raise AttributeError(err_msg)
		else:
			if self.__dict__ and name not in self.__dict__.keys():
				raise AttributeError(err_msg)
		object.__setattr__(self, name, value)

	def __delattr__(self, name):
		err_msg = 'Fields of %s instance are frozen!' % self.__class__.__name__
		raise AttributeError(err_msg)