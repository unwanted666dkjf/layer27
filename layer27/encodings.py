# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import sys

import locale


ENCODINGS = (
	'utf-8', 'utf-16', 'utf-16le',
	'utf-16be', 'utf-32', 'ascii',
	'windows-1251', 'cp866', 'iso-8859-1',
	'iso-8859-5', 'koi8-r', 'windows-1250', 
	'windows-1252', 'windows-1253', 'windows-1254', 
	'windows-1255', 'windows-1256', 'iso-8859-2', 
	'iso-8859-3', 'iso-8859-4', 'iso-8859-7', 'iso-8859-9', 
	'iso-8859-15', 'koi8-u', 'cp932', 'latin1', 'latin2',
	'euc-jp', 'euc-kr', 'gbk', 'gb18030', 'big5'
)

FILE_ENCODING = 'utf-8'

PYTHON2_ENCODING = 'ascii'

PYTHON3_ENCODING = 'utf-8'

DEFAULT_ENCODING = sys.getdefaultencoding()

FILESYSTEM_ENCODING = sys.getfilesystemencoding()

PREFERRED_ENCODING = locale.getpreferredencoding()

DEFAULT_ENCODING_LAYER27 = PREFERRED_ENCODING

ASCII_CODE_MIN = 0

ASCII_CODE_MAX = 255

READABLE_ASCII_CODE_MAX = 126

READABLE_ASCII_CODE_MIN = 32