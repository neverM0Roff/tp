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

print("---------------------------")


# Factory method
# Выбор как получить чек после покупки: отправка по номеру телефона, на почту или же печать.

from abc import ABC, abstractmethod

class GetReceipt(ABC):
    @abstractmethod
    def send_receipt(self, receipt):
        pass

class SMSReceipt(GetReceipt):

    def send_receipt(self, receipt):
        print(f"Чек отправлен по SMS:{receipt}")

class EmailReceipt(GetReceipt):

    def send_receipt(self, receipt):
        print(f"Чек отправлен на эл. почту: {receipt}")

class PrintReceipt(GetReceipt):

    def send_receipt(self, receipt):
        print(f"Чек напечатан: {receipt}")

class ReceiptCreator(ABC):
    @abstractmethod
    def create_sender(self):
        pass

    def send(self, receipt):
        sender = self.create_sender()
        sender.send_receipt(receipt)

class SMSCreator(ReceiptCreator):

    def create_sender(self):
        return SMSReceipt()

class EmailCreator(ReceiptCreator):

    def create_sender(self):
        return EmailReceipt()

class PrintCreator(ReceiptCreator):

    def create_sender(self):
        return PrintReceipt()

receipt = " Шоколадка: сумма 110 рублей"
create = SMSCreator()
create.send(receipt)

create = EmailCreator()
create.send(receipt)

create = PrintCreator()
create.send(receipt)

print("--------------------------")