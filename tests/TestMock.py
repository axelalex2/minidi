import minidi
import unittest
from unittest import mock

class Base(minidi.Injectable):
	def func(self) -> str:
		return 'Complicated stuff ...'

class Another(minidi.Injectable):
	def func(self) -> str:
		return 'More complicated stuff ...'

class Super(minidi.Injectable):
	_base: Base
	_another: Another
	def func(self) -> list:
		return [
			self._base.func(),
			self._another.func()
		]
# class SuperInjectable

class TestMock(unittest.TestCase):
	def test(self):
		base = Base()
		base.func = mock.Mock(return_value='Hello, World!')

		another = Another()
		another.func = mock.Mock(return_value='How are you doing?')

		super = Super()
		super._base = base
		super._another = another
		self.assertListEqual(super.func(), ['Hello, World!', 'How are you doing?'])
# class TestMock