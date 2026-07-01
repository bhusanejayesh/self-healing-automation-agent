from google.adk import Agent
from app.tools.templates import RCA_INSTRUCTION

root_cause_agent = Agent(
    model="gemini-2.5-flash",
    name="root_cause",
    instruction=RCA_INSTRUCTION,
    tools=[]
)