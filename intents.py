# intents.py

def create_order(data):
    return {"status": "success", "message": "Order created"}

def cancel_order(data):
    return {"status": "success", "message": f"Order {data['order_id']} cancelled"}

def track_order(data):
    return {"status": "success", "order_status": "IN_TRANSIT"}
