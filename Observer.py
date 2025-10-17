from abc import ABC, abstractmethod

class Subscriber(ABC):
    @abstractmethod
    def notify(self, rate):
        pass


class ExchangeSource(ABC):
    @abstractmethod
    def add_subscriber(self, observer):
        pass

    @abstractmethod
    def remove_subscriber(self, observer):
        pass

    @abstractmethod
    def broadcast(self):
        pass


class CurrencyCenter(ExchangeSource):
    def __init__(self):
        self._subscribers = []
        self._usd_rate = 0.0

    def add_subscriber(self, observer):
        self._subscribers.append(observer)
        print(f"📩 {observer.__class__.__name__} подписан на рассылку.")

    def remove_subscriber(self, observer):
        self._subscribers.remove(observer)
        print(f"❌ {observer.__class__.__name__} удалён из подписки.")

    def broadcast(self):
        for sub in self._subscribers:
            sub.notify(self._usd_rate)

    def update_rate(self, new_rate):
        print(f"\n📈 Новый курс USD: {new_rate} ₸")
        self._usd_rate = new_rate
        self.broadcast()


class MobileApp(Subscriber):
    def notify(self, rate):
        print(f"📱 Мобильное приложение: обновлён курс {rate} ₸/USD.")

class TradingBot(Subscriber):
    def notify(self, rate):
        print(f"🤖 Торговый бот: анализирует рынок при курсе {rate} ₸/USD.")

class NewsPortal(Subscriber):
    def notify(self, rate):
        print(f"📰 Новости: доллар изменился до {rate} ₸.")


if __name__ == "__main__":
    print("\n=== Центр валютных данных ===")
    center = CurrencyCenter()

    app = MobileApp()
    bot = TradingBot()
    news = NewsPortal()

    center.add_subscriber(app)
    center.add_subscriber(bot)
    center.add_subscriber(news)

    center.update_rate(476.80)
    center.update_rate(482.45)

    center.remove_subscriber(bot)
    center.update_rate(488.90)
