# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from ..lazy_funcs import is_generator


class Attributable(object):


	def get_attrnames(self, access_modifier, type_):
		# | means or
		# bad filter for properties
		if type_ is None:
			type_ = 'none'
		access_checks = {
			'all': lambda _: True,
			'private': self.is_my_private,
			'public': self.is_my_public,
			'protected': self.is_my_protected
		}
		type_checks = {
			'all': lambda _: True,
			'none': lambda x: x is None,
			'method': callable,
			'generator': is_generator,
			'field': lambda x: not callable(x) and not (x is None) and not is_generator(x)
		}


		my_prefix = '_%s' % self.__class__.__name__
		for name in self.all_attribute_names:
			end_res = False
			if name.startswith('__'):
				name = '%s%s' % (my_prefix, name)
			for m in access_modifier.split('|'):
				m = m.strip()
				if not m:
					continue
				if m not in access_checks.keys():
					raise ValueError(
					'''
						Incorrect access modifier! Available modifiers: %s. Got: %s.
					''' % (', '.join(access_checks.keys()), m)
					)
				if access_checks[m](name):
					end_res = True
					break
			if not end_res:
				continue

			end_res = False
			value = getattr(self, name, None)
			for ty in type_.split('|'):
				ty = ty.strip()
				if not ty:
					continue
				if ty not in type_checks.keys():
					raise ValueError(
					'''
						Incorrect type! Available types: %s. Got: %s.
					''' % (', '.join(type_checks.keys()), type_)
					)
				if type_checks[ty](value):
					end_res = True
					break

			if not end_res:
				continue

			yield name

	def is_my_private(self, attrname):
		my_prefix = '_%s' % self.__class__.__name__
		if attrname.startswith('__'):
			return True
		return attrname.startswith(my_prefix)

	def is_my_protected(self, attrname):
		if self.is_my_private(attrname):
			return False
		return attrname.startswith('_')

	def is_my_public(self, attrname):
		if self.is_my_private(attrname):
			return False
		if self.is_my_protected(attrname):
			return False
		return True

	@property
	def all_attribute_names(self):
		my_names = []
		sources = set((self.__class__,) + self.__class__.__mro__)
		for c in sources:
			names = []
			if hasattr(c, '__slots__') and c.__slots__:
				names.extend(c.__slots__)
			if hasattr(c, '__dict__') and c.__dict__:
				names.extend(c.__dict__.keys())
			my_names.extend(names)
		my_names = set(my_names)
		for n in my_names:
			yield n

	@property
	def fields_names(self):
		for name in self.all_attribute_names:
			value = getattr(self, name, None)
			if callable(value) or is_generator(value):
				continue
			yield name

	@property
	def methods_names(self):
		for name in self.all_attribute_names:
			value = getattr(self, name, None)
			if not callable(value) or is_generator(value):
				continue
			yield name

	@property
	def public_fields_names(self):
		for name in self.fields_names:
			if name.startswith('_'):
				continue
			yield name

	@property
	def public_methods_names(self):
		for name in self.methods_names:
			if name.startswith('_'):
				continue
			yield name