import minidi
import unittest

class State(minidi.Injectable):
	_id: int = 42
	_state: str = 'Hello, World!'

	def getId(self) -> int:
		return self._id
	
	def getState(self) -> str:
		return self._state

class TestStateInjectable(unittest.TestCase):
	def test(self):
		state = State()
		self.assertEqual(state.getId(), 42)
		self.assertEqual(state.getState(), 'Hello, World!')

		self.assertRaises(ValueError, minidi.get, State)
# class TestStateInjectable