from src.chatdev.agent.base_agent import BaseAgent
import BaseAgent
from src.chatdev.communication.protocol import AgentMessage, MessageType, AgentLogger, agent_logger
from typing import Dict, Any

def main():
    # Create agents
    team_leader = BaseAgent("TeamLeader", "Team Leader")
    agent1 = BaseAgent("Agent1", "Developer")
    agent2 = BaseAgent("Agent2", "Tester")

    # Team leader assigns a task to agent1
    task_assignment = team_leader.send_message(
        agent1.agent_name,
        MessageType.TASK_ASSIGNMENT,
        {"task_id": "task1", "description": "Implement feature X", "priority": 1}
    )
    print(f"{team_leader.agent_name} sent a task assignment to {agent1.agent_name}: {task_assignment}")

    # Agent1 receives the task
    task_details = agent1.receive_message(task_assignment)
    print(f"{agent1.agent_name} received a task: {task_details}")

    # Agent1 adds the task to its scheduler
    agent1.add_task(task_details["task_id"], task_details["description"], task_details["priority"])

    # Agent1 retrieves the next task
    next_task = agent1.get_next_task()
    print(f"{agent1.agent_name} retrieved the next task: {next_task}")

    # Agent1 completes the task
    agent1.complete_task(next_task["task_id"])

    # Agent1 sends a task completion message to the team leader
    task_completion = agent1.send_message(
        team_leader.agent_name,
        MessageType.TASK_COMPLETION,
        {"task_id": next_task["task_id"], "status": "completed"}
    )
    print(f"{agent1.agent_name} sent a task completion to {team_leader.agent_name}: {task_completion}")

    # Team leader receives the task completion
    completion_details = team_leader.receive_message(task_completion)
    print(f"{team_leader.agent_name} received a task completion: {completion_details}")

    # Check health of agents
    team_leader_health = team_leader.check_health()
    agent1_health = agent1.check_health()
    agent2_health = agent2.check_health()

    print(f"{team_leader.agent_name} health: {team_leader_health}")
    print(f"{agent1.agent_name} health: {agent1_health}")
    print(f"{agent2.agent_name} health: {agent2_health}")

if __name__ == "__main__":
    main()