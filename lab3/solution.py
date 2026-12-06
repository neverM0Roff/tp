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

# Abstract factory
# Теперь кроме получения чека мы получаем уведомление о чеке.

from abc import ABC, abstractmethod

class Receipt(ABC):
    @abstractmethod
    def send(self, data):
        pass

class Notification(ABC):
    @abstractmethod
    def notify(self):
        pass

class SMSReceipt(Receipt):
    
    def send(self, data):
        print(f"Чек отправлен по SMS: {data}")

class EmailReceipt(Receipt):
    
    def send(self, data):
        print(f"Чек отправлен на Email: {data}")

class PrintedReceipt(Receipt):
    
    def send(self, data):
        print(f"Чек напечатан: {data}")

class SMSNotification(Notification):
    def notify(self):
        print("SMS: Ваш чек готов!")

class EmailNotification(Notification):
    
    def notify(self):
        print("Email: Ваш чек готов!")

class PrintNotification(Notification):
    
    def notify(self):
        print("Принтер: Чек готов к выдаче!")

class ReceiptSystemFactory(ABC):
    @abstractmethod
    def create_receipt(self):
        pass

    @abstractmethod
    def create_notification(self):
        pass

class SMSFactory(ReceiptSystemFactory):
    
    def create_receipt(self):
        return SMSReceipt()

    def create_notification(self):
        return SMSNotification()

class EmailFactory(ReceiptSystemFactory):
    
    def create_receipt(self):
        return EmailReceipt()

    def create_notification(self):
        return EmailNotification()

class PrinterFactory(ReceiptSystemFactory):
    
    def create_receipt(self):
        return PrintedReceipt()

    def create_notification(self):
        return PrintNotification()

def process_purchase(factory, data):
    receipt = factory.create_receipt()
    notification = factory.create_notification()

    receipt.send(data)
    notification.notify()

data = "Шоколадка, 110 руб."
factory = EmailFactory()
process_purchase(factory, data)

factory = SMSFactory()
process_purchase(factory, data)

factory = PrinterFactory()
process_purchase(factory, data)


print("------------------------")

# Builder
# Создание мороженого по вкусам и подаче.

class IceCream:

    def __init__(self, flavor, container, topping):
        self.flavor = flavor
        self.container = container
        self.topping = topping

    def show(self):
        print(f"Вкус: {self.flavor}")
        print(f"Подача: {self.container}")
        print(f"Добавка: {self.topping}")


class IceCreamBuilder:

    def __init__(self):
        self.flavor = None
        self.container = None
        self.topping = None

    def set_flavor(self, flavor):
        self.flavor = flavor
        return self

    def set_container(self, container):
        self.container = container
        return self

    def set_topping(self, topping):
        self.topping = topping
        return self

    def build(self):
        return IceCream(self.flavor, self.container, self.topping)

builder = IceCreamBuilder()
ice_cream = builder.set_flavor("Шоколадное") \
                    .set_container("Рожок") \
                    .set_topping("Орехи") \
                    .build()

ice_cream.show()