from abc import ABC, abstractmethod


class LibraryItem(ABC):
    @abstractmethod
    def show_info(self):
        pass


class Person(ABC):
    @abstractmethod
    def show_info(self):
        pass