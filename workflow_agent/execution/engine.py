"""
This module implements the Execution Engine for the workflow agent.
"""
from workflow_agent.shared.datatypes import Plan
from workflow_agent.tools.browser import Browser
from workflow_agent.tools.filesystem import FileSystem
import json

class ExecutionEngine:
    """
    Executes a plan by calling the appropriate tools.
    """
    def __init__(self):
        self.tools = {
            'browser': Browser(),
            'filesystem': FileSystem()
        }
        self.previous_step_output = None

    def execute_plan(self, plan: Plan):
        """
        Executes all actions in a plan sequentially.
        """
        print("Executing plan...")
        for i, action in enumerate(plan):
            print(f"Step {i+1}: {action.tool_name}.{action.action_name}")

            # Substitute placeholder for content
            if 'content' in action.parameters and action.parameters['content'] == '{previous_step_output}':
                # Pretty-print the JSON if the output is a list of dicts (from search)
                if isinstance(self.previous_step_output, list):
                    action.parameters['content'] = json.dumps(self.previous_step_output, indent=2)
                else:
                    action.parameters['content'] = str(self.previous_step_output)

            tool = self.tools.get(action.tool_name)
            if not tool:
                print(f"  Error: Tool '{action.tool_name}' not found.")
                continue

            method = getattr(tool, action.action_name, None)
            if not method:
                print(f"  Error: Action '{action.action_name}' not found for tool '{action.tool_name}'.")
                continue

            try:
                result = method(**action.parameters)
                self.previous_step_output = result
                print(f"  Success: {result}")
            except Exception as e:
                print(f"  Error executing action: {e}")

        print("Plan execution finished.")
