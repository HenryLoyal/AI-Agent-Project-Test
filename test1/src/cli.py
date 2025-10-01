import argparse
from src.main import TeamLeader, Orchestrator

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent Orchestration Framework")
    subparsers = parser.add_subparsers(dest='command')

    # Create command
    create_parser = subparsers.add_parser('create', help='Create a new project')
    create_parser.add_argument('project_name', type=str, help='Name of the project')

    # Add task command
    add_task_parser = subparsers.add_parser('add_task', help='Add a task to a project')
    add_task_parser.add_argument('project_name', type=str, help='Name of the project')
    add_task_parser.add_argument('task_description', type=str, help='Description of the task as the project goal')

    # Run command
    run_parser = subparsers.add_parser('run', help='Run a project')
    run_parser.add_argument('project_name', type=str, help='Name of the project to run')
    run_parser.add_argument('--dump', action='store_true', help='Dump the results to a file')

    # Status command
    status_parser = subparsers.add_parser('status', help='Get the status of a project')
    status_parser.add_argument('project_name', type=str, help='Name of the project')

    args = parser.parse_args()

    if args.command == 'create':
        team_leader = TeamLeader()
        team_leader.create_project(args.project_name)
    elif args.command == 'add_task':
        team_leader = TeamLeader()
        team_leader.add_user_task(args.project_name, args.task_description)
    elif args.command == 'run':
        orchestrator = Orchestrator()
        orchestrator.run_project(args.project_name, dump_results=args.dump)
    elif args.command == 'status':
        orchestrator = Orchestrator()
        orchestrator.get_project_status(args.project_name)

if __name__ == "__main__":
    main()