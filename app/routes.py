from flask import Blueprint, jsonify, render_template, request

from app.models import TaskModel

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/health")
def health():
    return jsonify({"status": "ok"})


@bp.route("/api/tasks", methods=["POST"])
def create_task():
    payload = request.get_json(silent=True) or {}
    required_fields = ["title", "priority"]
    missing = [field for field in required_fields if not payload.get(field)]
    if missing:
        return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

    task = TaskModel.create_task(payload)
    return jsonify(task), 201


@bp.route("/api/tasks")
def list_tasks():
    filters = {
        "status": request.args.get("status"),
        "priority": request.args.get("priority"),
    }
    tasks = TaskModel.list_tasks(filters)
    return jsonify({"tasks": tasks})


@bp.route("/api/tasks/<int:task_id>")
def get_task(task_id):
    task = TaskModel.get_task(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"task": task})


@bp.route("/api/tasks/<int:task_id>/status", methods=["PATCH"])
def update_status(task_id):
    payload = request.get_json(silent=True) or {}
    status = payload.get("status")
    if status not in {"pending", "completed"}:
        return jsonify({"error": "Invalid status"}), 400

    task = TaskModel.update_status(task_id, status)
    if task is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task)


@bp.route("/api/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):
    payload = request.get_json(silent=True) or {}
    if not payload:
        return jsonify({"error": "No data provided"}), 400

    task = TaskModel.update_task(task_id, payload)
    if task is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task)


@bp.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = TaskModel.get_task(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404

    TaskModel.delete_task(task_id)
    return jsonify({"message": "Task deleted"})
