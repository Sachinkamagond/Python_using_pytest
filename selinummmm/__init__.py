import unittest
class xyz(unittest.TestCase):
    @classmethod

    def setUpClass(cls):
        print("login")
    def test_01(self):
        print("hello")
    def test_02(self):
        print("world")

    @classmethod
    def tearDownClass(cls):
        print("logout")

if __name__ == '__main__':
    unittest.main()