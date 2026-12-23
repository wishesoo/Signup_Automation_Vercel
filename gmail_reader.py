import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import base64
import re
import time


SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def connect_gmail():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)

    return service


def get_otp(after_time, timeout=60):

    service = connect_gmail()

    start_time = time.time()

    while time.time() - start_time < timeout:

        results = service.users().messages().list(
            userId="me",
            q="in:inbox newer_than:1d",
            maxResults=10
        ).execute()

        messages = results.get("messages", [])

        for message in messages:

            email_data = service.users().messages().get(
                userId="me",
                id=message["id"],
                format="full"
            ).execute()

            # Check whether the email arrived after our signup attempt started
            email_time = int(email_data["internalDate"]) / 1000

            if email_time <= after_time:
                continue

            payload = email_data["payload"]
            email_body = ""

            if "data" in payload.get("body", {}):
                email_body = base64.urlsafe_b64decode(
                    payload["body"]["data"]
                ).decode("utf-8", errors="ignore")

            else:
                for part in payload.get("parts", []):
                    if part["mimeType"] == "text/plain":
                        email_body = base64.urlsafe_b64decode(
                            part["body"]["data"]
                        ).decode("utf-8", errors="ignore")
                        break

            otp = re.search(r"(?<!\d)\d{6}(?!\d)", email_body)

            if otp:
                return otp.group()

        # Wait 5 seconds before checking Gmail again
        time.sleep(5)

    return None

if __name__ == "__main__":

    otp = get_otp()

    if otp:
        print("OTP found:", otp)
    else:
        print("OTP not found.")