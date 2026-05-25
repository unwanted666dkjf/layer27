# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from __future__ import print_function


from layer27.aliases import (
	prange,
	print_func,
	input_func,
	eval_input,
	next_func_ex
)

from layer27.coding import (
	stdout_encoding,
	to_bytes,
	to_unicode,
	encode_list,
	decode_list
)

from layer27.os_wrapper import os as wos

from layer27.platform_specific import (
	is_system,
	SYSTEM_FOLDER,
	win_add_to_startup,
	WIN_STARTUP_FOLDER_GLOBAL,
	WIN_STARTUP_FOLDER_CURRENT_USER
)

from layer27.shutil_wrapper import shutil

from layer27.command_runner import run_command

from layer27.extras.path import (
	Path,
	Filename
)

from layer27.extras.decorators import perf_meter


@perf_meter
def walk_cwd(as_path=False):	# almost no difference in speed
	with open('some_random', 'wb') as file_:
		for filepath in wos.path.everyone('/', recurse=True):
			if as_path:
				path = Path(filepath)
				try:
					path = path.as_bytes
				except UnicodeEncodeError:
					path = to_bytes(path.as_unicode, encoding='utf-8')
			else:
				try:
					path = to_bytes(filepath)
				except UnicodeEncodeError:
					path = to_bytes(filepath, encoding='utf-8')
			try:
				file_.write(to_bytes('\n'))
			except UnicodeEncodeError:
				file_.write(to_bytes('\n', encoding='utf-8'))


def play():
	import itertools
	from layer27.extras.range_class import RangeClass
	from layer27.extras.string_utils import is_number, collision_str, generate_str_from_hash
	from layer27.extras.lazy_funcs import is_property
	from layer27.extras.decorators import shutup_exception, perf_meter_func
	from layer27.extras.functools27 import lru_cache, total_ordering, class_validating
	from layer27.extras.mixins.attributable import Attributable
	from layer27.extras.mixins.stringable import Stringable
	from layer27.extras.mixins.hashed import Hashed
	from layer27.extras.split_file import split_file, merge_splitted_parts, find_splitted_parts
	from layer27.extras.eternal_generator import EternalGenerator
	from layer27.extras.lazy_funcs import write_exception
	
	
#	write_exception('hi', 'hi.txt')
#	return
	
