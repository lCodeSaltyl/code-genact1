from datetime import datetime
from app.database import get_db


class TaskModel:
    @staticmethod
    def create_task(data):
        now = datetime.utcnow().isoformat()
        db = get_db()
        cursor = db.execute(
            """
            INSERT INTO tasks (title, description, priority, due_date, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["title"],
                data.get("description"),
                data["priority"],
                data.get("due_date"),
                data.get("status", "pending"),
                now,
                now,
            ),
        )
        db.commit()
        task_id = cursor.lastrowid
        return TaskModel.get_task(task_id)

    @staticmethod
    def get_task(task_id):
        db = get_db()
        row = db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return dict(row) if row is not None else None

    @staticmethod
    def list_tasks(filters=None):
        db = get_db()
        query = "SELECT * FROM tasks"
        params = []
        clause_parts = []

        if filters:
            if filters.get("status"):
                clause_parts.append("status = ?")
                params.append(filters["status"])
            if filters.get("priority"):
                clause_parts.append("priority = ?")
                params.append(filters["priority"])

        if clause_parts:
            query += " WHERE " + " AND ".join(clause_parts)

        query += " ORDER BY created_at DESC"
        rows = db.execute(query, params).fetchall()
        return [dict(row) for row in rows]

    @staticmethod
    def update_status(task_id, status):
        now = datetime.utcnow().isoformat()
        db = get_db()
        db.execute(
            "UPDATE tasks SET status = ?, updated_at = ? WHERE id = ?",
            (status, now, task_id),
        )
        db.commit()
        return TaskModel.get_task(task_id)

    @staticmethod
    def update_task(task_id, data):
        now = datetime.utcnow().isoformat()
        db = get_db()
        db.execute(
            """
            UPDATE tasks
            SET title = ?, description = ?, priority = ?, due_date = ?, updated_at = ?
            WHERE id = ?
            """,
            (
                data["title"],
                data.get("description"),
                data["priority"],
                data.get("due_date"),
                now,
                task_id,
            ),
        )
        db.commit()
        return TaskModel.get_task(task_id)

    @staticmethod
    def delete_task(task_id):
        db = get_db()
        db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        db.commit()
        return True
