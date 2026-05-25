# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from __future__ import print_function
from __future__ import division


from ..os_wrapper import os

from ..aliases import int_func


CHUNK_SIZE = 1024 * 4


def split_file(filepath, num_parts, part_prefix='part_', chunk_size=CHUNK_SIZE, delete_original=False):
	dirname, fname = os.path.split(filepath)
	fsize = os.path.getsize(filepath)
	name, ext = os.path.splitext(fname)
	ext = ext.lstrip(os.extsep)
	part_size = fsize // num_parts
	i = 0
	divided = False
	with open(filepath, 'rb') as file_:
		while not divided:
			bytes_written = 0
			part_name = os.path.merge_filename(part_prefix + name + str(i), ext)
			out_file = os.path.join(dirname, part_name)
			with open(out_file, 'ab') as part:
				while bytes_written < part_size:
					buf = file_.read(chunk_size)
					if not buf:
						divided = True
						break
					part.write(buf)
					bytes_written += chunk_size
			if os.path.getsize(out_file) >= part_size and i != num_parts - 1:
				yield i, out_file
				i += 1
			if divided:
				yield i, out_file
	if delete_original:
		os.remove(filepath)


def split_file_by_size(filepath, size_bytes, part_prefix='part_', chunk_size=CHUNK_SIZE, delete_original=False):
	fsize = os.path.getsize(filepath)
	num_parts = fsize // size_bytes
	for i, out_file in split_file(filepath, num_parts, part_prefix, chunk_size, delete_original):
		yield i, out_file


def find_splitted_parts(original_filename, target_dir='.', ext='exe', part_prefix='part_'):
	ext = ext.lstrip(os.extsep)
	for name in os.listdir(target_dir):
		path = os.path.join(target_dir, name)
		if not os.path.isfile(path):
			continue
		if original_filename not in name:
			continue
		part_name, part_ext = os.path.splitext(name)
		if part_ext.lstrip(os.extsep) != ext:
			continue
		if not part_name.startswith(part_prefix):
			continue
		orig_name, _ = os.path.splitext(original_filename)
		num = int_func(part_name.replace(part_prefix, '').replace(orig_name, ''))
		yield num, path


def merge_splitted_parts(splitted_parts_generator, dst, chunk_size=CHUNK_SIZE, delete_parts=False):
	sorted_parts = sorted(splitted_parts_generator, key=lambda x: x[0])
	with open(dst, 'wb') as out_file:
		for _, path in sorted_parts:
			with open(path, 'rb') as in_file:
				while True:
					buf = in_file.read(chunk_size)
					if not buf:
						break
					out_file.write(buf)
			if delete_parts:
				os.remove(path)