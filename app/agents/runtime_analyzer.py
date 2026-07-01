from google.adk import Agent
from app.tools.file_tools import read_test_logs
from app.tools.templates import RUNTIME_ANALYZER_INSTRUCTION

runtime_analyzer_agent = Agent(
    model="gemini-2.5-flash",
    name="runtime_analyzer",
    instruction=RUNTIME_ANALYZER_INSTRUCTION,
    tools=[read_test_logs]
)