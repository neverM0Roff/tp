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