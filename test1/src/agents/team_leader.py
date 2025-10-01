from src.memory import MemoryManager
from src.schema import SchemaValidator

class TeamLeader:
    def __init__(self):
        self.memory_manager = MemoryManager()
        self.schema_validator = SchemaValidator()

    def create_project(self, project_name):
        # Create a new project
        project = {"name": project_name, "tasks": []}
        self.memory_manager.save_checkpoint(project_name, project)

    def add_user_task(self, project_name, task_description):
        # Load the project
        project = self.memory_manager.load_checkpoint(project_name)

        # Create a new task as a project goal
        new_task = {
            "id": len(project["tasks"]) + 1,
            "description": task_description,
            "status": "pending"
        }

        # Validate the task
        if self.schema_validator.validate_task(new_task):
            project["tasks"].append(new_task)
            self.memory_manager.save_checkpoint(project_name, project)
        else:
            raise ValueError("Invalid task schema")