import unittest
from selenium import webdriver
class title(unittest.TestCase):
    def test_title(self):
        browser = webdriver.Chrome()
        browser.get("https://www.google.com")
        print(browser.title)
        self.assertTrue("Goaogle" == browser.title,"failed")

if __name__ == '__main__':
    unittest.main()


