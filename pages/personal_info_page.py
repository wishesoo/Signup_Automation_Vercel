from selenium.webdriver.common.by import By

class PersonalInfoPage:
    def __init__(self, driver):
        self.driver = driver

    # Locators required
    first_name = (By.ID, "_r_7u_-form-item")
    last_name = (By.ID, "_r_7v_-form-item")
    email = (By.ID, "_r_80_-form-item")
    phone_number = (By.ID, "_r_82_-form-item")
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