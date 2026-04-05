import razorpay

client = razorpay.Client(auth=("rzp_live_SZwBhW3kJPt3eM", "zgLTo1MLQRNN0z74EkZzY27T"))

def create_order(amount):
    return client.order.create({
        "amount": amount * 100,
        "currency": "INR",
        "payment_capture": 1
    })