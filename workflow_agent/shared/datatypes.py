"""
This module defines the core data structures used by the workflow agent.
"""
from dataclasses import dataclass, field
from typing import Dict, Any, List

@dataclass
class Action:
    """
    Represents a single action to be performed by a tool.

    Attributes:
        tool_name: The name of the tool to use (e.g., 'browser', 'filesystem').
        action_name: The specific function to call on the tool (e.g., 'search', 'create_file').
        parameters: A dictionary of parameters for the action.
    """
    tool_name: str
    action_name: str
    parameters: Dict[str, Any] = field(default_factory=dict)

# A plan is defined as a list of actions to be executed in sequence.
Plan = List[Action]
