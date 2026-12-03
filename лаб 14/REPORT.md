# Лабораторная работа №14. Основы тестирования и отладки программ

Дисциплина: «Технология программирования». Студент: Зинченко Владимир, группа ИС-25-21.

Инструменты: Python 3.12, unittest, pdb. Выполнены три варианта — по одному на каждый уровень (4, 9, 16).


---

## Вариант 4 — Среднее значение (базовый уровень)

**Условие.** Функция принимает непустой список чисел и возвращает их среднее арифметическое. Пустой список недопустим.

**Контракт функции.** `average(numbers)`: вход — непустой список/кортеж чисел; выход — float. Пустой список → `ValueError`. (После творческого задания: элемент не int/float, включая bool → `TypeError`.)

### Исходный (с дефектом) и исправленный фрагменты
```python
# до
return sum(numbers) / (len(numbers) + 1)  # дефект
# после
return sum(numbers) / len(numbers)
```

### Причина дефекта
Сумма делится на `len(numbers) + 1`, а не на `len(numbers)`: «лишний» элемент в знаменателе занижает результат. В pdb при `[2, 4, 6]` видно `sum=12`, `len=3`; выражение `sum/len` даёт 4.0, а программа возвращала 3.0.

### Снимок отладчика pdb (реальный вывод)
```
> /home/claude/w/v04/lab14/dbg.py(1)<module>()
-> from solution import average
(Pdb) Breakpoint 1 at /home/claude/w/v04/lab14/solution.py:9
(Pdb) > /home/claude/w/v04/lab14/solution.py(9)average()
-> return sum(numbers) / (len(numbers) + 1)  # дефект
(Pdb) [2, 4, 6]
(Pdb) 3
(Pdb) 12
(Pdb) 4.0
(Pdb)
```

### Код решения (итоговый)
```python
def average(numbers):
    """Среднее арифметическое непустого списка чисел.

    Контракт: numbers - непустой список (или кортеж) чисел.
    Пустой список -> ValueError.
    Элемент не int/float (в том числе bool) -> TypeError.
    """
    if len(numbers) == 0:
        raise ValueError("Empty list")
    for x in numbers:
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError("Only int/float allowed")
    return sum(numbers) / len(numbers)
```

### Код тестов (итоговый)
```python
import unittest
from solution import average


class AverageTests(unittest.TestCase):
    def test_normal(self):
        self.assertAlmostEqual(average([2, 4, 6]), 4)

    def test_single_element(self):  # граничный случай 1
        self.assertEqual(average([5]), 5)

    def test_negative_and_zero(self):  # граничный случай 2
        self.assertEqual(average([-3, 0, 3]), 0)

    def test_float_values(self):  # дополнительный сценарий
        self.assertAlmostEqual(average([0.1, 0.2, 0.3]), 0.2)

    def test_empty_list(self):  # некорректный ввод
        with self.assertRaises(ValueError):
            average([])

    # Творческое задание: новое требование - bool и строки не считаются числами
    def test_bool_rejected(self):
        with self.assertRaises(TypeError):
            average([True, False])

    def test_string_rejected(self):
        with self.assertRaises(TypeError):
            average([1, "2"])


if __name__ == "__main__":
    unittest.main()
```

### Вывод консоли до исправления
```
test_empty_list (test_solution.AverageTests.test_empty_list) ... ok
test_float_values (test_solution.AverageTests.test_float_values) ... FAIL
test_negative_and_zero (test_solution.AverageTests.test_negative_and_zero) ... ok
test_normal (test_solution.AverageTests.test_normal) ... FAIL
test_single_element (test_solution.AverageTests.test_single_element) ... FAIL

======================================================================
FAIL: test_float_values (test_solution.AverageTests.test_float_values)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/w/v04/lab14/test_solution.py", line 16, in test_float_values
    self.assertAlmostEqual(average([0.1, 0.2, 0.3]), 0.2)
AssertionError: 0.15 != 0.2 within 7 places (0.05000000000000002 difference)

======================================================================
FAIL: test_normal (test_solution.AverageTests.test_normal)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/w/v04/lab14/test_solution.py", line 7, in test_normal
    self.assertAlmostEqual(average([2, 4, 6]), 4)
AssertionError: 3.0 != 4 within 7 places (1.0 difference)

======================================================================
FAIL: test_single_element (test_solution.AverageTests.test_single_element)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/w/v04/lab14/test_solution.py", line 10, in test_single_element
    self.assertEqual(average([5]), 5)
AssertionError: 2.5 != 5

----------------------------------------------------------------------
Ran 5 tests in 0.000s

FAILED (failures=3)
```

