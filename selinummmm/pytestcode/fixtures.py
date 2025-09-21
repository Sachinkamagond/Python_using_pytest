import pytest
@pytest.fixture(scope="module")
def browser():
    from selenium import webdriver
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_google(browser):
    browser.get("https://google.com")

def test_google1(browser):
    browser.get("https://google.com")
