from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

def send_sms(message_body, receiver_phone):
    account_sid = os.getenv("TWILIO_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    twilio_phone = os.getenv("TWILIO_PHONE")

    client = Client(account_sid, auth_token)

    try:
        client.messages.create(
            body=message_body,
            from_=twilio_phone,
            to=receiver_phone
        )
        return True
    except Exception as e:
        print("SMS error:", e)
        return False
