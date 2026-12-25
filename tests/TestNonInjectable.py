import minidi
import unittest

class Simple:
	def func(self) -> str:
		return 'Hello, World!'

class TestNonInjectable(unittest.TestCase):
	def test(self):
		simple = Simple()
		self.assertEqual(simple.func(), 'Hello, World!')

		self.assertRaises(ValueError, minidi.get, Simple)
# class TestNonInjectable