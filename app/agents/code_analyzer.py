from google.adk import Agent
from app.tools.file_tools import read_bdd_files
from app.tools.templates import CODE_ANALYZER_INSTRUCTION

code_analyzer_agent = Agent(
    model="gemini-2.5-flash",
    name="code_analyzer",
    instruction=CODE_ANALYZER_INSTRUCTION,
    tools=[read_bdd_files]
)