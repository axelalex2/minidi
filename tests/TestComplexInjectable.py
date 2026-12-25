import minidi
import unittest

class Base(minidi.Injectable):
	def base_func(self) -> str:
		return 'Hello, World!'

class Another(minidi.Injectable):
	def another_func(self) -> str:
		return 'How are you doing?'

class Super(minidi.Injectable):
	_base: Base
	_another: Another
	def super_func(self) -> list:
		return [
			self._base.base_func(),
			self._another.another_func()
		]

class TestComplexInjectable(unittest.TestCase):
	def test(self):
		super = minidi.get(Super)
		self.assertIsInstance(super, Super)
		self.assertListEqual(super.super_func(), ['Hello, World!', 'How are you doing?'])

		base = minidi.get(Base)
		self.assertIsInstance(base, Base)
		self.assertIs(base, super._base)

		another = minidi.get(Another)
		self.assertIsInstance(another, Another)
		self.assertIs(another, super._another)
# class TestComplexInjectable