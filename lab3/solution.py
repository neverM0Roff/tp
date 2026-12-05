# Singleton
# Гипотетическая ситуация, где два покупателя хотят купить один товар одновременно.

class InventoryManager:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.product = {
                "PlayStation 5": 5,
                "Шоколадка" : 1,
                "iphone 18 pro" : 2
            }
        return cls._instance

    def buy_product(self, name):
        if self.product.get(name, 0) > 0:
            self.product[name] -= 1
            print("Товар куплен")
        else:
            print("Товар отсутствует на складе")

buyer1 = InventoryManager()
buyer2 = InventoryManager()
buyer1.buy_product("Шоколадка")
buyer2.buy_product("Шоколадка")

print(buyer1 is buyer2)

