from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "WhatsApp Bot is running!"

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return "Webhook endpoint (GET) - OK"

    incoming_msg = request.values.get("Body", "").strip().lower()
    resp = MessagingResponse()
    reply = resp.message()

    if "hi" in incoming_msg or "hello" in incoming_msg:
        reply.body("Hello! 👋 Welcome to Dumwala. Type 'menu' to see options.")
    elif "menu" in incoming_msg:
        reply.body("1) Order Now\n2) Order Status\n3) Franchise Enquiry\n4) Contact Us")
    elif incoming_msg == "1":
        reply.body("To order: Please share your location (use WhatsApp attach -> Location) or paste Google Maps link.")
    elif incoming_msg == "2":
        reply.body("Please send your Order ID to check status.")
    elif incoming_msg == "3":
        reply.body("Share Name, City, and Contact Number. Our franchise team will contact you.")
    elif incoming_msg == "4":
        reply.body("📞 +91-XXXXXXXXXX\n📧 support@dumwala.com")
    else:
        reply.body("Sorry, I didn't understand. Type 'menu' to start.")

    return str(resp)

if __name__ == "__main__":
    # Only used when running locally for testing
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
