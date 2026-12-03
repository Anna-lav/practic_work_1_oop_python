# -*- coding: utf-8 -*-
"""
Практическая работа №1: ООП в Python
Задача 2. Расширение функциональности через наследование

Класс SavingsAccount — сберегательный счёт, наследует Account
и добавляет начисление процентов на текущий баланс.
Наследование позволяет создавать новые классы на основе существующих,
переиспользуя код и расширяя функциональность.
"""


# ---------- Базовый класс из Задачи 1 ----------

class Account:
    """Банковский счёт — базовый класс."""

    def __init__(self, account_holder: str):
        self.account_holder = account_holder
        self.__balance = 0          # приватный атрибут — инкапсуляция

    def deposit(self, amount: float):
        """Пополнение счёта (с проверкой суммы)."""
        if amount <= 0:
            print(f"Ошибка: сумма пополнения должна быть положительной "
                  f"(получено: {amount})")
            return
        self.__balance += amount
        print(f"{self.account_holder}: пополнение на {amount}. "
              f"Баланс: {self.__balance}")

    def withdraw(self, amount: float):
        """Снятие средств (с проверками суммы и баланса)."""
        if amount <= 0:
            print(f"Ошибка: сумма снятия должна быть положительной "
                  f"(получено: {amount})")
            return
        if amount > self.__balance:
            print(f"Ошибка: недостаточно средств. "
                  f"Запрошено {amount}, баланс {self.__balance}")
            return
        self.__balance -= amount
        print(f"{self.account_holder}: снятие {amount}. "
              f"Баланс: {self.__balance}")

    def get_balance(self) -> float:
        """Геттер: контролируемое чтение приватного баланса ."""
        return self.__balance

    def __str__(self) -> str:
        return (f"Счёт владельца: {self.account_holder}, "
                f"текущий баланс: {self.__balance}")


# ---------- Класс-наследник ----------

class SavingsAccount(Account):
    """Сберегательный счёт — дочерний класс Account.
    Наследует методы родителя (deposit, withdraw, get_balance, __str__)
    и добавляет процентную ставку с начислением процентов .
    """

    def __init__(self, account_holder: str, interest_rate: float):
        # super() вызывает конструктор базового класса
        # и передаёт ему необходимые параметры 
        super().__init__(account_holder)
        # interest_rate — процентная ставка в процентах (5 = 5%)
        self.interest_rate = interest_rate

    def add_interest(self):
        """Начисление процентов на текущий баланс.

        баланс получаем через get_balance() базового класса —
        это позволяет избежать прямого доступа к приватным атрибутам.

        Формула: interest = balance * interest_rate / 100.
        Баланс увеличивается через deposit() родителя — приватное поле
        остаётся защищённым, код родителя переиспользуется .
        """
        interest = self.get_balance() * self.interest_rate / 100
        self.deposit(interest)
        print(f"Начисленные проценты: {interest}")


# ==================== Тестовый код ====================

savings = SavingsAccount("Анна", interest_rate=6)  # ставка 5%

savings.deposit(1000)   # 1) пополнение на 1000
savings.add_interest()  # 2) проценты: 1000 * 6 / 100 = 60 -> баланс 1060
savings.deposit(-100)   # 3) проверка отработки проверок от родителя
print(savings)          # вывод информации о счёте