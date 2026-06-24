from google.adk import Agent, Workflow
from app.tools.file_tools import read_bdd_files, write_refactored_file
from app.tools.maven_tools import verify_maven_compile, run_bdd_tests

# 1. Define the specialized agents
wait_retry_agent = Agent(
    model="gemini-2.5-flash",
    name="wait_retry_specialist",
    instruction=(
        "Refactor Java Step Definition files to: "
        "1. Replace static waits (Thread.sleep) with dynamic waits (WebDriverWait) or polling. "
        "2. Detect delay patterns and introduce retry logic. "
        "3. Add intelligent wait/retry for data consistency. "
        "4. Implement retry mechanisms and tune timeouts based on typical element availability."
    )
)

assertion_refactor_agent = Agent(
    model="gemini-2.5-flash",
    name="assertion_refactor_specialist",
    instruction=(
        "Refactor Java Step Definition files to: "
        "1. Suggest stronger and resilient assertions (e.g., using AssertJ or Hamcrest). "
        "2. Automatically refactor step definitions for modularity and clarity. "
        "3. Convert hard-coded if/else conditions to condition-based validation."
    )
)

root_orchestrator = Agent(
    model="gemini-2.5-flash",
    name="root_orchestrator",
    instruction=(
        "Orchestrate the self-healing workflow: "
        "1. Read BDD files. 2. Delegate to specialists for wait and assertion refactoring. "
        "3. Write changes to disk. 4. Verify compilation. "
        "5. Run tests via run_bdd_tests (handling retries) and publish the results."
    ),
    tools=[read_bdd_files, write_refactored_file, verify_maven_compile, run_bdd_tests]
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
