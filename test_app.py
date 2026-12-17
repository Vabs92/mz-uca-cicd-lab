import unittest

from app import welcome_message


class TestApp(unittest.TestCase):
    def test_welcome_message(self):
        self.assertEqual(welcome_message(), "Welcome to MZ-UCA Cloud Academy!")


if _name_ == "_main_":
    unittest.main()
