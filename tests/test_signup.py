from pages.terms_page import TermsPage
from pages.personal_info_page import PersonalInfoPage
from pages.otp_page import OTPPage
from test_data.signup_data import *

def test_accept_terms(driver):
    terms_page = TermsPage(driver)

    terms_page.click_get_started()
    terms_page.accept_terms()
    terms_page.click_continue()

    personal_page = PersonalInfoPage(driver)

    personal_page.enter_personal_info(
        first_name,
        last_name,
        email_address,
        phone_no,
        password,
        confirm_password
    )

    personal_page.click_next()


    