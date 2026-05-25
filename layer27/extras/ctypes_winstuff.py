# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import sys

import ctypes

from ..coding import (
	to_bytes,
	to_unicode
)

from ..encodings import DEFAULT_ENCODING_LAYER27


if sys.platform != 'win32':
	raise Exception('Windows only module!')


user32 = ctypes.windll.user32

SetWindowLong = user32.SetWindowLongW

GetWindowLong = user32.GetWindowLongW

SetProcessDPIAware = user32.SetProcessDPIAware

SystemParametersInfoW = user32.SystemParametersInfoW

SystemParametersInfoA = user32.SystemParametersInfoA

SetLayeredWindowAttributes = ctypes.windll.user32.SetLayeredWindowAttributes

HWND_TOPMOST = -1

HWND_NOTOPMOST = -2

SWP_NOMOVE = 0x0002

SWP_NOSIZE = 0x0001

GWL_EXSTYLE = -20

WS_EX_LAYERED = 0x00080000

LWA_ALPHA = 0x00000002

LWA_COLORKEY = 0x00000001


def get_desktop_resolution():
	return user32.GetSystemMetrics(0), user32.GetSystemMetrics(1)


def set_process_dpi_aware():
	SetProcessDPIAware()


def set_wallpaper(filepath, path_encoding=DEFAULT_ENCODING_LAYER27):  # sees only absolute paths
	SystemParametersInfoW(
		20, 0,
		to_unicode(filepath, encoding=path_encoding),
		3
	)


def set_wallpaper_ascii_path(filepath, path_encoding=DEFAULT_ENCODING_LAYER27):   # sees only absolute paths
	SystemParametersInfoA(
		20, 0,
		to_bytes(filepath, encoding=path_encoding),
		3
	)


def set_topmost(hwnd, topmost=HWND_TOPMOST):  # Does not quite work
	user32.SetWindowPos(hwnd, topmost, 0, 0, 0, 0, SWP_NOMOVE | SWP_NOSIZE)


def set_wnd_alpha(hwnd, alpha=200):
	ex = GetWindowLong(hwnd, GWL_EXSTYLE)
	SetWindowLong(hwnd, GWL_EXSTYLE, ex | WS_EX_LAYERED)
	return SetLayeredWindowAttributes(hwnd, 0, alpha, LWA_ALPHA)


def make_wnd_clr_transparent(hwnd, r, g, b):
	ex = GetWindowLong(hwnd, GWL_EXSTYLE)
	SetWindowLong(hwnd, GWL_EXSTYLE, ex | WS_EX_LAYERED)
	colorkey = (r) | (g<<8) | (b<<16)
	return SetLayeredWindowAttributes(hwnd, colorkey, 0, LWA_COLORKEY)