from abc import ABC, abstractmethod

class IProtoType(ABC):
    @staticmethod
    @abstractmethod
    def clone():
        pass
class MyClass(IProtoType):
    def __init__(self, field) -> None:
        self.field = field
    
    def clone(self): # type: ignore
        return type(self)(
            self.field
        )
    # type(self)	Actual class of the current instance
    # cls	Class passed to a class method
    # type(self)(...)	Create a new instance of the current object's class
    # cls(...)	Create a new instance of the class method's class
    # @classmethod
    # def clone(cls, obj):
    #     return cls(obj.field)
    
    def __str__(self) -> str:
        return f"{id(self)},field: {self.field}, type: {type(self.field)}"
    
object1 = MyClass([1, 2, 3, 4])
print(object1)

object2 = object1.clone()
print(object2)

object1.field[2] = 8
print(object1)
print(object2)
