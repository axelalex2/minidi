import minidi
import unittest

class Base(minidi.Injectable):
	def func(self) -> str:
		return 'Hello, World!'

class NonDefault(minidi.Injectable):
	_base: Base
	def __init__(self, base: Base):
		self._base = base

	def func(self) -> str:
		return self._base.func()

class TestNonDefaultInjectable(unittest.TestCase):
	def test(self):
		base = Base()
		non_default = NonDefault(base)
		self.assertEqual(non_default.func(), 'Hello, World!')

		self.assertRaises(ValueError, minidi.get, NonDefault)
# class TestNonDefaultInjectable