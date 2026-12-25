# minidi

A minimalistic and easy to use Dependency Injection Framework.
Dependency Injection should help clean up code, reduce coupling, increase cohesion and simplify setups and cleanups of unittests.

## Usage

Normally, you would see code like this:

```python
can_access = FileSystemAccessManager.can_user_access_file(user_id=1, file='some/path/to/file.txt')
```

This static function call is easy to access, but since the dependencies of `FileSystemAccessManager` are hard coded into it, we cannot test the class in isolation.

```python
manager = FileSystemAccessManager()
manager._share_register = share_register # some instances used earlier already
manager._file_system = FileSystem()
can_access = manager.can_user_access_file(user_id=1, file='some/path/to/file.txt')
```

The non-static approach is already better, since we now have influence over the instances we give the `FileSystemAccessManager` to work with. This enables dependency injection and isolation testing, but this would be tedious to write. Just imagine a logic class needing 6 different dependencies. You can save time with:

```python
manager = minidi.get(FileSystemAccessManager)
can_access = manager.can_user_access_file(user_id=1, file='some/path/to/file.txt')
```

And we are done.

Now how can we make this magic happen?
1. `FileSystemAccessManager` is derived from the otherwise empty interface `minidi.Injectable`
2. we annotate our dependencies, which have to derive from `minidi.Injectable` as well
3. we code our logic functions as we would normally do

```python
class FileSystemAccessManager(minidi.Injectable):
	# injectables, get initialized via minidi.get if you call minidi.get(FileSystemAccessManager)
	_share_register: FileShareRegister
	_file_system: FileSystem
	
	def can_user_access_file(self, user_id: int, file: str) -> bool:
		[...] # dependencies available via self._share_register and self._file_system
```

This implementation opens up the code to be tested without the need of a real `FileShareRegister` or `FileSystem` and makes testing much easier:

```python
class TestFileSystemAccessManager(unittest.TestCase):
	def test_can_user_access_file(self):
		# we don't want to initialize the dependencies over minidi.get,
		# this would keep the problems the exact same as with static code;
		# instead we use Mocks to fake underlying functionality to only test what we want to test here
		share_register = FileShareRegister()
		share_register.get_shared_user_ids = unittest.mock.Mock(return_value=[1,2,5,7])

		file_system = FileSystem()
		file_system.get_owner_user_id = unittest.mock.Mock(return_value=3)
		file_system.is_public_file = unittest.mock.Mock(return_value=False)
		file_system.is_protected_file = unittest.mock.Mock(return_value=True)
		file_system.is_private_file = unittest.mock.Mock(return_value=False)

		manager = FileSystemAccessManager()
		# manually injected dependencies right here
		manager._share_register = share_register
		manager._file_system = file_system

		[...] # run test with assertions
```

Now we have easy maintainable code with less hard coded dependencies.

## Technical Information

- you CANNOT give an `Injectable` any other member other than `Injectable`s, except for non-annotated constants - they are designed to work stateless like global functions, but with the benefit of replaceability
- `minidi.get()` can only fill the dependencies you have annotated in your class
- `minidi` will hold all created Injectables indefinitely, until your program gets terminated - still better than static code, which will be allocated right at the start of the program
- `minidi.set()` allows to use different implementations of classes, depending on your runtime environment - see `tests/TestSet.py` for an example