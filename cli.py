import argparse
import sys
import json
from src.orchestrator import Orchestrator, create_project

def main():
    parser = argparse.ArgumentParser(description='Multi-Agent Orchestration Framework CLI')
    parser.add_argument('--create', metavar='PROJECT_NAME', help='Create a new project')
    parser.add_argument('--load', metavar='PROJECT_NAME', help='Load an existing project')
    parser.add_argument('--task', metavar='DESCRIPTION', help='Run a task with the given description')
    parser.add_argument('--agent', metavar='AGENT_TYPE', choices=['engineer', 'data_engineer'], 
                      default='engineer', help='Specify agent type for execution (default: engineer)')
    parser.add_argument('--dump', action='store_true', help='Dump project state after execution')
    
    args = parser.parse_args()
    
    # Initialize orchestrator
    orchestrator = Orchestrator()
    
    # Handle project operations
    if args.create:
        create_project(args.create)
        print(f"Project '{args.create}' created successfully.")
        sys.exit(0)
    
    if args.load:
        orchestrator.load_project(args.load)
        print(f"Project '{args.load}' loaded successfully.")
    
    # Handle task execution
    if args.task:
        if not args.load:
            print("Error: Must load a project before running a task.")
            sys.exit(1)
        
        result = orchestrator.run_workflow(args.task, agent_type=args.agent)
        print("\nTask execution completed:")
        print(f"Task ID: {result['task']['id']}")
        print(f"Status: {result['task']['status']}")
        print(f"Agent: {args.agent}")
        
        if args.dump:
            print("\nDumping project state:")
            print(f"Checkpoint: {result['checkpoint']}")
            
            # Print task details
            print("\nTask Details:")
            print(json.dumps(result['task'], indent=2))
            
            # Print research result
            print("\nResearch Result:")
            print(json.dumps(result['research_result'], indent=2))
            
            # Print execution result
            print("\nExecution Result:")
            print(json.dumps(result['execution_result'], indent=2))
    
    if not any([args.create, args.load, args.task]):
        parser.print_help()

if __name__ == '__main__':
    main()
 

