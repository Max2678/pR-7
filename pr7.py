# === Завдання 1: SRP (Single Responsibility Principle) ===
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class UserManager:
    def create_user(self, name, email):
        return User(name, email)

    def update_user(self, user, name=None, email=None):
        if name:
            user.name = name
        if email:
            user.email = email

    def delete_user(self, user):
        del user


# === Завдання 2: OCP (Open/Closed Principle) ===
from math import pi

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class AreaCalculator:
    def calculate_area(self, shape: Shape):
        return shape.area()


# === Завдання 3: LSP (Liskov Substitution Principle) ===
class ShapeLSP:
    def area(self):
        pass

class Square(ShapeLSP):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class CircleLSP(ShapeLSP):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return pi * self.radius ** 2

def print_area(shape: ShapeLSP):
    print("Площа:", shape.area())


# === Завдання 4: ISP (Interface Segregation Principle) ===
from abc import ABC, abstractmethod

class PrinterInterface(ABC):
    @abstractmethod
    def print_doc(self, document):
        pass

class ScannerInterface(ABC):
    @abstractmethod
    def scan_doc(self):
        pass

class CopierInterface(ABC):
    @abstractmethod
    def copy_doc(self):
        pass

class Printer(PrinterInterface):
    def print_doc(self, document):
        print(f"Друкуємо документ: {document}")

class Scanner(ScannerInterface):
    def scan_doc(self):
        print("Сканування документа...")


# === Завдання 5: DIP (Dependency Inversion Principle) ===
class MessageSender(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailSender(MessageSender):
    def send(self, message):
        print(f"Відправлено Email: {message}")

class SmsSender(MessageSender):
    def send(self, message):
        print(f"Відправлено SMS: {message}")

class Notification:
    def __init__(self, sender: MessageSender):
        self.sender = sender

    def notify(self, message):
        self.sender.send(message)


# === Приклад виконання ===
if __name__ == "__main__":
    # SRP
    manager = UserManager()
    user = manager.create_user("Іван", "ivan@example.com")
    manager.update_user(user, name="Іван Петренко")
    print(user.name, user.email)

    # OCP
    circle = Circle(5)
    rect = Rectangle(4, 6)
    calc = AreaCalculator()
    print("Площа кола:", calc.calculate_area(circle))
    print("Площа прямокутника:", calc.calculate_area(rect))

    # LSP
    print_area(Square(4))
    print_area(CircleLSP(3))

    # ISP
    printer = Printer()
    printer.print_doc("Звіт з SOLID")
    scanner = Scanner()
    scanner.scan_doc()

    # DIP
    email_notifier = Notification(EmailSender())
    sms_notifier = Notification(SmsSender())
    email_notifier.notify("Ваш акаунт створено!")
    sms_notifier.notify("Ваш код підтвердження: 1234")
