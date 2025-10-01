import json
import os
from datetime import datetime

class MemoryManager:
    def __init__(self, checkpoint_dir="checkpoints"):
        self.checkpoint_dir = checkpoint_dir
        os.makedirs(self.checkpoint_dir, exist_ok=True)

    def save_checkpoint(self, project_name, project):
        checkpoint_path = os.path.join(self.checkpoint_dir, f"{project_name}.json")
        with open(checkpoint_path, 'w') as f:
            json.dump(project, f, indent=4)

    def load_checkpoint(self, project_name):
        checkpoint_path = os.path.join(self.checkpoint_dir, f"{project_name}.json")
        with open(checkpoint_path, 'r') as f:
            return json.load(f)

    def save_result(self, project_name, result):
        results_path = os.path.join(self.checkpoint_dir, f"{project_name}_results.json")
        results = []
        if os.path.exists(results_path):
            with open(results_path, 'r') as f:
                results = json.load(f)
        results.append(result)
        with open(results_path, 'w') as f:
            json.dump(results, f, indent=4)

    def dump_results(self, project_name):
        results_path = os.path.join(self.checkpoint_dir, f"{project_name}_results.json")
        with open(results_path, 'r') as f:
            results = json.load(f)
        dump_path = os.path.join(self.checkpoint_dir, f"{project_name}_dump.json")
        with open(dump_path, 'w') as f:
            json.dump(results, f, indent=4)