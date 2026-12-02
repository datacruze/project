import os

from google.adk.agents import Agent
from google.adk.sessions import InMemorySessionService
from toolbox_core import ToolboxSyncClient
from .datastore import datastore_search_tool
from .search_agent import search_agent_tool

# Configure short-term session to use the in-memory service
session_service = InMemorySessionService()

# Read the instructions from a file in the same
# directory as this agent.py file.
script_dir = os.path.dirname(os.path.abspath(__file__))
instruction_file_path = os.path.join(script_dir, "agent-prompt.txt")
with open(instruction_file_path, "r") as f:
    instruction = f.read()

# Set up the tools that we will be using for the root agent
toolbox_url = os.environ.get("TOOLBOX_URL", "http://127.0.0.1:5001")
print(f"Connecting to Toolbox at {toolbox_url}")
toolbox_client = ToolboxSyncClient(toolbox_url)
tools = [
    toolbox_client.load_tool("get-product-price"),
    datastore_search_tool,
    search_agent_tool,
]

# Create our agent
root_agent = Agent(
    name="root_agent",
    description="A helpful agent.",
    model="gemini-3-flash-preview",
    instruction=instruction,
    tools=tools,
)