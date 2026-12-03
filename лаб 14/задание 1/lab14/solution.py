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
