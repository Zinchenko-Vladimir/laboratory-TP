class BankAccount:
    """Банковский счёт.

    Контракт: суммы - положительные целые числа; начальный баланс 0.
    deposit(amount) увеличивает баланс, withdraw(amount) уменьшает.
    Некорректная сумма или попытка уйти в минус -> ValueError.
    """

    def __init__(self):
        self.balance = 0

    @staticmethod
    def _check(amount):
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
            raise ValueError("Amount must be a positive integer")

    def deposit(self, amount):
        self._check(amount)
        self.balance += amount

    def withdraw(self, amount):
        self._check(amount)
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def transfer(self, other, amount):
        """Перевод на другой счёт: при ошибке ни один баланс не меняется."""
        self.withdraw(amount)  # ValueError возникает до изменения other
        other.deposit(amount)
