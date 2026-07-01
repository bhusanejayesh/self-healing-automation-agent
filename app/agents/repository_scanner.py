from google.adk import Agent
from app.tools.templates import REPOSITORY_SCANNER_INSTRUCTION

repository_scanner_agent = Agent(
    model="gemini-2.5-flash",
    name="repository_scanner",
    instruction=REPOSITORY_SCANNER_INSTRUCTION,
    tools=[] # Relies on orchestrator passing directory structure
)