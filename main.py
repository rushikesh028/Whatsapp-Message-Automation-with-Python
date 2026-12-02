
import os
import time
from datetime import datetime
from dotenv import load_dotenv
from twilio.rest import Client

# Load environment variables
load_dotenv()

# Twilio credentials
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

if not account_sid or not auth_token:
    raise ValueError("Twilio credentials are missing. Check your .env file.")

client = Client(account_sid, auth_token)


def send_whatsapp_message(recipient_number, message_body):
    try:
        response = client.messages.create(
            from_="whatsapp:+14155238886",
            body=message_body,
            to=f"whatsapp:{recipient_number}"
        )

        print("Message sent successfully!")
        print(f"Message SID: {response.sid}")

    except Exception as e:
        print(f"Failed to send message: {e}")


def schedule_whatsapp_message():

    name = input("Enter your name: ")

    recipient_number = input(
        "Enter recipient WhatsApp number (with country code): "
    )

    message_body = input("Enter your message: ")

    message_body = message_body.replace("{name}", name)

    date_str = input("Enter date (YYYY-MM-DD): ")
    time_str = input("Enter time (HH:MM, 24-hour format): ")

    try:
        scheduled_datetime = datetime.strptime(
            f"{date_str} {time_str}",
            "%Y-%m-%d %H:%M"
        )

    except ValueError:
        print("Invalid date or time format.")
        return

    current_datetime = datetime.now()

    delay_seconds = (
        scheduled_datetime - current_datetime
    ).total_seconds()

    if delay_seconds > 0:
        print(f"Message scheduled for {scheduled_datetime}")
        print(f"Waiting {round(delay_seconds)} seconds...")
        time.sleep(delay_seconds)

    else:
        print("Scheduled time has passed. Sending immediately.")

    send_whatsapp_message(recipient_number, message_body)


if __name__ == "__main__":
    schedule_whatsapp_message()
