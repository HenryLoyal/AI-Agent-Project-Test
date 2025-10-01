import pytest
import os
import json
from src.memory import MemoryManager

@pytest.fixture
def memory_manager():
    return MemoryManager(checkpoint_dir="test_checkpoints")

def test_save_and_load_checkpoint(memory_manager):
    project_name = "test_project"
    project = {"name": project_name, "tasks": []}

    memory_manager.save_checkpoint(project_name, project)
    loaded_project = memory_manager.load_checkpoint(project_name)

    assert loaded_project == project

def test_save_and_load_result(memory_manager):
    project_name = "test_project"
    result = {"task_id": 1, "status": "completed", "data": "test data"}

    memory_manager.save_result(project_name, result)
    results_path = os.path.join("test_checkpoints", f"{project_name}_results.json")
    with open(results_path, 'r') as f:
        results = json.load(f)

    assert results[0] == result

def test_dump_results(memory_manager):
    project_name = "test_project"
    result = {"task_id": 1, "status": "completed", "data": "test data"}

    memory_manager.save_result(project_name, result)
    memory_manager.dump_results(project_name)
    dump_path = os.path.join("test_checkpoints", f"{project_name}_dump.json")
    with open(dump_path, 'r') as f:
        dumped_results = json.load(f)

    assert dumped_results[0] == result

def test_checkpoint_dir_creation(memory_manager):
    assert os.path.exists("test_checkpoints")