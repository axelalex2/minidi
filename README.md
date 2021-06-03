# minidi

A minimalistic and easy to use Dependency Injection Framework.
Dependency Injection should help clean up code, reduce coupling, increase cohesion and simplify setups and cleanups of unittests.

## Usage

Best usage of injectables are logic classes, which do not hold any state. It is so to speak non-static static code you can mock away in unittests to not keep dependencies.

So lets look at a simple example of a restrictive filesystem access detection, with dependencies in the form of injectables. The filesystem acts as follows:
- private file = owner only access
- protected file = registered users access
- public file = everyone access

```python
class FileSystemAccessDetector(minidi.Injectable):
	# injectables, get initialized via minidi.get if you call minidi.get(FileSystemAccessDetector)
	pFileShareRegister: FileShareRegister
	pFileSystem: FileSystem
	
	def canUserAccessFile(self, userId: int, file: str) -> bool:
		if pFileSystem.isPublicFile(file):
			return True

		sharedUserIds = pFileShareRegister.getSharedUserIds(userId)
		if pFileSystem.isProtectedFile(file) and (userId in sharedUserIds):
			return True
		
		ownerUserId = pFileSystem.getOwnerUserId(file)
		if pFileSystem.isPrivateFile(file) and (ownerUserId == userId):
			return True
		
		return False
```

If you want to test this code, you do not need an actual user and/or filesystem setup to run the actual code, we can now pretend we run the code on the filesystem to keep coverage of our own class as high as possible.

```python
class TestFileSystemAccessDetector(unittest.TestCase):
	def test_CanUserAccessFile_Protected(self):
		# we don't want to initialize the dependencies over minidi.get,
		# this would keep the problems the exact same as with static code
		# instead we mock
		pFileShareRegister = FileShareRegister()
		pFileShareRegister.getSharedUserIds = unittest.mock.Mock(return_value=[1,2,5,7])

		pFileSystem = FileSystem()
		pFileSystem.getOwnerUserId = unittest.mock.Mock(return_value=3)
		pFileSystem.isPublicFile = unittest.mock.Mock(return_value=False)
		pFileSystem.isProtectedFile = unittest.mock.Mock(return_value=True)
		pFileSystem.isPrivateFile = unittest.mock.Mock(return_value=False)

		pFileSystemAccessDetector = FileSystemAccessDetector()
		self.assertTrue(pFileSystemAccessDetector.canUserAccessFile(1, 'some/path/to/file.txt')

		pFileShareRegister.getSharedUserIds.assert_called_once_with(1)

		pFileSystem.getOwnerUserId.assert_not_called()
		pFileSystem.isPublicFile.assert_called_once_with('some/path/to/file.txt')
		pFileSystem.isProtectedFile.assert_called_once_with('some/path/to/file.txt')
		pFileSystem.isPrivateFile.assert_not_called()
```

And there, we don't need to run the real file system or a real share register anymore to test the functionality of the new class.