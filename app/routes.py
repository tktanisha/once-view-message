from flask import request, render_template
from app.storage import (
    get_message,
    is_expired,
    mark_as_read,
    save_message
)
from app.utils import generate_token


def register_routes(app):

    @app.route("/", methods=["GET"])
    def home():
        return render_template("create.html")


    @app.route("/view/<token>", methods=["GET"])
    def view_message(token):
        message_data = get_message(token)

        if not message_data:
            return render_template("error.html", error="Invalid or destroyed message")

        if is_expired(message_data):
            return render_template("error.html", error="Message expired")

        mark_as_read(token)

        return render_template(
            "view.html",
            message=message_data["message"],
        
        )


    @app.route("/create", methods=["POST"])
    def create_msg():
        message = request.form.get("message")
        expiry = int(request.form.get("expiry"))

        if not message:
            return render_template(
                "create.html",
                error="Message is required"
            )

        token = generate_token()
        save_message(token, message, expiry)

        secret_url = f"/view/{token}"

        return render_template(
            "created.html",
            secret_url=secret_url,
            expiry=expiry
        )
