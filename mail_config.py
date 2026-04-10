import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL")


def send_feedback_email(name, email, rating, message):
    
    subject = "New Feedback Received"

    body = f"""
New Feedback Submitted

Name: {name}
Email: {email}
Rating: {rating}

Message:
{message}
"""

    msg = MIMEMultipart()
    msg["From"] = EMAIL_USER
    msg["To"] = ADMIN_EMAIL
    msg["Subject"] = subject

    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()

        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)

        server.quit()

        print("Email sent successfully")

    except Exception as e:
        print("Error sending email:", e)
        raise