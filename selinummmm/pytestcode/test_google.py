import pytest
from selenium import webdriver

@pytest.mark.optionalhook
def pytest_html_report_title(report):
    report.title = "Selenium Test Report"

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_google(browser):
    browser.get("https://google.com")
    assert "Google" in browser.title  # This will pass

def test_fail(browser):
    browser.get("https://google.com")
    assert "Wrong Title" in browser.title  # This will fail
