import os
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BASE_URL")
BROWSER = os.getenv("BROWSER", "edge")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
