import minidi
import unittest
from unittest import mock

class Base(minidi.Injectable):
	def base_func(self) -> str:
		return 'Hello, World!'

class Super(minidi.Injectable):
	_base: Base
	def after_init(self):
		self._base.base_func()

class TestAfterInit(unittest.TestCase):
	def test(self):
		base: Base = minidi.get(Base)
		base.base_func = mock.Mock()

		super: Super = minidi.get(Super)
		self.assertIs(super._base, base)

		base.base_func.assert_called_once()
# class TestAfterInit