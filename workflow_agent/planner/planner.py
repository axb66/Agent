"""
This module implements the Planner for the workflow agent.
"""
import re
from typing import List
from workflow_agent.shared.datatypes import Plan, Action

class Planner:
    """
    A simple, rule-based planner that converts a natural language query
    into a structured plan (a list of actions).
    """
    def create_plan(self, query: str) -> Plan:
        """
        Generates a plan from a user query.
        """
        plan: Plan = []

        # Rule 1: Search command
        # Example: "Suche nach dem Wetter in Berlin"
        search_match = re.search(r"suche nach (.+?)(?: und|$)", query, re.IGNORECASE)
        if search_match:
            search_query = search_match.group(1).strip()
            plan.append(Action(
                tool_name='browser',
                action_name='search',
                parameters={'query': search_query}
            ))

        # Rule 2: Save command
        # Example: "speichere das Ergebnis in `wetter.txt`"
        # This rule assumes the content to save comes from the previous step's output.
        save_match = re.search(r"speichere das ergebnis in `(.+?)`", query, re.IGNORECASE)
        if save_match:
            file_path = save_match.group(1).strip()
            # The 'content' parameter is a placeholder. The Execution Engine will
            # need to fill this in with the output from the previous action.
            plan.append(Action(
                tool_name='filesystem',
                action_name='create_file',
                parameters={'path': file_path, 'content': '{previous_step_output}'}
            ))

        return plan
