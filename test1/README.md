# Multi-Agent Orchestration Framework

This repository contains a multi-agent orchestration framework inspired by the ChatDev repository. The framework allows for the creation and management of projects with tasks defined as project goals.

## Setup

1. Clone the repository:
   ```sh
   git clone <repository_url>
   cd <repository_directory>
   ```

2. Install the required dependencies:
   ```sh
   pip install -r requirements.txt
   ```

3. Run the framework:
   ```sh
   python -m src.main
   ```

## Usage

### Create a Project
```sh
python -m src.main create <project_name>
```

### Add a Task
```sh
python -m src.main add_task <project_name> "<task_description>"
```

### Run a Project
```sh
python -m src.main run <project_name>
```

### Get Project Status
```sh
python -m src.main status <project_name>
```

### Dump Results
```sh
python -m src.main run <project_name> --dump
```

## Configuration

Update the `config/config.yaml` file to configure the LLM settings, memory, and logging.

## License

This project is licensed under the MIT License.