from flask import Flask, jsonify
from flask_cors import CORS
from routes.feedback import feedback_bp


def create_app():
    app = Flask(__name__)

    # Enable CORS (allows frontend to communicate with backend)
    CORS(app)

    # Register feedback route
    app.register_blueprint(feedback_bp)

    # Home route
    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "status": "success",
            "message": "Feedback API is running"
        })

    return app


# Create app instance
app = create_app()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )