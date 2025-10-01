from src.memory import MemoryManager
from src.schema import SchemaValidator

class Researcher:
    def __init__(self):
        self.memory_manager = MemoryManager()
        self.schema_validator = SchemaValidator()

    def research_task(self, project_name, task_id):
        # Load the project
        project = self.memory_manager.load_checkpoint(project_name)

        # Find the task
        task = next((t for t in project["tasks"] if t["id"] == task_id), None)
        if not task:
            raise ValueError("Task not found")

        # Perform research (placeholder for actual research logic)
        research_result = {
            "task_id": task_id,
            "status": "completed",
            "data": f"Research data for project goal: {task['description']}"
        }

        # Validate the result
        if self.schema_validator.validate_result(research_result):
            self.memory_manager.save_result(project_name, research_result)
        else:
            raise ValueError("Invalid research result schema")

        return research_result