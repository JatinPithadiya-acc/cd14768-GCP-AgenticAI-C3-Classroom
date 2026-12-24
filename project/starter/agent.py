import os

from google.adk.agents import Agent
from google.adk.sessions import InMemorySessionService
from toolbox_core import ToolboxSyncClient

# Import Vertex AI Search Datastore tool
from .datastore import search_datastore_tool

# Import Google Search agent tool
from .search_agent import search_agent_tool


# --------------------------------------------------
# 1. Configure short-term session storage
# --------------------------------------------------

session_service = InMemorySessionService()


# --------------------------------------------------
# 2. Read agent instructions from file
# --------------------------------------------------

script_dir = os.path.dirname(os.path.abspath(__file__))

instruction_file_path = os.path.join(
    script_dir,
    "agent-prompt.txt"
)

with open(instruction_file_path, "r", encoding="utf-8") as f:
    instruction = f.read()


# --------------------------------------------------
# 3. Configure MCP Toolbox database connection
# --------------------------------------------------

# Read Toolbox URL from environment variable.
# Use localhost as the default.
toolbox_url = os.environ.get(
    "TOOLBOX_URL",
    "http://127.0.0.1:5000"
)

# Initialize MCP Toolbox client
db_client = ToolboxSyncClient(toolbox_url)

# Load the MySQL product database tool.
# This name must match the tool defined in tools.yaml.
product_database_tool = db_client.load_tool(
    "search_products"
)


# --------------------------------------------------
# 4. Configure tools for root agent
# --------------------------------------------------

tools = [
    search_datastore_tool,
    search_agent_tool,
    product_database_tool
]


# --------------------------------------------------
# 5. Create root agent
# --------------------------------------------------

# Gemini 4 Hydrogen is selected for interactive customer
# service because it provides low-latency responses and
# reliable tool-calling for this multi-tool workflow.

root_agent = Agent(
    name="bettys_bird_boutique_agent",

    model="gemini-4-hydrogen",

    description=(
        "A customer service assistant for Betty's Bird Boutique "
        "that helps customers with store information, "
        "bird care questions, product availability, and pricing."
    ),

    instruction=instruction,

    tools=tools
)