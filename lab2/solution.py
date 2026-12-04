from abc import ABC, abstractmethod

class Atacker(ABC):
    @abstractmethod
    def atack(self, unit):
        pass

class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        pass


class GameObject:
    
    def __init__(self, id, name, x, y):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def getId(self):
        return self._id

    def getName(self):
        return self._name

    def getX(self):
        return self._x

    def getY(self):
        return self._y
    
class Unit(GameObject):

    def __init__(self, id, name, x, y, hp):
        super().__init__(id, name, x, y)
        self._hp = hp
    
    def is_Alive(self):
        return self._hp > 0 
    
    def getHp(self):
        return float(self._hp)

    def recieveDamage(self, damage):
        self._hp -= damage

class Archer(Unit, Atacker, Moveable):

    def __init__(self, id, name, x, y, hp, damage):
        super().__init__(id, name, x, y, hp)
        self._damage = damage

    def attack(self, unit):
        unit.recieveDamage(self._damage)

class Building(GameObject):

    def __init__(self, id, name, x, y, built=False):
        super().__init__(id, name, x, y)
        self._isBuilt = built

    def isBuilt(self):
        return self._isBuilt

class Fort(Building, Atacker):

    def __init__(self, id, name, x, y, damage, built=False,):
        super().__init__(id, name, x, y, built)
        self._damage = damage

    def attack(self, unit):
        unit.recieveDamage(self._damage)

class MobileHouse(Building, Moveable):
    
    def move(self, x, y):
        self._x = x
        self._y = y



