import unittest
from letter_compiler import letter_compiler


class TestCompiler(unittest.TestCase):

    def test_basic(self):
        testcase = "The best preparation for tomorrow is doing your best today."
        expected = ['b', 'a', 'a', 'b', 'a']
        self.assertEqual(letter_compiler(testcase), expected)

    def test_two(self):
        testcase = "A b c d e f g h i j k l m n o q r s t u v w x y z"
        expected = ['b', 'c']
        self.assertEqual(letter_compiler(testcase), expected)

    def test_no_spaces(self):
        testcase = "Itisrainingcatsanddogs!"
        expected = ['a', 'c', 'a']
        self.assertEqual(letter_compiler(testcase), expected)


if __name__ == '__main__':
    unittest.main()
