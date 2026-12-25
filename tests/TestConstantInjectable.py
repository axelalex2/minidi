import minidi
import unittest

class Typed(minidi.Injectable):
	SOME_CONSTANT: str = 'typed constant'
	def get_const(self) -> str:
		return self.SOME_CONSTANT

class Typeless(minidi.Injectable):
	SOME_CONSTANT = 'typeless constant'
	def get_const(self) -> str:
		return self.SOME_CONSTANT

class TestConstantInjectable(unittest.TestCase):
	def test(self):
		typeless = Typeless()
		self.assertEqual(typeless.get_const(), 'typeless constant')

		typeless = minidi.get(Typeless)
		self.assertIsInstance(typeless, Typeless)
		self.assertEqual(typeless.get_const(), 'typeless constant')

		def try_reassign():
			typeless.SOME_CONSTANT = 'some new constant'
		self.assertRaises(TypeError, try_reassign)

		typed = Typed()
		self.assertEqual(typed.get_const(), 'typed constant')
		self.assertRaises(ValueError, minidi.get, Typed)
# class TestConstantInjectable