import minidi
import unittest

class Simple(minidi.Injectable):
	def func(self) -> str:
		return 'Hello, World!'

class TestSimpleInjectable(unittest.TestCase):
	def test(self):
		simple = minidi.get(Simple)
		self.assertIsInstance(simple, Simple)
		self.assertEqual(simple.func(), 'Hello, World!')

		same = minidi.get(Simple)
		self.assertIs(same, simple)
# class TestSimpleInjectable