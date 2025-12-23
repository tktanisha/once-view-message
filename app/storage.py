import time


messages ={}


def save_message(token , message , expiry_minutes):
    expiry_time = time.time() + (expiry_minutes * 60)
    messages[token]={
        "message":message,
        "expiry":expiry_time,
        "is_read":False
    }

def get_message(token):
    return messages.get(token)

def mark_as_read(token):
    if token in messages:
        messages[token]["is_read"] = True

def delete_message(token):
    if token in messages:
        del messages[token]
        
def is_expired(message_data):
    return time.time() > message_data["expiry"]

def is_read(message_data):
    return message_data["is_read"]