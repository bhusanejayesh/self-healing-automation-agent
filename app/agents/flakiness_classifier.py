from google.adk import Agent
from app.tools.templates import FLAKINESS_CLASSIFIER_INSTRUCTION

flakiness_classifier_agent = Agent(
    model="gemini-2.5-flash",
    name="flakiness_classifier",
    instruction=FLAKINESS_CLASSIFIER_INSTRUCTION,
    tools=[]
)