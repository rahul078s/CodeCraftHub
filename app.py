from datetime import datetime
import json
import os
from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)
CORS(app)

# Keep the data file inside the data folder so the project stays organized.
DATA_FILE = "data/courses.json"

# Restrict course status values to a small known set.
VALID_STATUSES = {"Not Started", "In Progress", "Completed"}


def ensure_data_file_exists():
    """
    Create the data folder and courses.json file if they do not exist yet.
    The file stores data in this shape:
    {
      "courses": []
    }
    """
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump({"courses": []}, file, indent=2)


def load_course_data():
    """
    Load the full JSON object from disk.

    Returns:
        tuple[dict | None, str | None]:
        - The loaded data when successful
        - An error message when something goes wrong
    """
    try:
        ensure_data_file_exists()

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Make sure the JSON file has the structure our API expects.
        if not isinstance(data, dict) or "courses" not in data:
            return None, "Invalid data format in courses.json."

        if not isinstance(data["courses"], list):
            return None, "Invalid data format in courses.json."

        return data, None
    except json.JSONDecodeError:
        return None, "Could not read courses.json because it contains invalid JSON."
    except OSError as error:
        return None, f"File read error: {error}"


def save_course_data(data):
    """
    Save the full JSON object back to disk.

    Returns:
        str | None: None on success, otherwise an error message.
    """
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

        return None
    except OSError as error:
        return f"File write error: {error}"


def get_next_course_id(courses):
    """Generate the next ID, starting from 1."""
    if not courses:
        return 1

    return max(course.get("id", 0) for course in courses) + 1


def find_course_by_id(courses, course_id):
    """Search the course list and return the matching course."""
    for course in courses:
        if course.get("id") == course_id:
            return course
    return None


def build_course_statistics(courses):
    """
    Count how many courses exist in each status.

    Returning all known statuses every time keeps the response predictable
    for beginners and for frontend code that may consume this endpoint.
    """
    stats = {
        "total_courses": len(courses),
        "status_counts": {
            "Not Started": 0,
            "In Progress": 0,
            "Completed": 0,
        },
    }

    for course in courses:
        status = course.get("status")
        if status in stats["status_counts"]:
            stats["status_counts"][status] += 1

    return stats


def is_valid_date(date_text):
    """Check that a date is written in YYYY-MM-DD format."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_course_payload(payload):
    """
    Validate incoming JSON for create and update requests.

    Returns:
        tuple[bool, str | None]:
        - True and None when valid
        - False and an error message when invalid
    """
    if not isinstance(payload, dict):
        return False, "Request body must be valid JSON."

    required_fields = ["name", "description", "target_date", "status"]

    for field in required_fields:
        if field not in payload:
            return False, f"Missing required field: '{field}'"

        value = payload[field]
        if not isinstance(value, str) or not value.strip():
            return False, f"Field '{field}' is required and cannot be empty."

    if not is_valid_date(payload["target_date"]):
        return False, "Field 'target_date' must use YYYY-MM-DD format."

    if payload["status"] not in VALID_STATUSES:
        return (
            False,
            "Invalid status value. Must be one of: "
            "'Not Started', 'In Progress', 'Completed'.",
        )

    return True, None


@app.route("/api/courses", methods=["POST"])
def create_course():
    """Create and save a new course."""
    payload = request.get_json(silent=True)
    is_valid, error_message = validate_course_payload(payload)
    if not is_valid:
        return jsonify({"error": error_message}), 400

    data, load_error = load_course_data()
    if load_error:
        return jsonify({"error": load_error}), 500

    courses = data["courses"]

    new_course = {
        "id": get_next_course_id(courses),
        "name": payload["name"].strip(),
        "description": payload["description"].strip(),
        "target_date": payload["target_date"],
        "status": payload["status"],
        # UTC keeps timestamps consistent across machines.
        "created_at": datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }

    courses.append(new_course)

    save_error = save_course_data(data)
    if save_error:
        return jsonify({"error": save_error}), 500

    return jsonify(new_course), 201


@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    """Return every saved course."""
    data, load_error = load_course_data()
    if load_error:
        return jsonify({"error": load_error}), 500

    return jsonify(data["courses"]), 200


@app.route("/api/courses/stats", methods=["GET"])
def get_course_statistics():
    """Return a summary of how many courses exist in each status."""
    data, load_error = load_course_data()
    if load_error:
        return jsonify({"error": load_error}), 500

    stats = build_course_statistics(data["courses"])
    return jsonify(stats), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """Return one course using its ID."""
    data, load_error = load_course_data()
    if load_error:
        return jsonify({"error": load_error}), 500

    course = find_course_by_id(data["courses"], course_id)
    if not course:
        return jsonify({"error": f"Course with id {course_id} not found."}), 404

    return jsonify(course), 200


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """Replace a course's editable fields."""
    payload = request.get_json(silent=True)
    is_valid, error_message = validate_course_payload(payload)
    if not is_valid:
        return jsonify({"error": error_message}), 400

    data, load_error = load_course_data()
    if load_error:
        return jsonify({"error": load_error}), 500

    course = find_course_by_id(data["courses"], course_id)
    if not course:
        return jsonify({"error": f"Course with id {course_id} not found."}), 404

    # Keep the original id and created_at so the course identity stays stable.
    course["name"] = payload["name"].strip()
    course["description"] = payload["description"].strip()
    course["target_date"] = payload["target_date"]
    course["status"] = payload["status"]

    save_error = save_course_data(data)
    if save_error:
        return jsonify({"error": save_error}), 500

    return jsonify(course), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """Delete a course by ID."""
    data, load_error = load_course_data()
    if load_error:
        return jsonify({"error": load_error}), 500

    course = find_course_by_id(data["courses"], course_id)
    if not course:
        return jsonify({"error": f"Course with id {course_id} not found."}), 404

    data["courses"].remove(course)

    save_error = save_course_data(data)
    if save_error:
        return jsonify({"error": save_error}), 500

    return jsonify({"message": f"Course with id {course_id} deleted successfully."}), 200


@app.errorhandler(404)
def handle_404(_error):
    """Return JSON for unknown routes instead of HTML."""
    return jsonify({"error": "Route not found."}), 404


@app.errorhandler(405)
def handle_405(_error):
    """Return JSON when the HTTP method is not allowed."""
    return jsonify({"error": "Method not allowed for this endpoint."}), 405


if __name__ == "__main__":
    ensure_data_file_exists()
    app.run(debug=True)
