import pytest
from unittest.mock import Mock
from src.agents.team_leader import TeamLeader
from src.agents.researcher import Researcher
from src.agents.engineer import Engineer
from src.agents.data_engineer import DataEngineer

@pytest.fixture
def team_leader():
    team_leader = TeamLeader()
    team_leader.memory_manager = Mock()
    team_leader.schema_validator = Mock()
    return team_leader

@pytest.fixture
def researcher():
    researcher = Researcher()
    researcher.memory_manager = Mock()
    researcher.schema_validator = Mock()
    return researcher

@pytest.fixture
def engineer():
    engineer = Engineer()
    engineer.memory_manager = Mock()
    engineer.schema_validator = Mock()
    return engineer

@pytest.fixture
def data_engineer():
    data_engineer = DataEngineer()
    data_engineer.memory_manager = Mock()
    data_engineer.schema_validator = Mock()
    return data_engineer

def test_team_leader_create_project(team_leader):
    project_name = "test_project"
    team_leader.create_project(project_name)
    team_leader.memory_manager.save_checkpoint.assert_called_once_with(project_name, {"name": project_name, "tasks": []})

def test_team_leader_add_user_task(team_leader):
    project_name = "test_project"
    task_description = "Test task"
    project = {"name": project_name, "tasks": []}
    team_leader.memory_manager.load_checkpoint.return_value = project
    team_leader.schema_validator.validate_task.return_value = True

    team_leader.add_user_task(project_name, task_description)
    team_leader.memory_manager.save_checkpoint.assert_called_once()

def test_researcher_research_task(researcher):
    project_name = "test_project"
    task_id = 1
    task = {"id": task_id, "description": "Research task", "status": "pending"}
    project = {"name": project_name, "tasks": [task]}
    researcher.memory_manager.load_checkpoint.return_value = project
    researcher.schema_validator.validate_result.return_value = True

    result = researcher.research_task(project_name, task_id)
    assert result == {"task_id": task_id, "status": "completed", "data": f"Research data for project goal: {task['description']}"}

def test_engineer_execute_task(engineer):
    project_name = "test_project"
    task_id = 1
    task = {"id": task_id, "description": "Engineer task", "status": "pending"}
    project = {"name": project_name, "tasks": [task]}
    engineer.memory_manager.load_checkpoint.return_value = project
    engineer.schema_validator.validate_result.return_value = True

    result = engineer.execute_task(project_name, task_id)
    assert result == {"task_id": task_id, "status": "completed", "data": f"Execution data for project goal: {task['description']}"}

def test_data_engineer_process_data_task(data_engineer):
    project_name = "test_project"
    task_id = 1
    task = {"id": task_id, "description": "Data task", "status": "pending"}
    project = {"name": project_name, "tasks": [task]}
    data_engineer.memory_manager.load_checkpoint.return_value = project
    data_engineer.schema_validator.validate_result.return_value = True

    result = data_engineer.process_data_task(project_name, task_id)
    assert result == {"task_id": task_id, "status": "completed", "data": f"Data processing result for project goal: {task['description']}"}