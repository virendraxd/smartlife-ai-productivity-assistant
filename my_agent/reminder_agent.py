import json
import os
from google.adk.agents import Agent

TASKS_FILE = "tasks.json"

def load_tasks() -> list:
    if os.path.exists(TASKS_FILE):
        try:
            # Using 'with open' for better resource management
            with open(TASKS_FILE, "r") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except:
            return []
    return []

def save_tasks(tasks_list: list):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks_list, f, indent=2)

tasks = load_tasks()


# --- Tool Functions: Return Type Hint Removed ---

# Removed -> dict
def add_goal(goal: str):
    """
    Add a new goal to the list.
    Args:
        goal: str - The goal text to add.
    """
    if not goal.strip():
        return {"status": "error", "error_message": "No goal provided."}
    tasks.append(goal)
    save_tasks(tasks)
    return {"status": "success", "message": f"Goal added: '{goal}'"}


# Removed -> dict
def view_goals():
    """
    View all saved goals.
    Args:
        None
    """
    return {
        "status": "success",
        "goals": tasks,
        "message": "Here are your goals:" if tasks else "No goals set yet."
    }


# Removed -> dict
def delete_goal(goal: str):
    """
    Delete a specific goal.
    Args:
        goal: str - The exact goal text to delete.
    """
    if goal in tasks:
        tasks.remove(goal)
        save_tasks(tasks)
        return {"status": "success", "message": f"Goal removed: '{goal}'"}
    return {"status": "error", "error_message": f"Goal not found: '{goal}'"}


# ---------------------------------------------

reminder_agent = Agent(
    name="reminder_agent",
    model="gemini-2.5-flash",
    description="Reminder agent to add, view, and delete goals.",
    instruction="Help the user manage tasks.",
    tools=[add_goal, view_goals, delete_goal],
)

# -----------------------------
# Example usage (optional loop for testing) - Remains Unchanged
# -----------------------------
if __name__ == "__main__":
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Exiting Reminder Agent...")
            break
        elif user_input.lower().startswith("add goal"):
            goal_text = user_input[len("add goal"):].strip()
            res = add_goal(goal_text)
            print(res["message"])
        elif user_input.lower().startswith("delete goal"):
            goal_text = user_input[len("delete goal"):].strip()
            res = delete_goal(goal_text)
            print(res.get("message") or res.get("error_message"))
        elif user_input.lower() == "view goals":
            res = view_goals()
            print(res["message"])
            for g in res["goals"]:
                print("-", g)
        else:
            print("Command not recognized. Use 'add goal', 'delete goal', or 'view goals'.")