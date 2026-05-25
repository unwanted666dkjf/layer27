# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from functools import wraps

from collections import OrderedDict

from .mixins.attributable import Attributable

from ..aliases import prange


def lru_cache(maxsize=128, kdel=.3):
	mem = OrderedDict()

	def cache(func):

		@wraps(func)
		def wrapper(*args, **kwargs):
			key = hash(args) + hash(tuple(sorted(kwargs.items())))
			if key in mem:
				return mem[key]
			if len(mem) > maxsize:
				num_del = max(1, int(maxsize * kdel))
				for _ in prange(num_del):
					mem.popitem(last=False)
			res = func(*args, **kwargs)
			mem[key] = res
			return res
		return wrapper
	return cache


def cached_method(maxsize=128, kdel=.3):
	mem = OrderedDict()

	def cache(func):

		@wraps(func)
		def wrapper(self, *args, **kwargs):
			key = id(self) + hash(args) + hash(tuple(sorted(kwargs.items())))
			if key in mem:
				return mem[key]
			if len(mem) > maxsize:
				num_del = max(1, int(maxsize * kdel))
				for _ in prange(num_del):
					mem.popitem(last=False)
			mem[key] = func(self, *args, **kwargs)
			return mem[key]
		return wrapper
	return cache


def class_validating(cls):

	class ClassValidating(cls, Attributable):


		def __init__(self, *args, **kwargs):
			cls.__init__(self, *args, **kwargs)
			for m in self.methods_names:
				if not m.startswith('validate_self_'):
					continue
				if not getattr(self, m)():
					raise Exception('Validation error! Method: %s!' % m)

	return ClassValidating


def total_ordering(eq=True, ne=True, gt=True, lt=True, ge=True, le=True, generate_hash=False):

	def create_proxy(cls):

		class OrderedProxy(cls, Attributable):


			def is_private_attr(self, other, attr):
				if attr.startswith('__'):
					return True
				orig_prefix = '_%s' % cls.__name__
				my_prefix = '_%s' % self.__class__.__name__
				other_prefix = '_%s' % other.__class__.__name__
				if attr.startswith(my_prefix) or attr.startswith(other_prefix) or attr.startswith(orig_prefix):
					return True
				return False

			def comparator(self, other, attr):
				if self.is_private_attr(other, attr):
					return
				if self.is_private_attr(self, attr):
					return
				my_value = getattr(self, attr, None)
				other_value = getattr(other, attr, None)
				if my_value > other_value:
					return 1
				elif my_value == other_value:
					return 0
				else:
					return -1

			def __eq__(self, other):
				if not eq:
					return cls.__eq__(self, other)
				if not issubclass(other.__class__, self.__class__):
					return False
				res = True
				for name in self.fields_names:
					r = self.comparator(other, name)
					if r is None:
						continue
					if r != 0:
						res = False
						break
				return res

			def __ne__(self, other):
				if not ne:
					return cls.__ne__(self, other)
				return not self.__eq__(other)

			def __gt__(self, other):
				if not gt:
					return cls.__gt__(self, other)
				res = True
				for name in self.fields_names:
					r = self.comparator(other, name)
					if r is None:
						continue
					if r != 1:
						res = False
						break
				return res

			def __lt__(self, other):
				if not lt:
					return cls.__lt__(self, other)
				return not self.__gt__(other)

			def __ge__(self, other):
				if not ge:
					return cls.__ge__(self, other)
				return self.__gt__(other) or self.__eq__(other)

			def __le__(self, other):
				if not le:
					return cls.__le__(self, other)
				return self.__lt__(other) or self.__eq__(other)

			def __hash__(self):
				if not generate_hash:
					if hasattr(self, '__hash__'):
						return self.__hash__()
					else:
						raise NotImplemented('__hash__ not implemented for %s!' % cls.__name__)
				return id(self)

		return OrderedProxy
	return create_proxy