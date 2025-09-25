from __future__ import annotations
from abc import ABC, abstractmethod


class Person(ABC):
	def __init__(self, name: str, identifier: str) -> None:
		self._name = name
		self._identifier = identifier

	@property
	def name(self) -> str:
		return self._name

	@property
	def identifier(self) -> str:
		return self._identifier

	@abstractmethod
	def authenticate(self, secret: str) -> bool:
		raise NotImplementedError


class Customer(Person):
	def authenticate(self, secret: str) -> bool:
		return secret == '1234'


class Teller(Person):
	def authenticate(self, secret: str) -> bool:
		return secret == 'teller'


class Manager(Person):
	def authenticate(self, secret: str) -> bool:
		return secret == 'manager'
