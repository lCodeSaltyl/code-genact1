import os

BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
DATABASE = os.path.join(BASE_DIR, "instance", "taskflow.db")


class Config:
    DATABASE = os.environ.get("TASKFLOW_DATABASE", DATABASE)
    TESTING = False
