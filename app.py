import json
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)


def validate_save_request(username, application_name, data):
    error_response = validate_user_and_app(username, application_name)
    if error_response is not None:
        return error_response
    if data is None:
        return (
            jsonify({
                "error": "Request must include 'username', 'application_name', and 'data'."
            }),
            400,
        )
    return None

def validate_user_and_app(username, application_name):
    if not username or not application_name:
        return (
            jsonify({
                "error": "Request must include 'username' and 'application_name'."
            }),
            400,
        )
    return None


@app.route('/save', methods=['POST'])
def save_data():
    """Saves JSON data to <username>_<application_name>.txt'."""
    payload = request.get_json(silent=True) or {}

    username = payload.get("username")
    application_name = payload.get("application_name")
    data = payload.get("data")

    error_response = validate_save_request(username, application_name, data)
    if error_response is not None:
        return error_response

    filepath = Path(f"{username}_{application_name}.txt")
    filepath.write_text(json.dumps(data, indent=2), encoding="utf-8")

    return jsonify({
        "status": "saved",
        "filename": filepath.name
    }), 201


@app.route('/load', methods=['GET'])
def load_data():
    """Loads JSON data from '<username>_<application_name>.txt'
    Returns a JSON"""
    payload = request.get_json(silent=True) or {}
    username = payload.get("username")
    application_name = payload.get("application_name")

    error_response = validate_user_and_app(username, application_name)
    if error_response is not None:
        return error_response

    # Gets the filepath of the desired file and reads the data from it
    filepath = Path(f"{username}_{application_name}.txt")
    file_data = filepath.read_text(encoding="utf-8").replace("\n", "")

    return jsonify(file_data)