from abc import ABC, abstractmethod
import copy

class IProtoType(ABC):
    @staticmethod
    @abstractmethod
    def clone():
        pass

class Document(IProtoType):
    def __init__(self, name, l) -> None:
        self.name = name
        self.list = l

    def clone(self, mode):
        if mode == 1:
            doc_list = self.list
        elif mode == 2:
            doc_list = self.list.copy()
        elif mode == 3:
            doc_list = copy.deepcopy(self.list)
        return type(self)(
            self.name,
            doc_list
        )
        
    def __str__(self) -> str:
        return f"id(self), name: {self.name}, list: {self.list}"

origin_doc = Document("Original", [[1, 2, 3, 4], [5, 6, 7, 8]])
print(origin_doc)
print()

doc_1 = origin_doc.clone(1)
doc_1.name = "Copy 1"
print("Before change")
print(origin_doc)
print(doc_1)
doc_1.list[1][2] = 10
print("After change")
print(origin_doc)
print(doc_1)

print()

doc_21 = origin_doc.clone(2)
doc_21.name = "Copy 21"
print("Before change")
print(origin_doc)
print(doc_21)
doc_21.list[1] = [8, 8, 8, 8]
print("After change")
print(origin_doc)
print(doc_21)

print()

doc_22 = origin_doc.clone(2)
doc_22.name = "Copy 22"
print("Before change")
print(origin_doc)
print(doc_22)
doc_22.list[1][2] = 100
print("After change")
print(origin_doc)
print(doc_22)

print()

doc_3 = origin_doc.clone(3)
doc_3.name = "Copy 3"
print("Before change")
print(origin_doc)
print(doc_3)
doc_3.list[1][2] = 1000
print("After change")
print(origin_doc)
print(doc_3)
