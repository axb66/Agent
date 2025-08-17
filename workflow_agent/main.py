"""
Main entry point for the workflow agent.
This script provides a simple command-line interface (CLI) to interact with the agent.
"""
from workflow_agent.planner.planner import Planner
from workflow_agent.execution.engine import ExecutionEngine

def main():
    """
    Main function to run the agent's command loop.
    """
    print("Workflow Agent started. Type your command or 'exit' to quit.")

    planner = Planner()
    engine = ExecutionEngine()

    while True:
        try:
            query = input("> ")
            if query.lower() in ['exit', 'quit']:
                print("Exiting agent.")
                break

            if not query:
                continue

            # 1. Create a plan
            plan = planner.create_plan(query)

            if not plan:
                print("Could not understand the command. Please try again.")
                continue

            # 2. Show the plan to the user
            print("\nGenerated Plan:")
            for i, action in enumerate(plan):
                print(f"  Step {i+1}: {action.tool_name}.{action.action_name} with params {action.parameters}")
            print("-" * 20)

            # 3. Execute the plan
            engine.execute_plan(plan)
            print("-" * 20)

        except KeyboardInterrupt:
            print("\nExiting agent.")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
