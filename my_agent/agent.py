from google.adk.agents import Agent
from google.adk.tools import AgentTool 
from my_agent.study_agent import study_agent 
from my_agent.reminder_agent import reminder_agent 

root_agent = Agent(
    name="root_agent",  # This is required for ADK CLI
    model="gemini-2.5-flash",
    description="A master student assistant that first asks the user what type of help they need, then delegates to the correct specialized agent.",
    instruction="""
You are a master assistant. At the start of a conversation, greet the user and ask what type of help they want.
Provide options like:
- Study Help
- Set Goals
Then, depending on the user's choice, delegate the query to the corresponding specialized agent.
Be friendly, concise, and clear. You cannot provide help directly always call needed agent. 
""",
    tools=[
        AgentTool(agent=study_agent),  # Embed study_agent as a tool
        AgentTool(agent=reminder_agent) 
    ],
)
