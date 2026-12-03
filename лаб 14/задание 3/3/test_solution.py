import unittest
from solution import BankAccount


class BankAccountTests(unittest.TestCase):
    def setUp(self):
        self.acc = BankAccount()  # новый объект в каждом тесте

    def test_deposit_and_withdraw(self):
        self.acc.deposit(1000)
        self.acc.withdraw(300)
        self.assertEqual(self.acc.balance, 700)

    def test_withdraw_all(self):  # граничный случай 1
        self.acc.deposit(500)
        self.acc.withdraw(500)
        self.assertEqual(self.acc.balance, 0)

    def test_overdraft_forbidden(self):  # граничный случай 2
        self.acc.deposit(500)
        with self.assertRaises(ValueError):
            self.acc.withdraw(501)
        self.assertEqual(self.acc.balance, 500)

    def test_invalid_amounts(self):
        for bad in (0, -5, 1.5, "10"):
            with self.subTest(amount=bad):
                with self.assertRaises(ValueError):
                    self.acc.deposit(bad)
                with self.assertRaises(ValueError):
                    self.acc.withdraw(bad)

    def test_several_operations(self):  # дополнительный сценарий
        self.acc.deposit(100)
        self.acc.deposit(200)
        self.acc.withdraw(50)
        self.assertEqual(self.acc.balance, 250)

    def test_new_account_is_empty(self):
        self.assertEqual(self.acc.balance, 0)

    # Творческое задание: перевод между счетами должен быть атомарным
    def test_transfer(self):
        other = BankAccount()
        self.acc.deposit(300)
        self.acc.transfer(other, 100)
        self.assertEqual((self.acc.balance, other.balance), (200, 100))

    def test_failed_transfer_changes_nothing(self):
        other = BankAccount()
        self.acc.deposit(50)
        with self.assertRaises(ValueError):
            self.acc.transfer(other, 80)
        self.assertEqual((self.acc.balance, other.balance), (50, 0))


if __name__ == "__main__":
    unittest.main()
