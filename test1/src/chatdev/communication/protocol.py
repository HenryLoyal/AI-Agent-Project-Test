import json
from typing import Dict, Any, Optional
from enum import Enum

class MessageType(Enum):
    TASK_ASSIGNMENT = "task_assignment"
    TASK_COMPLETION = "task_completion"
    ERROR = "error"
    STATUS_UPDATE = "status_update"
    REFLECTION = "reflection"

class AgentMessage:
    def __init__(self, sender: str, receiver: str, message_type: MessageType, content: Dict[str, Any]):
        self.sender = sender
        self.receiver = receiver
        self.message_type = message_type
        self.content = content

    def to_dict(self) -> Dict[str, Any]:
        return {
            "sender": self.sender,
            "receiver": self.receiver,
            "message_type": self.message_type.value,
            "content": self.content
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AgentMessage':
        return cls(
            sender=data["sender"],
            receiver=data["receiver"],
            message_type=MessageType(data["message_type"]),
            content=data["content"]
        )

    def __str__(self) -> str:
        return json.dumps(self.to_dict(), indent=2)

class CommunicationProtocol:
    @staticmethod
    def create_task_assignment(sender: str, receiver: str, task: Dict[str, Any]) -> AgentMessage:
        return AgentMessage(sender, receiver, MessageType.TASK_ASSIGNMENT, task)

    @staticmethod
    def create_task_completion(sender: str, receiver: str, result: Dict[str, Any]) -> AgentMessage:
        return AgentMessage(sender, receiver, MessageType.TASK_COMPLETION, result)

    @staticmethod
    def create_error(sender: str, receiver: str, error: str) -> AgentMessage:
        return AgentMessage(sender, receiver, MessageType.ERROR, {"error": error})

    @staticmethod
    def create_status_update(sender: str, receiver: str, status: Dict[str, Any]) -> AgentMessage:
        return AgentMessage(sender, receiver, MessageType.STATUS_UPDATE, status)

    @staticmethod
    def create_reflection(sender: str, receiver: str, reflection: Dict[str, Any]) -> AgentMessage:
        return AgentMessage(sender, receiver, MessageType.REFLECTION, reflection)