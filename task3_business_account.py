# -*- coding: utf-8 -*-
"""
Практическая работа №1: ООП в Python
Задача 3. Полиморфизм с переопределением методов

Класс BusinessAccount — бизнес-счёт с овердрафтом, наследует Account
и переопределяет метод withdraw() для снятия средств сверх баланса
в пределах лимита овердрафта.
Полиморфизм: дочерний класс изменяет поведение унаследованного метода,
сохраняя общий интерфейс с базовым классом.
"""

# ---------- Базовый класс из Задачи 1 ----------

class Account:
    """Банковский счёт — базовый класс."""

    def __init__(self, account_holder: str):
        self.account_holder = account_holder
        self.__balance = 0          # приватный атрибут — инкапсуляция 

    def _set_balance(self, value: float):
        """Защищённый метод: контролируемое изменение баланса.

        Нужен наследникам (BusinessAccount): напрямую приватный
        __balance им недоступен, а deposit()/withdraw() имеют
        валидацию, не подходящую для овердрафта.
        """
        self.__balance = value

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
        """Снятие средств: только в пределах текущего баланса."""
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
        """Геттер: контролируемое чтение приватного баланса."""
        return self.__balance

    def __str__(self) -> str:
        return (f"Счёт владельца: {self.account_holder}, "
                f"текущий баланс: {self.__balance}")


# ---------- Класс с переопределённым методом: полиморфизм ----------

class BusinessAccount(Account):
    """Бизнес-счёт с овердрафтом — дочерний класс Account.

    Атрибут:
        overdraft_limit — сумма, которую можно снять сверх баланса.
    """

    def __init__(self, account_holder: str, overdraft_limit: float):
        # конструктор родителя: account_holder и __balance
        super().__init__(account_holder)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float):
        """Снятие средств с учётом овердрафта.
        Логика:
        1) amount <= баланс        -> обычное снятие через super().withdraw();
        2) баланс < amount <= баланс + overdraft_limit
                                   -> овердрафт, баланс уходит в минус;
        3) amount > баланс + лимит -> "Превышен лимит овердрафта".
        """
        if amount <= 0:
            print(f"Ошибка: сумма снятия должна быть положительной "
                  f"(получено: {amount})")
            return

        if amount <= self.get_balance():
            # снятие в пределах баланса — поведение родителя
            super().withdraw(amount)
            return

        # доступно: текущий баланс + лимит овердрафта
        available = self.get_balance() + self.overdraft_limit
        if amount <= available:
            # овердрафт: баланс уходит в минус, меняем через _set_balance
            self._set_balance(self.get_balance() - amount)
            print(f"Списано за счет овердрафта: {amount}")
        else:
            print("Превышен лимит овердрафта")


# ==================== Тестовый код (по условию) ====================

business = BusinessAccount("ООО Ромашка", overdraft_limit=1000)

business.deposit(500)    # пополнение: баланс 500
business.withdraw(200)   # снятие в пределах баланса: баланс 300
business.withdraw(700)   # овердрафт: доступно 300+1000=1300 -> баланс -400
business.withdraw(1500)  # превышение: доступно -400+1000=600 -> ошибка
print(business)          # __str__ унаследован от родителя

# --- Демонстрация полиморфизма: один интерфейс — разное поведение ---
print("\n--- Полиморфизм: один вызов — разное поведение ---")
accounts = [
    Account("Анна"),
    BusinessAccount("ООО Ромашка", overdraft_limit=1000),
]
for acc in accounts:
    acc.deposit(300)
    acc.withdraw(500)    # Account откажет, BusinessAccount уйдёт в овердрафт
    print(acc)