import pytest
from selenium import webdriver


def test_google():
    driver = webdriver.Chrome()
    driver.get("https://google.com")

    # take screenshot
    driver.save_screenshot("google_test.png")

    assert "Google" in driver.title  # Test passes
    driver.quit()
