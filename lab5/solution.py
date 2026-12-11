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