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
