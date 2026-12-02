import os

from google.adk.agents import Agent
from google.adk.tools import AgentTool, google_search

# Definition of an agent tool that accesses Grounding with Google Search

# Read the instructions from a file in the same
# directory as this file.
script_dir = os.path.dirname(os.path.abspath(__file__))
instruction_file_path = os.path.join(script_dir, "search-prompt.txt")
with open(instruction_file_path, "r") as f:
    instruction = f.read()

model = "gemini-3-flash-preview"

search_agent = Agent(
    name="search_agent",
    description="An agent that answers general knowledge questions using grounded Google Search.",
    instruction=instruction,
    model=model,
    tools=[google_search],
)

search_agent_tool = AgentTool(agent=search_agent)