### Вывод консоли после исправления (основные тесты)
```
test_empty_list (test_solution.AverageTests.test_empty_list) ... ok
test_float_values (test_solution.AverageTests.test_float_values) ... ok
test_negative_and_zero (test_solution.AverageTests.test_negative_and_zero) ... ok
test_normal (test_solution.AverageTests.test_normal) ... ok
test_single_element (test_solution.AverageTests.test_single_element) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

### Таблица результатов

| Сценарий | Вход | Ожидаемый | Фактический | Статус |
|---|---|---|---|---|
| 1 | [2, 4, 6] | 4 | 3.0 (до) / 4.0 (после) | FAIL → PASS |
| 2 | [5] | 5 | 2.5 (до) / 5 (после) | FAIL → PASS |
| 3 | [-3, 0, 3] | 0 | 0.0 (до: сумма 0 — совпало) / 0.0 (после) | PASS |
| 4 | [0.1, 0.2, 0.3] | 0.2 | 0.15 (до) / 0.2 (после) | FAIL → PASS |
| 5 | [] | ValueError | ValueError (до и после) | PASS |

### Творческое задание
**Новое требование:** `True`/`False` и нестроковые нечисловые значения не считаются числами → `TypeError`. **Тест написан до реализации** (`test_bool_rejected`, `test_string_rejected`). До изменения кода упал `test_bool_rejected` (т. к. `True` — подкласс `int`, `average([True, False])` возвращал 0.5); `test_string_rejected` прошёл сразу, потому что `sum([1, '2'])` уже поднимает `TypeError` — это честно зафиксировано. После добавления проверки типов все 7 тестов проходят. Тест защищает от регрессии: если кто-то «упростит» функцию и уберёт проверку типов, `bool` снова начнёт молча проходить.

Вывод до реализации нового требования:
```
FAIL: test_bool_rejected (test_solution.AverageTests.test_bool_rejected)
Ran 7 tests in 0.000s
FAILED (failures=1)
```
Итоговый прогон всех тестов:
```
test_bool_rejected (test_solution.AverageTests.test_bool_rejected) ... ok
test_empty_list (test_solution.AverageTests.test_empty_list) ... ok
test_float_values (test_solution.AverageTests.test_float_values) ... ok
test_negative_and_zero (test_solution.AverageTests.test_negative_and_zero) ... ok
test_normal (test_solution.AverageTests.test_normal) ... ok
test_single_element (test_solution.AverageTests.test_single_element) ... ok
test_string_rejected (test_solution.AverageTests.test_string_rejected) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```


---

## Вариант 9 — Оценка студента (средний уровень)

**Условие.** Баллы 0–100 (целые). 90–100 → A, 75–89 → B, 50–74 → C, ниже 50 → F.

**Контракт функции.** `grade(score)`: вход — целое 0..100; выход — 'A'/'B'/'C'/'F'. Вне диапазона → `ValueError`. (После творческого задания: нецелое и bool → `ValueError`.)

### Исходный (с дефектом) и исправленный фрагменты
```python
# до
if score > 90:  # дефект: должно быть >=
# после
if score >= 90:
```

### Причина дефекта
Граница 90 исключена из категории A из-за строгого неравенства `>` вместо `>=`. Классическая ошибка «на единицу». В pdb при `score=90`: `score > 90` → False, `score >= 90` → True.

### Снимок отладчика pdb (реальный вывод)
```
> /home/claude/w/v09/lab14/dbg.py(1)<module>()
-> from solution import grade
(Pdb) Breakpoint 1 at /home/claude/w/v09/lab14/solution.py:12
(Pdb) > /home/claude/w/v09/lab14/solution.py(12)grade()
-> if score >= 75:
(Pdb) 90
(Pdb) False
(Pdb) True
(Pdb)
```

### Код решения (итоговый)
```python
def grade(score):
    """Оценка студента по баллам.

    Контракт: score - целое от 0 до 100.
    90-100 -> 'A', 75-89 -> 'B', 50-74 -> 'C', ниже 50 -> 'F'.
    Иначе ValueError.
    """
    if isinstance(score, bool) or not isinstance(score, int):
        raise ValueError("Score must be an integer")
    if score < 0 or score > 100:
        raise ValueError("Score must be 0..100")
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"
```

### Код тестов (итоговый)
```python
import unittest
from solution import grade


class GradeTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(grade(80), "B")

    def test_boundaries_a(self):
        self.assertEqual(grade(90), "A")
        self.assertEqual(grade(100), "A")

    def test_boundaries_b_c(self):
        self.assertEqual(grade(89), "B")
        self.assertEqual(grade(75), "B")
        self.assertEqual(grade(74), "C")
        self.assertEqual(grade(50), "C")

    def test_boundaries_f(self):
        self.assertEqual(grade(49), "F")
        self.assertEqual(grade(0), "F")

    def test_invalid(self):
        for bad in (-1, 101):
            with self.subTest(score=bad):
                with self.assertRaises(ValueError):
                    grade(bad)

    # Творческое задание: баллы должны быть целыми (float и bool недопустимы)
    def test_float_rejected(self):
        with self.assertRaises(ValueError):
            grade(89.9)

    def test_bool_rejected(self):
        with self.assertRaises(ValueError):
            grade(True)


if __name__ == "__main__":
    unittest.main()
```

### Вывод консоли до исправления
```
test_boundaries_a (test_solution.GradeTests.test_boundaries_a) ... FAIL
test_boundaries_b_c (test_solution.GradeTests.test_boundaries_b_c) ... ok
test_boundaries_f (test_solution.GradeTests.test_boundaries_f) ... ok
test_invalid (test_solution.GradeTests.test_invalid) ... ok
test_normal (test_solution.GradeTests.test_normal) ... ok

======================================================================
FAIL: test_boundaries_a (test_solution.GradeTests.test_boundaries_a)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/w/v09/lab14/test_solution.py", line 10, in test_boundaries_a
    self.assertEqual(grade(90), "A")
AssertionError: 'B' != 'A'
- B
+ A


----------------------------------------------------------------------
Ran 5 tests in 0.000s

FAILED (failures=1)
```

### Вывод консоли после исправления (основные тесты)
```
test_boundaries_a (test_solution.GradeTests.test_boundaries_a) ... ok
test_boundaries_b_c (test_solution.GradeTests.test_boundaries_b_c) ... ok
test_boundaries_f (test_solution.GradeTests.test_boundaries_f) ... ok
test_invalid (test_solution.GradeTests.test_invalid) ... ok
test_normal (test_solution.GradeTests.test_normal) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

### Таблица результатов

| Сценарий | Вход | Ожидаемый | Фактический | Статус |
|---|---|---|---|---|
| 1 | 80 | B | B | PASS |
| 2 | 90 / 100 | A | B для 90 (до) / A (после) | FAIL → PASS |
| 3 | 89, 75, 74, 50 | B, B, C, C | совпало | PASS |
| 4 | 49, 0 | F, F | совпало | PASS |
| 5 | -1, 101 | ValueError | ValueError | PASS |

### Творческое задание
**Новое требование:** баллы должны быть целыми; `89.9` и `True` недопустимы → `ValueError`. **Тесты написаны до реализации** (`test_float_rejected`, `test_bool_rejected`): оба упали (до правки `grade(89.9)` возвращал 'B', `grade(True)` — 'F'). После добавления проверки типа все 7 тестов проходят. Тесты защищают от повторного появления ошибки «дробный балл молча попадает в категорию».

Вывод до реализации нового требования:
```
FAIL: test_bool_rejected (test_solution.GradeTests.test_bool_rejected)
FAIL: test_float_rejected (test_solution.GradeTests.test_float_rejected)
Ran 7 tests in 0.000s
FAILED (failures=2)
```
Итоговый прогон всех тестов:
```
test_bool_rejected (test_solution.GradeTests.test_bool_rejected) ... ok
test_boundaries_a (test_solution.GradeTests.test_boundaries_a) ... ok
test_boundaries_b_c (test_solution.GradeTests.test_boundaries_b_c) ... ok
test_boundaries_f (test_solution.GradeTests.test_boundaries_f) ... ok
test_float_rejected (test_solution.GradeTests.test_float_rejected) ... ok
test_invalid (test_solution.GradeTests.test_invalid) ... ok
test_normal (test_solution.GradeTests.test_normal) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```


---

## Вариант 16 — Банковский счёт (повышенный уровень)

**Условие.** Пополнение и снятие положительных целых сумм; запрет отрицательного остатка.

