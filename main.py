from src.orchestrator import Orchestrator, create_project

def main():
    print("Multi-Agent Orchestration Framework")
    print("-----------------------------------")
    
    # Initialize orchestrator
    orchestrator = Orchestrator()
    
    # Example usage - Engineer task
    project_name = "demo_project"
    task_description = "Develop a simple to-do list application"
    
    print(f"Creating project: {project_name}")
    create_project(project_name)
    
    # Load the project
    orchestrator.load_project(project_name)
    
    print(f"Running task with engineer: {task_description}")
    result = orchestrator.run_workflow(task_description, agent_type="engineer")
    
    print("\nTask completed successfully!")
    print(f"Task ID: {result['task']['id']}")
    print(f"Checkpoint: {result['checkpoint']}")
    
    # Example usage - Data Engineer task
    project_name = "data_demo_project"
    task_description = "Analyze customer data and provide insights"
    
    print(f"\nCreating project: {project_name}")
    create_project(project_name)
    
    # Load the project
    orchestrator.load_project(project_name)
    
    print(f"Running task with data engineer: {task_description}")
    result = orchestrator.run_workflow(task_description, agent_type="data_engineer")
    
    print("\nTask completed successfully!")
    print(f"Task ID: {result['task']['id']}")
    print(f"Checkpoint: {result['checkpoint']}")

if __name__ == "__main__":
    main()