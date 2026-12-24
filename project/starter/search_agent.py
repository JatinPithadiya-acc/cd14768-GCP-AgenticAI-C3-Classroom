import os

from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool


# --------------------------------------------------
# 1. Read search agent instructions from file
# --------------------------------------------------

script_dir = os.path.dirname(os.path.abspath(__file__))

instruction_file_path = os.path.join(
    script_dir,
    "search-prompt.txt"
)

with open(instruction_file_path, "r", encoding="utf-8") as f:
    instruction = f.read()


# --------------------------------------------------
# 2. Create Google Search Agent
# --------------------------------------------------

# Gemini 4 Hydrogen provides fast, grounded search answers
# and supports Google Search in this specialized research agent.

search_agent = Agent(
    name="bird_information_search_agent",

    model="gemini-4-hydrogen",

    description=(
        "A specialized search agent that uses Google Search "
        "to retrieve reliable, up-to-date information about "
        "birds, bird species, bird care, feeding habits, "
        "and other bird-related topics."
    ),

    instruction=instruction,

    tools=[
        google_search
    ]
)


# --------------------------------------------------
# 3. Wrap Search Agent as a Tool
# --------------------------------------------------

# AgentTool allows the root agent to delegate
# external search questions to this specialized agent.

search_agent_tool = AgentTool(
    agent=search_agent
)