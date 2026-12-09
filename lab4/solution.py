# Strategy pattern
#Выбирается жесткость комплекта шин для болида формулы 1.

class Soft:
    
    def choose_tyres(self):
        print("Был поставлен мягкий комплект шин")

class Medium:
    
    def choose_tyres(self):
        print("Был поставлян средний комплект шин")

class Hard:

    def choose_tyres(self):
        print("Был поставлен жесткий комплект шин")

class F1_Tyres:
    
    def __init__(self, strategy):
        self.strategy = strategy

    def choose_tyres(self):
        return self.strategy.choose_tyres()

mechaniс = F1_Tyres(Medium())
mechaniс.choose_tyres()

mechaniс.strategy = Soft()
mechaniс.choose_tyres()

mechaniс.strategy = Hard()
mechaniс.choose_tyres()

print("--------------------------------")

#Chain of Responsibility
#Та же тема про формулу 1. Болид участвует в гонке с 60 кругами, комплект шин можно поменять один раз.

class Mechanic:

    def __init__(self, next_=None):
        self.next_ = next_

    def tyres(self, laps):
        if self.next_ is not None:
            return self.next_.tyres(laps)
        
        return "Ну все, без шин значит"

class Soft(Mechanic):

    def tyres(self, laps):
        if laps < 15:
            return "Был поставлен мягкий комплект шин"
        return super().tyres(laps)

class Medium(Mechanic):

    def tyres(self, laps):
        if laps < 30:
            return "Был поставлен средний комплект шин"
        return super().tyres(laps)

class Hard(Mechanic):

    def tyres(self, laps):
        if laps < 60:
            return "Был поставлен жесткий комплект шин"
        return super().tyres(laps)

hard = Hard()
medium = Medium(hard)
soft = Soft(medium)
print(soft.tyres(24))
print(soft.tyres(59))
print(soft.tyres(60))