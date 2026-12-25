from abc import ABC
from unittest import mock

__INSTANCES = {}

class Injectable(ABC):
	"""Base class for every class to be injected

	The framework minidi relies on objects to handle injections.
	This class is simply an interface other classes should derive from,
	so minidi can detect those classes correctly.

	Three very basic rules an Injectable has to follow:
	1. it must be a stateless class, so it should NOT hold any data or constants,
	2. it must have a default constructor,
	3. if you want to use other Injectables, they have to be type-defined like
	
	class GeneralCache(Injectable):
		_cache_validator: CacheValidator
		_garbage_collector: GarbageCollector

		[...] # additional code
	
	You can think of Injectables as non-static Singletons,
	so they can be exchanged at any time if needed.
	"""

	def __setattr__(self, name: str, value):
		if not isinstance(value, (Injectable, mock.Base)):
			raise TypeError(f"Cannot add non-Injectable or mock as member to an Injectable!")
		super().__setattr__(name, value)

	def after_init(self):
		"""Execute code after the initialization of all dependencies."""
		pass
# class Injectable

def _build_injectable(cls):
	global __INSTANCES
	try:
		instance: Injectable = cls()
	except:
		raise ValueError(f"Injectable '{cls}' cannot be instantiated by default constructor!")
	
	_set_members(instance, cls.__annotations__)
	instance.after_init()
	
	cls_id = _build_injectable_id(cls)
	__INSTANCES[cls_id] = instance
# def _build_injectable

def _build_injectable_id(cls) -> str:
	return f'{cls.__module__}.{cls.__qualname__}'

def _set_members(instance: Injectable, annotations: dict):
	for member_name, inj_type in annotations.items():
		try:
			exec(f'instance.{member_name} = get(inj_type)')
		except ValueError:
			raise ValueError(f"Member {inj_type} of class {type(instance)} has to be of type Injectable!")
# def _set_members

def get(cls) -> Injectable:
	"""Get the specified instance of an Injectable class.

	The heart of minidi.
	This function will return and eventually create the Injectable classes you requested.
	All additional Injectable members will be also created through this function.
	"""
	global __INSTANCES

	if not issubclass(cls, Injectable):
		raise ValueError(f"Argument passed '{cls}' has to be a sub class of Injectable!")
	
	cls_id = _build_injectable_id(cls)
	if cls_id not in __INSTANCES:
		_build_injectable(cls)

	return __INSTANCES[cls_id]
# def get

def set(cls, instance: Injectable):
	"""Set the specified instance to the named class.

	The heart of environment control.
	This function can redirect Implementations from one class to another.
	What exactly is initialized in pInjectableInstance is in the responsibility of the User.
	Best usage is for control over a specific runtime environment (e.g. test vs live).
	"""
	global __INSTANCES

	if not issubclass(type(instance), cls):
		raise ValueError(f"Argument passed '{type(instance)}' has to be a sub class of '{cls}'!")

	__INSTANCES[_build_injectable_id(cls)] = instance
# def set