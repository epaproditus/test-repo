import unittest

from greet import greet


class GreetTest(unittest.TestCase):
    def test_greet_returns_expected_greeting(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_greet_normal_inputs(self):
        self.assertEqual(greet("Grace"), "Hello, Grace!")
        self.assertEqual(greet(""), "Hello, !")
        self.assertEqual(greet("  Ada  "), "Hello,   Ada  !")
        self.assertEqual(greet("Ådá"), "Hello, Ådá!")

    def test_greet_rejects_non_strings(self):
        for value in (None, 42, True, b"Ada", ["Ada"], {"name": "Ada"}):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    greet(value)


if __name__ == "__main__":
    unittest.main()
