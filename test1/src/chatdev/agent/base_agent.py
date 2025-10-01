from src.chatdev.communication.protocol import CommunicationProtocol, AgentMessage, MessageType
from src.chatdev.logging.agent_logger import AgentLogger
from src.chatdev.monitoring.health_monitor import AgentHealthMonitor
from src.chatdev.scheduling.task_scheduler import TaskScheduler
from typing import Dict, Any, Optional

class BaseAgent:
    def __init__(self, agent_name: str, role: str):
        self.agent_name = agent_name
        self.role = role
        self.logger = AgentLogger(agent_name)
        self.health_monitor = AgentHealthMonitor(agent_name)
        self.task_scheduler = TaskScheduler()
        self.communication_protocol = CommunicationProtocol()

    def send_message(self, receiver: str, message_type: MessageType, content: Dict[str, Any]) -> AgentMessage:
        message = self.communication_protocol.create_message(self.agent_name, receiver, message_type, content)
        self.logger.log_action("Message sent", {"receiver": receiver, "message_type": message_type.value, "content": content})
        return message

    def receive_message(self, message: AgentMessage) -> Dict[str, Any]:
        self.logger.log_action("Message received", {"sender": message.sender, "message_type": message.message_type.value, "content": message.content})
        self.health_monitor.update_heartbeat()
        return message.content

    def add_task(self, task_id: str, description: str, priority: int = 1):
        self.task_scheduler.add_task(task_id, description, priority)
        self.logger.log_action("Task added", {"task_id": task_id, "description": description, "priority": priority})

    def get_next_task(self) -> Optional[Dict[str, Any]]:
        task = self.task_scheduler.get_next_task()
        if task:
            self.logger.log_action("Task retrieved", {"task_id": task.task_id, "description": task.description})
            return task.to_dict()
        return None

    def complete_task(self, task_id: str):
        success = self.task_scheduler.complete_task(task_id)
        if success:
            self.logger.log_action("Task completed", {"task_id": task_id})
        else:
            self.logger.log_error("Task completion failed", {"task_id": task_id})

    def check_health(self) -> Dict[str, Any]:
        health_status = self.health_monitor.check_health()
        self.logger.log_status("Health check", health_status)
        return health_status