from pages.terms_page import TermsPage
from pages.personal_info_page import PersonalInfoPage
from pages.otp_page import OTPPage
from test_data.signup_data import *
from pages.otp_page import OTPPage
from gmail_reader import get_otp
import time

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

    # Record time before requesting OTP
    otp_request_time = time.time()

    personal_page.click_next()

    # Wait for new OTP from Gmail
    otp = get_otp(otp_request_time)

    assert otp is not None, "New OTP was not received within 60 seconds"

    # Enter OTP
    otp_page = OTPPage(driver)
    otp_page.enter_otp(otp)
    otp_page.click_verify()

    