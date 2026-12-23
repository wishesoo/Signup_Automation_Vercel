from selenium.webdriver.common.by import By
import time
class PersonalInfoPage:
    def __init__(self, driver):
        self.driver = driver

    # Locators required
    first_name = (By.NAME, "firstName")
    last_name = (By.NAME, "lastName")
    email = (By.NAME, "email")
    phone_number = (By.NAME, "phoneNumber")
    password = (By.NAME, "password")
    confirm_password = (By.NAME, "confirmPassword")
    next_button = (By.XPATH, "//button[normalize-space()='Next']")

    def enter_personal_info(self, first_name, last_name, email, phone_number, password, confirm_password):
        self.driver.find_element(*self.first_name).send_keys(first_name)
        self.driver.find_element(*self.last_name).send_keys(last_name)
        self.driver.find_element(*self.email).send_keys(email)
        self.driver.find_element(*self.phone_number).send_keys(phone_number)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.confirm_password).send_keys(confirm_password)

    def click_next(self):
        self.driver.find_element(*self.next_button).click()  
        time.sleep(3)