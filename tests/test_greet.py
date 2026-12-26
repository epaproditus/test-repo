import unittest


class GreetPlaceholderTest(unittest.TestCase):
    @unittest.skip("Placeholder: implement greet(name) and replace this with behavioral tests.")
    def test_greet_returns_expected_greeting(self):
        from greet import greet

        self.assertEqual(greet("Ada"), "Hello, Ada!")


if __name__ == "__main__":
    unittest.main()
