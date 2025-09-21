from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(browser, 10)
card = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='card mt-4 top-card'][1]")))
card.click()
