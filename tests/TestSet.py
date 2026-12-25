from abc import abstractmethod
import minidi
import unittest

class Interface(minidi.Injectable):
	@abstractmethod
	def execute(self) -> str:
		pass

class Invalid(minidi.Injectable):
	def execute(self) -> str:
		return 'invalid'

class EnvLive(Interface):
	def execute(self) -> str:
		return 'live'

class EnvTest(Interface):
	def execute(self) -> str:
		return 'test'

class TestSet(unittest.TestCase):
	def test_interface(self):
		self.assertRaises(ValueError, minidi.get, Interface)

	def test_invalid(self):
		invalid = minidi.get(Invalid)
		self.assertRaises(ValueError, minidi.set, Interface, invalid)

	def test_live(self):
		live = minidi.get(EnvLive)
		minidi.set(Interface, live)

		interface: Interface = minidi.get(Interface)
		self.assertEqual(interface.execute(), 'live')
		self.assertIs(interface, live)

	def test_test(self):
		test = minidi.get(EnvTest)
		minidi.set(Interface, test)

		interface: Interface = minidi.get(Interface)
		self.assertEqual(interface.execute(), 'test')
		self.assertIs(interface, test)
# class TestSet(unittest.TestCase)