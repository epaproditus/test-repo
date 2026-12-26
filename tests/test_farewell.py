import unittest

from farewell import farewell


class FarewellTest(unittest.TestCase):
    def test_farewell_returns_expected_message(self):
        result = farewell("Ada")
        self.assertEqual(result, "Goodbye, Ada!")
        self.assertEqual(result, "Goodbye, Ada!")

    def test_farewell_with_empty_name(self):
        self.assertEqual(farewell(""), "Goodbye, !")

    def test_farewell_rejects_non_strings(self):
        for bad_name in (None, 123, ["Ada"]):
            with self.subTest(name=bad_name):
                with self.assertRaises(TypeError):
                    farewell(bad_name)


if __name__ == "__main__":
    unittest.main()
