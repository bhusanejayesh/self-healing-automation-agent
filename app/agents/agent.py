from google.adk import Agent, Workflow
from app.tools.file_tools import read_bdd_files
from app.tools.maven_tools import verify_maven_compile
from app.tools.file_tools import write_refactored_file
# 1. Define the specialized agents
wait_retry_agent = Agent(
    model="gemini-2.5-flash",
    name="wait_retry_specialist",
    instruction="Refactor Java Step Definition files to replace static waits with dynamic waits and retry logic."
)

assertion_refactor_agent = Agent(
    model="gemini-2.5-flash",
    name="assertion_refactor_specialist",
    instruction="Refactor Java Step Definition files to suggest resilient assertions and clean step definitions."
)

root_orchestrator = Agent(
    model="gemini-2.5-flash",
    name="root_orchestrator",
    instruction="Read files using read_bdd_files, delegate to specialists, write changes, and compile.",
    tools=[read_bdd_files, write_refactored_file, verify_maven_compile]
)

# 2. Orchestrate using ADK 2.0 Workflow
refactoring_workflow = Workflow(
    name="bdd_refactoring_workflow",
    edges=[
        ("START", root_orchestrator),
        (root_orchestrator, wait_retry_agent),
        (wait_retry_agent, assertion_refactor_agent)
    ]
)
