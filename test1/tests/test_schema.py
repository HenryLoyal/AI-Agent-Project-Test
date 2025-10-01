import pytest
from src.schema import SchemaValidator

@pytest.fixture
def schema_validator():
    return SchemaValidator()

def test_validate_task(schema_validator):
    valid_task = {
        "id": 1,
        "description": "Test task",
        "status": "pending"
    }
    invalid_task = {
        "id": 1,
        "description": "Test task"
    }

    assert schema_validator.validate_task(valid_task) == True
    assert schema_validator.validate_task(invalid_task) == False

def test_validate_result(schema_validator):
    valid_result = {
        "task_id": 1,
        "status": "completed",
        "data": "test data"
    }
    invalid_result = {
        "task_id": 1,
        "status": "completed"
    }

    assert schema_validator.validate_result(valid_result) == True
    assert schema_validator.validate_result(invalid_result) == False