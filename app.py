
from flask import Flask, render_template, request, redirect
import stripe

app = Flask(__name__)

# Stripe setup (replace with your test secret key)
stripe.api_key = "sk_test_51SjWj0HjZGjZcYXIMjSbX3l8WkXI4NeOvL5AtnzEX9B6ozpYM7rsmzX6hIhLLBAAzrP05mBPepk4rAGyRjh2tB2c00t2W94cDb"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/checkout", methods=["POST"])
def checkout():
    # Create a Stripe Checkout Session
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {
                    'name': 'Gothic Art Print',
                },
                'unit_amount': 1000,  # $10 in cents
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url="http://127.0.0.1:5000/success",
        cancel_url="http://127.0.0.1:5000/",
    )
    return redirect(session.url, code=303)

@app.route("/success")
def success():
    return "<h1>Payment Successful! Thank you for your order.</h1>"

if __name__ == "__main__":
    app.run(debug=True)
