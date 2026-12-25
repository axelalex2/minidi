import minidi
import unittest

class Base(minidi.Injectable):
	_msg: str = 'Hello, World!'
	def func(self) -> str:
		return self._msg

class Another(minidi.Injectable):
	_msg: str = 'How are you doing?'
	def func(self) -> str:
		return self._msg

class Super(minidi.Injectable):
	_base: Base
	_another: Another
	def func(self) -> list:
		return [
			self._base.func(),
			self._another.func()
		]

class TestStateBaseInjectable(unittest.TestCase):
	def test(self):
		super = Super()
		super._base = Base()
		super._another = Another()

		self.assertIsInstance(super, Super)
		self.assertListEqual(super.func(), ['Hello, World!', 'How are you doing?'])

		self.assertRaises(ValueError, minidi.get, Super)
		self.assertRaises(ValueError, minidi.get, Base)
		self.assertRaises(ValueError, minidi.get, Another)
# class TestStateBaseInjectable