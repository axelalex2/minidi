# minidi

A minimalistic and easy to use Dependency Injection Framework.
Dependency Injection should help clean up code, reduce coupling, increase cohesion and simplify setups and cleanups of unittests.

## Usage

Best usage of injectables are logic classes, which do not hold any state. It is so to speak non-static static code you can mock away in unittests to not keep dependencies.

Instead of including static code:

```python
canUserAccessFile = FileSystemAccessDetector.canUserAccessFile(userId=1, file='some/path/to/file.txt')
```

this framework allows for non-static code usage:

```python
pFileSystemAccessDetector = minidi.get(FileSystemAccessDetector)
canUserAccessFile = pFileSystemAccessDetector.canUserAccessFile(userId=1, file='some/path/to/file.txt')
```

The non-static code looks very static like, if we would replace all self-accesses with static calls.

```python
class FileSystemAccessDetector(minidi.Injectable):
	# injectables, get initialized via minidi.get if you call minidi.get(FileSystemAccessDetector)
	pFileShareRegister: FileShareRegister
	pFileSystem: FileSystem
	
	def canUserAccessFile(self, userId: int, file: str) -> bool:
		if self.pFileSystem.isPublicFile(file):
			return True

		sharedUserIds = self.pFileShareRegister.getSharedUserIds(userId)
		if self.pFileSystem.isProtectedFile(file) and (userId in sharedUserIds):
			return True
		
		ownerUserId = self.pFileSystem.getOwnerUserId(file)
		if self.pFileSystem.isPrivateFile(file) and (ownerUserId == userId):
			return True
		
		return False
```

But this implementation opens up the code to be tested without the need of a real FileShareRegister or FileSystem, and therefor real file.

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
		# the dependencies get injected from the outside right here, and for the test, the dependencies got mocked
		pFileSystemAccessDetector.pFileShareRegister = pFileShareRegister
		pFileSystemAccessDetector.pFileSystem = pFileSystem
		self.assertTrue(pFileSystemAccessDetector.canUserAccessFile(1, 'some/path/to/file.txt')

		pFileShareRegister.getSharedUserIds.assert_called_once_with(1)

		pFileSystem.getOwnerUserId.assert_not_called()
		pFileSystem.isPublicFile.assert_called_once_with('some/path/to/file.txt')
		pFileSystem.isProtectedFile.assert_called_once_with('some/path/to/file.txt')
		pFileSystem.isPrivateFile.assert_not_called()
```

And boom, easy maintainable code with less dependencies.