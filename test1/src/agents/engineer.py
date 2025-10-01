import os
import yaml
import requests
import logging
from requests.exceptions import RequestException
from src.memory import MemoryManager
from src.schema import SchemaValidator
from src.chatdev.ollama_client import OllamaClient

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Engineer:
    def __init__(self):
        self.memory_manager = MemoryManager()
        self.schema_validator = SchemaValidator()
        self.config = self._load_config()
        self.ollama_client = OllamaClient(
            base_url=self.config['ollama_client']['base_url'],
            api_endpoint=self.config['ollama_client']['api_endpoint'],
            timeout=self.config['ollama_client']['timeout']
        )

    def _load_config(self):
        with open('config/config.yaml', 'r') as file:
            config = yaml.safe_load(file)
        return config

    def execute_task(self, project_name, task_id):
        try:
            # Load the project
            project = self.memory_manager.load_checkpoint(project_name)

            # Find the task
            task = next((t for t in project["tasks"] if t["id"] == task_id), None)
            if not task:
                raise ValueError("Task not found")

            # Use Ollama client to generate a response
            prompt = f"Execute the following task: {task['description']}"
            ollama_response = self.ollama_client.generate_response(prompt)

            # Perform engineering work
            execution_result = {
                "task_id": task_id,
                "status": "completed",
                "data": f"Execution data for task: {task['description']}",
                "ollama_response": ollama_response
            }

            # Validate the result
            if not self.schema_validator.validate_result(execution_result):
                raise ValueError("Invalid execution result schema")

            # Example: Write to a file
            file_path = os.path.join(self.config['file_management']['base_directory'], project_name, f"task_{task_id}.txt")
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'w') as file:
                file.write(execution_result['data'])

            # Example: Make an HTTP API call with error handling
            api_url = f"{self.config['http_api']['base_url']}"
            try:
                response = requests.post(api_url, json=execution_result, timeout=self.config['http_api']['timeout'])
                response.raise_for_status()
                logger.info(f"Successfully posted execution result to API: {api_url}")
            except RequestException as e:
                logger.error(f"Failed to connect to the API: {e}")
                # Optionally, you can add retry logic or fallback mechanisms here

            # Save the result
            self.memory_manager.save_result(project_name, execution_result)

            return execution_result

        except Exception as e:
            logger.error(f"Error executing task {task_id}: {e}")
            raise