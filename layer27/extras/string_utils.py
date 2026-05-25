# -*- coding: utf-8 -*-
from __future__ import division
from __future__ import unicode_literals
from __future__ import print_function


import string

from random import choice

from ..encodings import ASCII_CODE_MAX

from ..aliases import (
	prange,
	chr_func,
	zip_func
)


DIGITS_SET = frozenset(string.digits)

ASCII_SET = frozenset(string.ascii_letters)

PRINTABLE_SET = frozenset(string.printable)


def is_ascii(str_):
	return all(ord(c) <= ASCII_CODE_MAX for c in str_)


def is_number(str_):
	try:
		float(str_)
		return True
	except Exception:
		return False


def is_printable(str_):
	return all(c in PRINTABLE_SET for c in str_)


def is_sub_in(str_, sub, or_sep='|', and_sep='&', ignore_case=False):
	if not str_ and not sub:
		return True
	if not str_ and sub:
		return False
	if not sub:
		return True
	if ignore_case:
		str_, sub = str_.lower(), sub.lower()
		or_sep, and_sep = or_sep.lower(), and_sep.lower()
	and_res = True
	for subs in sub.split(and_sep):
		if not subs:
			continue
		or_res = False
		for s in subs.split(or_sep):
			if not s:
				continue
			if s in str_:
				or_res = True
				break
		if not or_res:
			and_res = False
			break
	return and_res


def all_in(str_, chars):
	str_set = frozenset(str_)
	return all(c in str_set for c in chars)


def remove_chars(str_, chars):
	if not isinstance(chars, (set, frozenset)):
		chars = frozenset(chars)
	return ''.join(c for c in str_ if c not in chars)


def to_codes(str_):
	return (ord(c) for c in str_)


def from_codes(codes):
	return (chr(c) if c <= ASCII_CODE_MAX else chr_func(c) for c in codes)


def str_similarity(str1, str2):
	if not str1 and not str2:
		return 1.
	if not str1 or not str2:
		return 0.
	if str1 == str2:
		return 1.
	len1, len2 = len(str1), len(str2)
	min_ = min(len1, len2)
	common = sum(1 for c1, c2 in zip_func(str1, str2) if c1 == c2)
	if common == 0.:
		return 0.
	k1 = 1. * common / min_
	max_ = max(len1, len2)
	k2 = 1. * min_ / max_
	return k1 * k2


def split_into_chunks(str_, chunk_size):
	if chunk_size <= 0:
		raise ValueError(
			'Chunk size must be greater than 0! Got: %s.' % chunk_size
		)
	i = 0
	str_len = len(str_)
	if str_len < chunk_size:
		yield str_
		i = str_len
	j = i + chunk_size
	while j <= str_len:
		yield str_[i : j]
		i += chunk_size
		j += chunk_size
	if i < str_len:
		yield str_[i: ]


def sliding_windows(str_, window):
	if window <= 0:
		raise ValueError('window must be greater than 0! Got: %s.' % window)
	i = 0
	str_len = len(str_)
	if str_len < window:
		yield str_
		i = str_len
	j = i + window
	while j <= str_len:
		yield str_[i : j]
		i += 1
		j += 1
	if j < str_len:
		yield str_[i: ]


def common_prefix_len(str1, str2):
	res = 0
	for c1, c2 in zip_func(str1, str2):
		if c1 != c2:
			break
		res += 1
	return res


def longest_common_substring(a, b):
	if not a or not b:
		return ''
	n, m = len(a), len(b)
	prev = [0] * (m + 1)
	best_len = 0
	best_end = 0
	for i in prange(1, n + 1):
		cur = [0] * (m + 1)
		ai = a[i-1]
		for j in prange(1, m + 1):
			if ai == b[j-1]:
				cur[j] = prev[j-1] + 1
				if cur[j] > best_len:
					best_len = cur[j]
					best_end = i
		prev = cur
	return a[best_end - best_len: best_end]


def random_str(length, alphabet=string.ascii_letters):
	return ''.join(choice(alphabet) for _ in prange(length))


def collision_str(
	str_, 
	num_str=1,
	hash_func=hash,
	alphabet=string.ascii_letters, 
	length=None, 
	max_attempts=100
):
	if length is None:
		length = len(str_)
	target_hash = hash_func(str_)
	while max_attempts > 0:
		max_attempts -= 1
		col_str = random_str(length, alphabet)
		if hash_func(col_str) != target_hash:
			continue
		if col_str == str_:
			continue
		yield col_str
		num_str -= 1
		if num_str <= 0:
			break


def generate_str_from_hash(
	hash_value, 
	hash_func=hash,
	max_length=100,
	max_attempts=100,
	alphabet=string.ascii_letters
):
	for i in prange(1, max_length + 1):
		n = max_attempts
		while n > 0:
			str_ = random_str(i, alphabet)
			if hash_func(str_) == hash_value:
				return str_
			n -= 1
	return None
