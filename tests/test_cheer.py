import unittest

from cheer import cheer


class CheerTest(unittest.TestCase):
    def test_cheer_normal_input(self):
        self.assertEqual(cheer("Ada"), "Go, Ada!")

    def test_cheer_additional_normal_inputs(self):
        self.assertEqual(cheer("Grace"), "Go, Grace!")
        self.assertEqual(cheer(""), "Go, !")

    def test_cheer_invalid_input_raises_type_error(self):
        for value in (None, 123, ["Ada"]):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    cheer(value)


if __name__ == "__main__":
    unittest.main()
