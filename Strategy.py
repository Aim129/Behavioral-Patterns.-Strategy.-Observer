from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def process(self, amount):
        pass

class CardPayment(PaymentMethod):
    def process(self, amount):
        print(f"✅ Проведена транзакция {amount} ₸ через банковскую карту.")

class PayPalTransfer(PaymentMethod):
    def process(self, amount):
        print(f"💻 Оплачено {amount} ₸ через систему PayPal.")

class CryptoTransfer(PaymentMethod):
    def process(self, amount):
        print(f"🪙 Криптоперевод на сумму {amount} ₸ успешно выполнен.")

class PaymentProcessor:
    def __init__(self, method: PaymentMethod):
        self._method = method

    def change_method(self, method: PaymentMethod):
        print("\n🔁 Переключение способа оплаты...")
        self._method = method

    def make_payment(self, amount):
        print("💳 Обработка оплаты...")
        self._method.process(amount)

if __name__ == "__main__":
    print("=== Система оплаты ===")
    amount = int(input("Введите сумму оплаты: "))

    print("\nВыберите метод оплаты:")
    print("1 - Банковская карта")
    print("2 - PayPal")
    print("3 - Криптовалюта")

    option = input("Ваш выбор: ")

    if option == "1":
        method = CardPayment()
    elif option == "2":
        method = PayPalTransfer()
    elif option == "3":
        method = CryptoTransfer()
    else:
        print("Неверный выбор, используется карта по умолчанию.")
        method = CardPayment()

    processor = PaymentProcessor(method)
    processor.make_payment(amount)

    if option != "2":
        processor.change_method(PayPalTransfer())
        processor.make_payment(amount // 2)
