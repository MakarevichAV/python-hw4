from unittest import TestCase, main

from hw4 import isSumTwo, maxNegativeRepr


class TestModule(TestCase):
    def setUp(self):
        self.numbers1 = [1,20,44,55,-40, -2]
        self.numbers2 = [100, 4, 1, -1, -4, -100]
        self.numbers3 = [1, 2, 3, 4, 5, 6, -2]
        self.numbers4 = [10, 20, 30, -3]
        self.numbers5 = [100, 4, 1, -1, -4]
        self.numbers6 = [100, 4, 1, -1, -4, -50]

    def test_is_sum_two(self):
        self.assertEqual(True, isSumTwo(self.numbers1, 4))
        self.assertEqual(True, isSumTwo(self.numbers1, 75))
        self.assertEqual(True, isSumTwo(self.numbers1, -42))
        self.assertEqual(False, isSumTwo(self.numbers1, 100))

    def test_max_negative_repr(self):
        self.assertEqual(100, maxNegativeRepr(self.numbers2))
        self.assertEqual(2, maxNegativeRepr(self.numbers3))
        self.assertEqual(-1, maxNegativeRepr(self.numbers4))
        self.assertEqual(4, maxNegativeRepr(self.numbers5))
        self.assertEqual(4, maxNegativeRepr(self.numbers6))
if __name__ == '__main__':
    main()