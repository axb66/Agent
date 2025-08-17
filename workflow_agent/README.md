# Workflow Agent

This project is a simple, rule-based agent that can understand a natural language command and execute a workflow using a browser and file system tools.

## Architecture

The agent is built with a modular architecture, consisting of the following components:

- **`main.py`**: The command-line interface (CLI) entry point for interacting with the agent.
- **`shared/`**: Contains shared data structures, like the `Action` and `Plan` objects.
- **`tools/`**: Contains the tools the agent can use.
  - `browser.py`: A tool for searching the web and reading website content.
  - `filesystem.py`: A tool for reading and writing files.
- **`planner/`**: Contains the `Planner`, which takes a user's query and converts it into a `Plan` (a sequence of `Action`s).
- **`execution/`**: Contains the `ExecutionEngine`, which takes a `Plan` and executes it by calling the appropriate tools.

## How to Run

1.  **Install Dependencies:**
    First, install the required Python packages from `requirements.txt`.

    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Agent:**
    Start the agent's interactive CLI by running the `main.py` module.

    ```bash
    python -m workflow_agent.main
    ```

## Example Usage

Once the agent is running, you can give it commands. The planner currently understands simple commands for searching and saving.

**Example 1: Search the web**

```
> Suche nach dem Wetter in Berlin
```

**Example 2: Search and save the result**

```
> Suche nach der Hauptstadt von Deutschland und speichere das Ergebnis in `hauptstadt.txt`
```

The agent will print the plan it generated and then execute it step by step.
