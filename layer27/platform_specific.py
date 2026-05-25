# -*- coding: utf-8 -*-
from __future__ import unicode_literals


import sys


from .os_wrapper import os

from .shutil_wrapper import shutil

from .aliases import prange

from .coding import to_unicode

from .encodings import DEFAULT_ENCODING_LAYER27


MAX_UNIX_PATH_LENGTH = 1024 # Bytes. Can be longer

MAX_WINDOWS_PATH_LENGTH = 260

EOL = '\n'

PLATFORM = sys.platform

if 'linux' in PLATFORM:
	PLATFORM = 'lin'

USER_HOME = os.path.expanduser('~')

WIN_LONG_PATH_PREFIX = to_unicode('\\?\\', DEFAULT_ENCODING_LAYER27)
	
WIN_HIDDEN_PATH_PREFIX = to_unicode('\\\\.', DEFAULT_ENCODING_LAYER27)

WIN_STARTUP_FOLDER_GLOBAL = os.path.format_path(
	os.path.join(
		os.getenv(
			'PROGRAMDATA', os.getenv('ProgramData', '%PROGRAMDATA%')
		), 'Microsoft/Windows/Start Menu/Programs/Startup'
	)
)

WIN_STARTUP_FOLDER_CURRENT_USER = os.path.format_path(
	os.path.join(
		os.getenv(
			'APPDATA', os.getenv('AppData', '%APPDATA%')
		), 'Microsoft/Windows/Start Menu/Programs/Startup'
	)
)

RESERVED_WINDOWS_NAMES = ('CON', 'PRN', 'AUX', 'NUL') 
RESERVED_WINDOWS_NAMES += tuple('COM%s' % i for i in prange(1, 10)) 
RESERVED_WINDOWS_NAMES += tuple('LPT%s' % i for i in prange(1, 10))

if PLATFORM == 'win32':
	SYSTEM_FOLDER = os.path.format_path('C:/Windows/System32')
else:
	SYSTEM_FOLDER = os.path.format_path('/sys')

WIN_EXEC_EXT = (
	'exe', 'com', 'bat', 'cmd', 
	'msi', 'msc', 'vbs', 'js', 
	'ps1', 'psm1', 'psd1', 'wsf', 
	'hta', 'dll', 'sys', 'lnk', 
	'cpl', 'vxd', 'py',
	'swf'
)

WIN_SECURITY_PROCESSES = (
	'uiStub.exe',
	'WMIADAP.exe',
	'smartscreen.exe',
	'SystemSettings.exe',
	'SystemSettingsBroker.exe',
	'ShellExperienceHost.exe',
	'SecHealthUI.exe',
	'SIHClient.exe',
	'MpCmdRun.exe',
	'msqmcons.exe',
	'Taskmgr.exe',
	'cmd.exe',
	'powershell.exe'
)


def is_system(path_):
	if not os.path.isabs(path_):
		path_ = os.path.abspath(path_)
	path_ = os.path.realpath(os.path.format_path(path_)).lower()
	return os.path.issubpath(path_, SYSTEM_FOLDER.lower())


def win_add_to_startup(executable, dst_name=None, current_user=True):
	if dst_name is None:
		dst_name = os.path.basename(executable)
	if current_user:
		startup = WIN_STARTUP_FOLDER_CURRENT_USER
	else:
		startup = WIN_STARTUP_FOLDER_GLOBAL
	dst_path = os.path.join(startup, dst_name)
	shutil.copyfile(executable, dst_path)
	return dst_path
