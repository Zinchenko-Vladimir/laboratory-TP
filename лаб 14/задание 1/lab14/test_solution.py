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
