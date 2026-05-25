# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from .attributable import Attributable


class Stringable(Attributable):

	def __str__(self):
		return ''.join(
			[
				'Class %s:' % self.__class__.__name__,
				''.join(
					'\n\tField name: %s. Field value: %s.' % (name, getattr(self, name, None))
					for name
					in self.public_fields_names
				)
			]
		)