**Контракт функции.** `BankAccount`: начальный баланс 0; `deposit(amount)`, `withdraw(amount)`; сумма — положительное целое (не bool), иначе `ValueError`; снять больше остатка → `ValueError`, баланс не меняется. (После творческого задания: `transfer(other, amount)` атомарен.)

### Исходный (с дефектом) и исправленный фрагменты
```python
# до
if amount >= self.balance:  # дефект: должно быть >
# после
if amount > self.balance:
```

### Причина дефекта
Условие запрета овердрафта использует `>=`: нельзя снять всю сумму, лежащую на счёте. Допустимо снять ровно остаток (баланс станет 0, не отрицательный). В pdb: `amount=500`, `balance=500`, `amount >= balance` → True (ошибочно), `amount > balance` → False (верно).

### Снимок отладчика pdb (реальный вывод)
```
> /home/claude/w/v16/lab14/dbg.py(1)<module>()
-> from solution import BankAccount
(Pdb) Breakpoint 1 at /home/claude/w/v16/lab14/solution.py:25
(Pdb) Traceback (most recent call last):
  File "/usr/lib/python3.12/pdb.py", line 1944, in main
    pdb._run(target)
  File "/usr/lib/python3.12/pdb.py", line 1738, in _run
    self.run(target.code)
  File "/usr/lib/python3.12/bdb.py", line 600, in run
    exec(cmd, globals, locals)
  File "<string>", line 1, in <module>
  File "/home/claude/w/v16/lab14/dbg.py", line 4, in <module>
    a.withdraw(500)
  File "/home/claude/w/v16/lab14/solution.py", line 24, in withdraw
    raise ValueError("Insufficient funds")
ValueError: Insufficient funds
Uncaught exception. Entering post mortem debugging
Running 'cont' or 'step' will restart the program
> /home/claude/w/v16/lab14/solution.py(24)withdraw()
-> raise ValueError("Insufficient funds")
(Pdb) 500
(Pdb) 500
(Pdb) True
(Pdb) False
(Pdb) Post mortem debugger finished. The /home/claude/w/v16/lab14/dbg.py will be restarted
> /home/claude/w/v16/lab14/dbg.py(1)<module>()
-> from solution import BankAccount
(Pdb)
```

### Код решения (итоговый)
```python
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
```

### Код тестов (итоговый)
```python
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
```

### Вывод консоли до исправления
```
test_deposit_and_withdraw (test_solution.BankAccountTests.test_deposit_and_withdraw) ... ok
test_invalid_amounts (test_solution.BankAccountTests.test_invalid_amounts) ... ok
test_new_account_is_empty (test_solution.BankAccountTests.test_new_account_is_empty) ... ok
test_overdraft_forbidden (test_solution.BankAccountTests.test_overdraft_forbidden) ... ok
test_several_operations (test_solution.BankAccountTests.test_several_operations) ... ok
test_withdraw_all (test_solution.BankAccountTests.test_withdraw_all) ... ERROR

======================================================================
ERROR: test_withdraw_all (test_solution.BankAccountTests.test_withdraw_all)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/w/v16/lab14/test_solution.py", line 16, in test_withdraw_all
    self.acc.withdraw(500)
  File "/home/claude/w/v16/lab14/solution.py", line 24, in withdraw
    raise ValueError("Insufficient funds")
ValueError: Insufficient funds

----------------------------------------------------------------------
Ran 6 tests in 0.000s

FAILED (errors=1)
```

### Вывод консоли после исправления (основные тесты)
```
test_deposit_and_withdraw (test_solution.BankAccountTests.test_deposit_and_withdraw) ... ok
test_invalid_amounts (test_solution.BankAccountTests.test_invalid_amounts) ... ok
test_new_account_is_empty (test_solution.BankAccountTests.test_new_account_is_empty) ... ok
test_overdraft_forbidden (test_solution.BankAccountTests.test_overdraft_forbidden) ... ok
test_several_operations (test_solution.BankAccountTests.test_several_operations) ... ok
test_withdraw_all (test_solution.BankAccountTests.test_withdraw_all) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
```

### Таблица результатов

