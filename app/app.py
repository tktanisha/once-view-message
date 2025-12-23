from flask import Flask
from threading import Thread
from app.cleanup import cleanup_read_messages
from app.routes import register_routes

def create_app():
    app = Flask(__name__)

    register_routes(app)

    cleaner_thread = Thread(
        target=cleanup_read_messages,
        daemon=True
    )
    cleaner_thread.start()

    return app
