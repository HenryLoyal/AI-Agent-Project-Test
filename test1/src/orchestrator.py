from src.agents.team_leader import TeamLeader
from src.agents.researcher import Researcher
from src.agents.engineer import Engineer
from src.agents.data_engineer import DataEngineer
from src.memory import MemoryManager

class Orchestrator:
    def __init__(self):
        self.team_leader = TeamLeader()
        self.researcher = Researcher()
        self.engineer = Engineer()
        self.data_engineer = DataEngineer()
        self.memory_manager = MemoryManager()

    def run_project(self, project_name, dump_results=False):
        # Load the project
        project = self.memory_manager.load_checkpoint(project_name)

        # Process each task as a project goal
        for task in project["tasks"]:
            if task["status"] == "pending":
                # Determine the agent based on some criteria or use a default agent
                if "research" in task["description"].lower():
                    result = self.researcher.research_task(project_name, task["id"])
                elif "engineer" in task["description"].lower():
                    result = self.engineer.execute_task(project_name, task["id"])
                elif "data" in task["description"].lower():
                    result = self.data_engineer.process_data_task(project_name, task["id"])
                else:
                    # Default to researcher if no specific keyword is found
                    result = self.engineer.execute_task(project_name, task["id"])

                # Update task status
                task["status"] = "completed"
                self.memory_manager.save_checkpoint(project_name, project)

        if dump_results:
            self.memory_manager.dump_results(project_name)

    def get_project_status(self, project_name):
        project = self.memory_manager.load_checkpoint(project_name)
        return project