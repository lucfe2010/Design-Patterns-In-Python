from abc import ABC, abstractmethod

class IChair(ABC):
    @staticmethod
    @abstractmethod
    def get_dimensions():
        pass

class SmallChair(IChair):
    def __init__(self):
        self.height = 40
        self.width = 40
        self.depth = 40
    def get_dimensions(self):
        return f"Height: {self.height}, Width: {self.width}, Depth: {self.depth}."
    
class MediumChair(IChair):
    def __init__(self):
        self.height = 60
        self.width = 60
        self.depth = 60
    def get_dimensions(self):
        return f"Height: {self.height}, Width: {self.width}, Depth: {self.depth}."
    
class LargeChair(IChair):
    def __init__(self):
        self.height = 100
        self.width = 100
        self.depth = 100
    def get_dimensions(self):
        return f"Height: {self.height}, Width: {self.width}, Depth: {self.depth}."

class ChairFactory():
    @staticmethod
    def get_chair(type):
        if type == "small_chair":
            return SmallChair()
        elif type == "medium_chair":
            return MediumChair()
        else:
            return LargeChair()

chair1 = ChairFactory().get_chair("small_chair")
print(chair1.get_dimensions())