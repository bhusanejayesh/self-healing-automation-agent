from google.adk import Agent, Workflow
from .code_analyzer import code_analyzer_agent
from .runtime_analyzer import runtime_analyzer_agent
from .root_cause import root_cause_agent as rca_agent
from .flakiness_classifier import flakiness_classifier_agent
# Note: The following agents are currently placeholders or missing from the file system
from .self_healer import self_healer_agent as fix_generator_agent

root_orchestrator = Agent(
    model="gemini-2.5-flash",
    name="root_orchestrator",
    instruction=(
        "Orchestrate the self-healing automation workflow. "
        "1. Invoke Code and Runtime analysis. "
        "2. Perform Root Cause Correlation. "
        "3. Classify flakiness and determine severity. "
        "4. Generate and validate safe code fixes. "
        "5. Respect retry guardrails. "
        "6. Finalize with a flakiness report."
    )
)

# 2. Orchestrate using ADK 2.0 Workflow
refactoring_workflow = Workflow(
    name="self_healing_workflow",
    edges=[
        ("START", root_orchestrator),
        (root_orchestrator, code_analyzer_agent),
        (root_orchestrator, runtime_analyzer_agent),
        (code_analyzer_agent, rca_agent),
        (runtime_analyzer_agent, rca_agent),
        (rca_agent, flakiness_classifier_agent),
        (flakiness_classifier_agent, fix_generator_agent),
    ]
)
