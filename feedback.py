from flask import Blueprint, request, jsonify
from config.mail_config import send_feedback_email

# Create Blueprint
feedback_bp = Blueprint("feedback", __name__)


@feedback_bp.route("/submit-feedback", methods=["POST"])
def submit_feedback():
    try:
        data = request.get_json()

        # Extract fields
        name = data.get("name")
        email = data.get("email")
        rating = data.get("rating")
        message = data.get("message")

        # Validate required fields
        if not name or not email or not message:
            return jsonify({
                "status": "error",
                "message": "Name, email, and message are required"
            }), 400

        # Send email
        send_feedback_email(name, email, rating, message)

        return jsonify({
            "status": "success",
            "message": "Feedback submitted successfully"
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500