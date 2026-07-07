import os
import tempfile
import unittest

from app import create_app


class TaskFlowBackendTests(unittest.TestCase):
    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(self.db_fd)
        self.app = create_app({"TESTING": True, "DATABASE": self.db_path})
        self.client = self.app.test_client()

    def tearDown(self):
        os.remove(self.db_path)

    def test_homepage_is_served(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"TaskFlow", response.data)

    def test_database_and_crud_flow(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)

        create_response = self.client.post(
            "/api/tasks",
            json={
                "title": "Test task",
                "description": "First task",
                "priority": "high",
                "due_date": "2026-07-10",
            },
        )
        self.assertEqual(create_response.status_code, 201)

        data = create_response.get_json()
        self.assertEqual(data["title"], "Test task")
        self.assertEqual(data["status"], "pending")

        list_response = self.client.get("/api/tasks")
        self.assertEqual(list_response.status_code, 200)
        tasks = list_response.get_json()["tasks"]
        self.assertEqual(len(tasks), 1)

        task_id = data["id"]
        update_response = self.client.patch(
            f"/api/tasks/{task_id}/status",
            json={"status": "completed"},
        )
        self.assertEqual(update_response.status_code, 200)

        updated_task = self.client.get(f"/api/tasks/{task_id}").get_json()["task"]
        self.assertEqual(updated_task["status"], "completed")

        filtered_response = self.client.get("/api/tasks?status=completed")
        self.assertEqual(filtered_response.status_code, 200)
        self.assertEqual(len(filtered_response.get_json()["tasks"]), 1)

        delete_response = self.client.delete(f"/api/tasks/{task_id}")
        self.assertEqual(delete_response.status_code, 200)

        empty_response = self.client.get("/api/tasks")
        self.assertEqual(len(empty_response.get_json()["tasks"]), 0)

    def test_completed_status_is_preserved_on_creation(self):
        create_response = self.client.post(
            "/api/tasks",
            json={
                "title": "Completed task",
                "description": "Should persist as completed",
                "priority": "high",
                "due_date": "2026-07-10",
                "status": "completed",
            },
        )
        self.assertEqual(create_response.status_code, 201)
        self.assertEqual(create_response.get_json()["status"], "completed")


if __name__ == "__main__":
    unittest.main()
