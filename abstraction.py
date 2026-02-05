# Вставьте код из раздела "Абстракция"
from abc import ABC, abstractmethod

class NotificationService(ABC):
    @abstractmethod
    def send(self, message, recipient):
        pass

class EmailService(NotificationService):
    def send(self, message, recipient):
        print(f"Отправка email на {recipient}: {message}")
        return True

class SMSService(NotificationService):
    def send(self, message, recipient):
        print(f"Отправка SMS на {recipient}: {message}")
        return True

if __name__ == "__main__":
    services = [EmailService(), SMSService()]
    for service in services:
        service.send("Тестовое сообщение", "user@example.com")