| Сценарий | Вход | Ожидаемый | Фактический | Статус |
|---|---|---|---|---|
| 1 | deposit(1000), withdraw(300) | 700 | 700 | PASS |
| 2 | deposit(500), withdraw(500) | 0 | ValueError (до) / 0 (после) | FAIL(ERROR) → PASS |
| 3 | deposit(500), withdraw(501) | ValueError, баланс 500 | совпало | PASS |
| 4 | суммы 0, -5, 1.5, '10' | ValueError | ValueError | PASS |
| 5 | deposit 100+200, withdraw 50 | 250 | 250 | PASS |

### Творческое задание
**Новое требование:** `transfer(other, amount)` — перевод на другой счёт; при ошибке ни один баланс не меняется. **Тесты написаны до реализации** (`test_transfer`, `test_failed_transfer_changes_nothing`): оба упали с `AttributeError` (метода нет). Реализация: сначала `self.withdraw(amount)` (он может бросить `ValueError` до любых изменений), затем `other.deposit(amount)`. После этого все 8 тестов проходят. Тест защищает от регрессии «деньги списались, но не зачислены».

Вывод до реализации нового требования:
```
ERROR: test_failed_transfer_changes_nothing (test_solution.BankAccountTests.test_failed_transfer_changes_nothing)
ERROR: test_transfer (test_solution.BankAccountTests.test_transfer)
Ran 8 tests in 0.001s
FAILED (errors=2)
```
Итоговый прогон всех тестов:
```
test_deposit_and_withdraw (test_solution.BankAccountTests.test_deposit_and_withdraw) ... ok
test_failed_transfer_changes_nothing (test_solution.BankAccountTests.test_failed_transfer_changes_nothing) ... ok
test_invalid_amounts (test_solution.BankAccountTests.test_invalid_amounts) ... ok
test_new_account_is_empty (test_solution.BankAccountTests.test_new_account_is_empty) ... ok
test_overdraft_forbidden (test_solution.BankAccountTests.test_overdraft_forbidden) ... ok
test_several_operations (test_solution.BankAccountTests.test_several_operations) ... ok
test_transfer (test_solution.BankAccountTests.test_transfer) ... ok
test_withdraw_all (test_solution.BankAccountTests.test_withdraw_all) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```


---

## Вывод
Дефекты воспроизведены автоматическими тестами (FAIL до исправления), причина найдена в pdb по значениям переменных, после исправления все тесты проходят. Для каждого варианта добавлено новое требование по принципу «тест сначала». Успешные тесты не доказывают отсутствия всех ошибок — они подтверждают только проверенные сценарии.

## Ответы на контрольные вопросы

1. **Чем тестирование отличается от отладки?** Тестирование выявляет, что поведение расходится с требованиями (находит симптом). Отладка — поиск причины найденного дефекта в коде и её устранение.
2. **Что такое модульный тест?** Автоматическая проверка одной функции или метода изолированно от интерфейса и остальной программы.
3. **Что такое контракт функции?** Формальное описание: что функция принимает, что возвращает и какие исключения/ограничения действуют (предусловия и постусловия).
4. **Зачем проверять граничные значения?** Ошибки чаще всего возникают на границах диапазонов (`>` вместо `>=`, «на единицу»). Именно так найден дефект в вариантах 9 и 16.
5. **Как работает assertEqual?** Сравнивает фактическое и ожидаемое значения через `==`; при несовпадении тест помечается FAIL с выводом обоих значений.
6. **Когда нужен assertAlmostEqual?** Для float, где из-за погрешности представления `==` ненадёжно (например, 0.1+0.2+0.3); сравнивает с точностью до знаков (по умолчанию 7).
7. **Как проверить исключение?** `with self.assertRaises(ValueError): func(bad_input)` — тест проходит, только если исключение возникло.
8. **Что такое точка останова?** Место в коде (`breakpoint()` или команда `b` в pdb), где выполнение приостанавливается для изучения состояния.
9. **Как посмотреть значения переменных в pdb?** Команда `p имя` (или `pp`); пошагово — `n` (следующая строка), `s` (войти в функцию), `c` (продолжить).
10. **Почему тесты должны быть независимыми?** Чтобы результат не зависел от порядка запуска и общего состояния; поэтому для классов создаём новый объект в `setUp`.
11. **Что такое регрессионное тестирование?** Повторный прогон существующих тестов после изменений, чтобы убедиться, что старые функции не сломаны, а исправленный дефект не вернулся.
12. **Почему успешные тесты не доказывают отсутствие всех ошибок?** Тесты проверяют конечное число сценариев; непроверенные входы и условия могут содержать дефекты.
