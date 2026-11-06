from abc import ABC, abstractmethod

class IChair(ABC):
    @abstractmethod
    def get_demensions():
        pass

class SmallChair(IChair):
    def __init__(self):
        super().__init__()
        self._height = 40
        self._width = 40
        self._depth = 40

    def get_demensions(self):
        return f"Height: {self._height}, Width: {self._width}, Depth: {self._depth}"

class MediumChair(IChair):
    def __init__(self):
        super().__init__()
        self._height = 50
        self._width = 50
        self._depth = 50
    def get_demensions(self):
        return f"Height: {self._height}, Width: {self._width}, Depth: {self._depth}"

class BigChair(IChair):
    def __init__(self):
        super().__init__()
        self._height = 60
        self._width = 60
        self._depth = 60

    def get_demensions(self):
        return f"Height: {self._height}, Width: {self._width}, Depth: {self._depth}"

class ChairFactory(ABC):

    @staticmethod
    def get_chair(furniture):
        if "Small" in furniture:
            return SmallChair()
        elif "Medium" in furniture:
            return MediumChair()
        else:
            return BigChair()

class ITable(ABC):
    @abstractmethod
    def get_demensions():
        pass

class SmallTable(ITable):
    def __init__(self):
        super().__init__()
        self._height = 45
        self._width = 45
        self._depth = 45

    def get_demensions(self):
        return f"Height: {self._height}, Width: {self._width}, Depth: {self._depth}"

class MediumTable(ITable):
    def __init__(self):
        super().__init__()
        self._height = 55
        self._width = 55
        self._depth = 55

    def get_demensions(self):
        return f"Height: {self._height}, Width: {self._width}, Depth: {self._depth}"

class BigTable(ITable):
    def __init__(self):
        super().__init__()
        self._height = 65
        self._width = 65
        self._depth = 65

    def get_demensions(self):
        return f"Height: {self._height}, Width: {self._width}, Depth: {self._depth}"

class TableFactory():

    @staticmethod
    def get_table(furniture):
        if "Small" in furniture:
            return SmallTable()
        elif "Medium" in furniture:
            return MediumTable()
        else:
            return BigTable()


class IFurnitureFactory(ABC):
    @staticmethod
    @abstractmethod
    def get_furniture():
        pass


class FurnitureFactory(IFurnitureFactory):
    @staticmethod
    def get_furniture(furniture):
        if "Chair" in furniture:
            return ChairFactory().get_chair(furniture)
        else:
            return TableFactory().get_table(furniture)


furniture1 = FurnitureFactory().get_furniture("SmallChair")
print(f"{furniture1.__class__}: {furniture1.get_demensions()}")

furniture1 = FurnitureFactory().get_furniture("MediumTable")
print(f"{furniture1.__class__}: {furniture1.get_demensions()}")