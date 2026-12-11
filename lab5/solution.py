# Proxy pattern
# Пример, где инженер получает инфу о занятых местах на гонках.

class RaceResults:

    def __init__(self):
        self.results = {
            "Silverstone": "P1",
            "Monaco": "P3",
            "Monza": "P2",
            "Suzuka": "P4"
        }
    
    def information(self, track_name):
        print("Обращение к бд")
        return self.results[track_name]

class ProxyRaceResults:

    def __init__(self, source):
        self.source = source
        self.cache = {}

    def information(self, track_name):
        if track_name not in self.cache:
            self.cache[track_name] = self.source.information(track_name)

        return self.cache[track_name]

results = RaceResults()
proxy = ProxyRaceResults(results)
print(proxy.information("Monza"))
print(proxy.information("Monza"))
print(proxy.information("Silverstone"))

print("-------------------------------")

# Adapter pattern
# Из миль в час в киллометры в час.

class ExternalSensor:

    def __init__(self, mph):
        self.mph = mph

    def speed_mph(self):
        return self.mph

class SpeedAdapter:

    def __init__(self, sensor):
        self.sensor = sensor

    def speed_kmh(self):
        return self.sensor.speed_mph() * 1.6

def telemetry(sensor):
    print(f"Скорость: {sensor.speed_kmh()} км/ч")

sensor = ExternalSensor(200)
adapter = SpeedAdapter(sensor)
telemetry(adapter)

print("--------------------------------")

# Bridge pattern
# Выбор вкуса мороженого, как подается и цена за это все. Креманка это оказывается стеклянная глубокая тарелка для десертов оказывается.

class Chocolate:

    def taste(self):
        return "Шоколадное"

    def price(self):
        return 150

class Vanilla:

    def taste(self):
        return "Ванильное"

    def price(self):
        return 100

class Strawberry:

    def taste(self):
        return "Клубничное"

    def price(self):
        return 120

class IceCream:

    def __init__(self, flavour):
        self.flavour = flavour

    def calculate_price(self, weight, package):
        return self.flavour.price() * weight / 100 + package

class Cup(IceCream):

    def serve(self):
        price = self.calculate_price(150, 20)
        print(f"{self.flavour.taste()} в стаканчике: {price} рублей.")

class Cone(IceCream):

    def serve(self):
        price = self.calculate_price(100, 30)
        print(f"{self.flavour.taste()} в рожке: {price} рублей.")

class Bowl(IceCream):

    def serve(self):
        price = self.calculate_price(200, 50)
        print(f"{self.flavour.taste()} в креманке: {price} рублей.")

ice1 = Cup(Chocolate())
ice2 = Cone(Vanilla())
ice3 = Bowl(Strawberry())
ice1.serve()
ice2.serve()
ice3.serve()