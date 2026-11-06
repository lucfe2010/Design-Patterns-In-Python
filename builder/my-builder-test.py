from abc import ABC, abstractmethod


class IHouseBuilder(ABC):
    @staticmethod
    @abstractmethod
    def set_building_type():
        pass
    @staticmethod
    @abstractmethod
    def set_wall_material():
        pass    
    @staticmethod
    @abstractmethod
    def set_number_windows():
        pass
    @staticmethod
    @abstractmethod
    def set_number_doors():
        pass
    @staticmethod
    @abstractmethod
    def get_result():
        pass
class House():
    def __init__(self, building_type="Apartment", number_doors=0,number_windows=0, wall_material="Brick"):
        self.building_type = building_type
        self.wall_material = wall_material
        self.number_doors = number_doors
        self.number_windows = number_windows
    def construction(self):
        return {"building_type": self.building_type,
                "wall_material": self.wall_material,
                "number_doors": self.number_doors,
                "number_windows": self.number_windows,
                }

class HouseBuilder(IHouseBuilder):
    def __init__(self):
        super().__init__()
        self.house = House()
    def set_building_type(self, building_type):
        self.house.building_type = building_type
        return self
    def set_wall_material(self, wall_material):
        self.house.wall_material = wall_material
        return self
    def set_number_doors(self, number_doors):
        self.house.number_doors = number_doors
        return self
    def set_number_windows(self, number_windows):
        self.house.number_windows = number_windows
        return self
    def get_result(self):
        return self.house

class IglooDirector():
    @staticmethod
    def construct():
        return HouseBuilder()\
            .set_building_type("Igloo")\
            .set_number_doors(1)\
            .set_wall_material("Ice")\
            .get_result()

class CastleDirector():
    @staticmethod
    def construct():
        return HouseBuilder()\
            .set_building_type("Castle")\
            .set_wall_material("Sandstone")\
            .set_number_doors(100)\
            .set_number_windows(200)\
            .get_result()

class HouseBoatDirector():
    @staticmethod
    def construct():
        return HouseBuilder()\
            .set_building_type("HouseBoat")\
            .set_wall_material("Wood")\
            .set_number_doors(6)\
            .set_number_windows(8)\
            .get_result()

castle1 = CastleDirector.construct()

igloo1 = IglooDirector.construct()

house_boat_1 = HouseBoatDirector.construct()

print(castle1.construction())
print(igloo1.construction())
print(house_boat_1.construction())