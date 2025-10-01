import pytest
from unittest.mock import Mock
from src.orchestrator import Orchestrator

@pytest.fixture
def orchestrator():
    orchestrator = Orchestrator()
    orchestrator.team_leader = Mock()
    orchestrator.researcher = Mock()
    orchestrator.engineer = Mock()
    orchestrator.data_engineer = Mock()
    orchestrator.memory_manager = Mock()
    return orchestrator

def test_run_project(orchestrator):
    project_name = "test_project"
    project = {
        "name": project_name,
        "tasks": [
            {"id": 1, "description": "Research task", "status": "pending"},
            {"id": 2, "description": "Engineer task", "status": "pending"},
            {"id": 3, "description": "Data task", "status": "pending"}
        ]
    }

    orchestrator.memory_manager.load_checkpoint.return_value = project
    orchestrator.researcher.research_task.return_value = {"task_id": 1, "status": "completed", "data": "Research data"}
    orchestrator.engineer.execute_task.return_value = {"task_id": 2, "status": "completed", "data": "Engineer data"}
    orchestrator.data_engineer.process_data_task.return_value = {"task_id": 3, "status": "completed", "data": "Data data"}

    orchestrator.run_project(project_name)

    assert orchestrator.researcher.research_task.called
    assert orchestrator.engineer.execute_task.called
    assert orchestrator.data_engineer.process_data_task.called

def test_get_project_status(orchestrator):
    project_name = "test_project"
    project = {
        "name": project_name,
        "tasks": [
            {"id": 1, "description": "Research task", "status": "completed"},
            {"id": 2, "description": "Engineer task", "status": "completed"},
            {"id": 3, "description": "Data task", "status": "completed"}
        ]
    }

    orchestrator.memory_manager.load_checkpoint.return_value = project
    status = orchestrator.get_project_status(project_name)

    assert status == project