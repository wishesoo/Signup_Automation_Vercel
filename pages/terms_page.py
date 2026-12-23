from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class TermsPage:
    def __init__(self, driver):
        self.driver = driver

    #Locators needed
    get_started_button = (By.XPATH, "//button[normalize-space()='Get Started']")
    agree_checkbox = (By.ID, "remember")
    continue_button = (By.XPATH, "//button[normalize-space()='Continue']")

    def click_get_started(self):
        self.driver.find_element(*self.get_started_button).click()
        time.sleep(2)

    def accept_terms(self):
        checkbox = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.agree_checkbox)
        )

        if checkbox.get_attribute("aria-checked") == "false":
            checkbox.click()
            time.sleep(2)

    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()
        time.sleep(5)