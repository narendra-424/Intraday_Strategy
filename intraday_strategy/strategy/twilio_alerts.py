
from twilio.rest import Client
from config.twilio_config import TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER, MY_WHATSAPP_NUMBER

client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

def send_whatsapp_alert(stock, buy, close, profit):
    message = f"Trade Alert: {stock}
Buy: {buy}
Close: {close}
Profit: {profit}"
    try:
        client.messages.create(
            body=message,
            from_=TWILIO_WHATSAPP_NUMBER,
            to=MY_WHATSAPP_NUMBER
        )
        print(f"WhatsApp alert sent for {stock}")
    except Exception as e:
        print(f"Failed to send WhatsApp alert for {stock}: {e}")
