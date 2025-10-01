import jsonschema
import json

class SchemaValidator:
    def __init__(self):
        with open('schemas/task_schema.json', 'r') as f:
            self.task_schema = json.load(f)
        with open('schemas/result_schema.json', 'r') as f:
            self.result_schema = json.load(f)

    def validate_task(self, task):
        try:
            jsonschema.validate(instance=task, schema=self.task_schema)
            return True
        except jsonschema.ValidationError as e:
            print(f"Validation error: {e}")
            return False

    def validate_result(self, result):
        try:
            jsonschema.validate(instance=result, schema=self.result_schema)
            return True
        except jsonschema.ValidationError as e:
            print(f"Validation error: {e}")
            return False