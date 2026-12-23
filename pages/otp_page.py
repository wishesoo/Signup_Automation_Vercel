from selenium.webdriver.common.by import By
import time

class OTPPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    otp_field = (By.CSS_SELECTOR, "input[data-input-otp='true']")
    verify_button = (By.XPATH, "//button[normalize-space()='Verify Code']")

    def enter_otp(self, otp):
        self.driver.find_element(*self.otp_field).send_keys(otp)

    def click_verify(self):
        self.driver.find_element(*self.verify_button).click()
        time.sleep(5)