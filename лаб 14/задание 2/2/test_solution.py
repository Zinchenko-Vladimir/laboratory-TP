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
