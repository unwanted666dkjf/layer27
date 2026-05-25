# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


class Hashed(object):

	def __hash__(self):
		return id(self)