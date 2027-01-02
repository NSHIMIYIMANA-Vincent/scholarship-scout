import os
from dotenv import load_dotenv

load_dotenv()

SOURCE_API_URL = os.getenv(
    "SOURCE_API_URL",
    "https://www.opportunitydesk.org/wp-json/wp/v2/posts"
)
SOURCE_NAME = os.getenv("SOURCE_NAME", "Opportunity Desk")
MAX_POSTS = int(os.getenv("MAX_POSTS", "50"))
EMAIL_ENABLED = os.getenv("EMAIL_ENABLED", "false").lower() == "true"
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
EMAIL_SENDER = os.getenv("EMAIL_SENDER", "")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")
EMAIL_RECIPIENTS = [
    x.strip() for x in os.getenv("EMAIL_RECIPIENTS", "").split(",") if x.strip()
]
