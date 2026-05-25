# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


from .attributable import Attributable

from ...coding import to_unicode

from ...encodings import DEFAULT_ENCODING_LAYER27

from ...aliases import (
	text_type,
	bytes_type
)


class Representable(Attributable):

	def __repr__(self):
		pairs = []
		for name in self.public_fields_names:
			value = getattr(self, name, None)
			if issubclass(value.__class__, bytes_type):
				value = to_unicode(value, DEFAULT_ENCODING_LAYER27)
			if issubclass(value.__class__, text_type):
				value = '\'%s\'' % value
			pairs.append('%s=%s' % (name, value))
		return '%s(%s)' % (self.__class__.__name__, ', '.join(pairs))