#	r1 = walk_cwd()
#	r2 = walk_cwd(as_path=True)
#	print('Without path: %s.' % r1)
#	print('With path: %s.' % r2)
#	return
	
	fname = Filename.random_filename(7)
	print(fname)
	print(fname.name)
	print(fname.ext)
	print(fname.fullname)
	p1 = Path(SYSTEM_FOLDER)
	print(p1.split.fullpath)
	print(p1.full_split.fullpath)
	print(str(p1))
	print(repr(p1))
	print(bool(p1))
	print(hash(p1))
	print(p1.as_charstr)
	print(p1.as_wcharstr)
	print(p1.as_unicode)
	print(p1.as_bytes)
	print(p1 == p1.copy)
	p2 = p1 + '1040'
	print(p1 != p2)
	print(p1)
	print(p2)
	print(p1 / '1040')
	print(p1 // '1040')
	
	n = p1.copy
	n += '1040'
	print(n)
	n = p1.copy
	n /= '1040'
	print(n)
	n = p1.copy
	n //= '1040'
	print(n)
	
	print(p2 - p1)
	n = p2.copy
	n -= p1
	print(n)
	print(p1 - p2)
	
	print(Path(wos.getcwd()) / 'dist' / 'end')
	p1 = Path(wos.path.join(wos.getcwd(), 'Аква танцует.mp4'))
	print(p1.dirname)
	print(p1.basename)
	print(p1.name_noext)
	print(p1.ext)
	print(p1.split)
	print(p1.splitext)
	print(p1.full_split)
	print(Path.from_filename(p1.splitext))
	print(Path.from_splitted_path(p1.split))
	print(Path.from_full_splitted_path(p1.full_split))
	print(p1.add_ext('.gz'))
	print(p1.replace_ext('mkv'))
	print(p1.replace_name('AquaGoddess'))
	print(p1.replace_basename('Water.mkv'))
	print(p1.replace_dirname(SYSTEM_FOLDER))
	print(p1.dirname / Path('Luna'))
	print(Path(SYSTEM_FOLDER).join('Luna'))
	print(p1.is_subpath(p1.dirname))
	
	print_func('%s exists? %s.' % (p1.as_unicode, p1.exists))
	print_func('Is %s dir? %s.' % (p1.as_unicode, p1.is_dir))
	print_func('Is %s abs? %s.' % (p1.as_unicode, p1.is_abs))
	print_func('Is %s file? %s.' % (p1.as_unicode, p1.is_file))
	print_func('Realpath for %s: %s.' % (p1.as_unicode, p1.realpath))
	print_func('Name without extension for %s: %s.' % (p1.as_unicode, p1.name_noext))
	print_func(Path('Luna').abspath)
	return
	
	
	parts = find_splitted_parts('comade')
	merge_splitted_parts(parts, './merged_comade.exe', delete_parts=True)
	return
	
	from layer27.aliases import math_round
	
	p1, p2 = SYSTEM_FOLDER, wos.path.join(SYSTEM_FOLDER, '1040')
	print('%s - %s: %s.' % (p1, p2, wos.path.subtract(p1, p2)))
	print('%s - %s: %s.' % (p2, p1, wos.path.subtract(p2, p1)))
	print('%s - %s: %s.' % (p1, p1, wos.path.subtract(p1, p1)))
	return
	
	a = lambda x: (i * 2 for i in prange(x))
	
	b = lambda x: (i * 3 for i in prange(x))
	
	x = 5
	gen1 = EternalGenerator(a, args=(x,))
	gen2 = EternalGenerator(b, args=(x,))
	for _ in prange(11):
		print('i * 2: %s. i * 3: %s.' % (gen1.get_next(), gen2.get_next()))
	return
	
	
	a = (i * 2 for i in prange(5))
	for i in prange(9):
		print(next_func_ex(a))
	return

	r = win_add_to_startup('./comade.exe')
	print(r)
	print('Deleted: %s.' % shutil.rm(r))
	return
	
	print(wos.path.add_ext('Luna', 'super'))
	print('%s. Exists? %s.' % (WIN_STARTUP_FOLDER_CURRENT_USER, wos.path.isdir(WIN_STARTUP_FOLDER_CURRENT_USER)))
	return
	
	str_ = 'DEF'
	res = generate_str_from_hash(hash(str_), max_length=len(str_) + 1, max_attempts=100000)
	print(res)
	
	assert math_round(0) == 0
	assert math_round(1) == 1
	assert math_round(1.25) == 1.25
	assert math_round(1.2567) == 1.2567
	assert math_round(1.25678) == 1.2568
	assert math_round(1.25695) == 1.257
	assert math_round(1.999) == 1.999
	assert math_round(1.9999) == 1.9999
	assert math_round(1.99999) == 2.
	assert math_round(1.3456, precision=3) == 1.346
	assert math_round(1.3456, precision=2) == 1.35
	assert math_round(1.3456, precision=6) == 1.3456
	assert math_round(0.9995, precision=3) == 1.
	assert math_round(-1.00006, precision=4) == -1.0001
	assert math_round(0.99995, precision=4) == 1.
	
	r = RangeClass(0, 15, 2)
	print('Range. Start: %s. Stop: %s. Step: %s.' % (r.start, r.stop, r.step))
	for n in r.generate:
		print('Range gen: %s.' % n)
	
	print('+5: %s.' % is_number('+5'))
	print('-5: %s.' % is_number('-5'))
	print('+-5: %s.' % is_number('+-5'))
	print('-+5: %s.' % is_number('-+5'))
	print('5: %s.' % is_number('5'))
	print('5.: %s.' % is_number('5.'))
	print('5.4: %s.' % is_number('5.4'))
	print('+5.: %s.' % is_number('+5.'))
	print('-5.: %s.' % is_number('-5.'))
	print('+-5.: %s.' % is_number('+-5.'))
	print('-+5.: %s.' % is_number('-+5.'))
	

	@lru_cache(25)
	def factorial(n, res=1):
		if n <= 1:
			return res
		res *= n
		return factorial(n - 1, res)

	
	for x in prange(25):
		print('Factorial %s: %s.' % (x, factorial(x)))

	
	@total_ordering(generate_hash=True)
	@class_validating
	class V2(Stringable):

		__slots__ = '__x', '__y'


		def __init__(self, x, y):
			self.__x = x
			self.__y = y

		@property
		def x(self):
			return self.__x

		@property
		def y(self):
			return self.__y

		@shutup_exception(silent=False)
		def validate_self_x(self):
			if not isinstance(self.__x, (int, float)):
				raise TypeError('x must me either int or float!')
			return True


	print(V2(1, 2) == V2(1, 2))
	print(V2(1, 2) >= V2(1, 2))
	print(V2(1, 2) <= V2(1, 2))
	print(V2(3, 4) > V2(1, 2))
	print(V2(1, 2) < V2(3, 4))
	v = V2(23, 1)
	print(v)
	print('Hash: %s' % hash(v))
	print(is_property(v, 'x'))


def main():
	s = input_func('Enter something: ')
	print('Got: %s.' % s)
	s = eval_input('Enter value: ')
	print('Type of value: %s.' % type(s).__name__)
#	return
	try:
		to_unicode(None)
	except Exception as e:
		print(str(e))
	print(stdout_encoding())
	hard_file = 'archive.tar.gz'
	print('gz path: %s. xz path: %s.' % (hard_file, wos.path.replace_ext(hard_file, '.xz')))
	encode_list([1, None, to_bytes('KWA'), to_unicode('Луна'), []])
	decode_list([1, None, to_bytes('KWA'), to_unicode('Луна'), []])
	wos.encoding = stdout_encoding()
	aqua_file = wos.path.abspath('Аква танцует.mp4')
	copy = wos.path.join(
		wos.path.dirname(aqua_file), 'Aqua.mp4'
	)
	shutil.copy(aqua_file, copy)
	wos.remove(copy)
	shutil.copy2(aqua_file, copy)
	wos.remove(copy)
	shutil.copyfile(aqua_file, copy)
	shutil.move(copy, './AAA.mp4')
	shutil.rename('./AAA.mp4', './aqua_goddess.mp4')
	shutil.rm('./aqua_goddess.mp4')
	udir = wos.path.expanduser('~')
	print(wos.path.split(udir))
	print(wos.path.get_ext(aqua_file))
	print(wos.path.merge_filename('aqua', 'flood'))
	print(wos.path.remove_external_parentheses('\"\\Projects\\Python\\Python27\\layer27\"'))
	print(wos.path.replace_ext(aqua_file, 'flood'))
	print(wos.path.add_ext(aqua_file, 'flood'))
	print(wos.path.getmtime(aqua_file))
	print(wos.path.getatime(aqua_file))
	print(wos.path.getsize(aqua_file))
	print(wos.stat(aqua_file))
	for file_ in wos.path.only_files('.'):
		print(file_)
	for d in wos.path.only_dirs('.'):
		print(d)
		recursive_size = wos.path.get_directory_size(d, recurse=True)
		norecursive_size = wos.path.get_directory_size(d, recurse=False)
		print('Recurse size: %s. Non-recurse size: %s.' % (recursive_size, norecursive_size))
	shutil.copytree('./layer27', './layer27_copy')
	shutil.rm('./layer27_copy', recurse=True)
	shutil.cp('./layer27', './layer27_copy')
	shutil.rm('./layer27_copy', recurse=True)
	shutil.cp('./Аква танцует.mp4', './Аква -- мастер.mp4')
	shutil.rm('./Аква -- мастер.mp4', recurse=True)
	
	try:
		from layer27.extras.ctypes_winstuff import (
			set_wallpaper,
			set_process_dpi_aware,
			get_desktop_resolution,
			set_wallpaper_ascii_path
		)
		
		change_wp = False
		
		if change_wp:
			wp_path = wos.path.abspath('./luna.jpg')
			set_wallpaper(wp_path)
			#set_wallpaper_ascii_path(wp_path)
		set_process_dpi_aware()
		width, height = get_desktop_resolution()
		print('Desktop resolution: %sx%s' % (width, height))
	except Exception as e:
		print(str(e))
	print(
		'User\'s windows startup folder: %s. Exists: %s.' % (
			WIN_STARTUP_FOLDER_CURRENT_USER,
			wos.path.exists(WIN_STARTUP_FOLDER_CURRENT_USER)
		)
	)
	print(
		'Global windows startup folder: %s. Exists: %s.' % (
			WIN_STARTUP_FOLDER_GLOBAL,
			wos.path.exists(WIN_STARTUP_FOLDER_GLOBAL)
		)
	)
	print('System folder: %s. Exists: %s.' % (SYSTEM_FOLDER, wos.path.isdir(SYSTEM_FOLDER)))
	print('Is %s really system? %s.' % (SYSTEM_FOLDER, is_system(SYSTEM_FOLDER)))
	false_system = wos.path.join(wos.path.dirname(SYSTEM_FOLDER), 'System32_evil')
	print('Is %s really system? %s.' % (false_system, is_system(false_system)))
	dir_system = wos.path.dirname(SYSTEM_FOLDER)
	print('Is %s subpath for %s? %s.' % (dir_system, SYSTEM_FOLDER, wos.path.issubpath(SYSTEM_FOLDER, dir_system)))
	print('Is %s subpath for %s? %s.' % (SYSTEM_FOLDER, dir_system, wos.path.issubpath(dir_system, SYSTEM_FOLDER)))
#	print(err)


if __name__ == '__main__':
	play()
#	main()


# python -m setup bdist_wheel
