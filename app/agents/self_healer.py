from google.adk import Agent
from app.tools.file_tools import write_refactored_file
from app.tools.templates import FIX_GENERATOR_INSTRUCTION

self_healer_agent = Agent(
    model="gemini-2.5-flash",
    name="self_healer",
    instruction=FIX_GENERATOR_INSTRUCTION,
    tools=[write_refactored_file]
)