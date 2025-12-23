import time
from app.storage import messages, delete_message, is_expired, is_read

def cleanup_read_messages():
    while True:
        time.sleep(60) 

        for token in list(messages.keys()):
            message_data = messages[token]

            if is_read(message_data) and is_expired(message_data):
                delete_message(token)


