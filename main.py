from smolagents import ToolCallingAgent, tool
from smolagents import LiteLLMModel
from ollama import chat


# =========================================================
# TOOLS
# =========================================================

@tool
def web_search(query: str) -> str:
    """
    Search the web for information.

    Args:
        query: Search query
    """
    from duckduckgo_search import DDGS

    results = []

    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=5):
            results.append(
                f"Title: {r['title']}\n"
                f"Body: {r['body']}\n"
                f"Link: {r['href']}\n"
            )

    return "\n\n".join(results)


@tool
def save_report(content: str, filename: str) -> str:
    """
    Save text into a file.

    Args:
        content: Text content
        filename: File name
    """
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    return f"Report saved successfully as {filename}"


@tool
def vision_tool(image_path: str) -> str:
    """
    Analyze an image.

    Args:
        image_path: Path of image file
    """

    response = chat(
        model="gemma3:4b",
        messages=[
            {
                "role": "user",
                "content": "Describe this image in detail.",
                "images": [image_path]
            }
        ]
    )

    return response["message"]["content"]


# =========================================================
# MODEL
# =========================================================

MODEL_NAME = "ollama/gemma3:4b"

model = LiteLLMModel(
    model_id=MODEL_NAME
)


# =========================================================
# RESEARCH AGENT
# =========================================================

research_agent = ToolCallingAgent(
    name="research_agent",
    description="Searches the web and gathers information.",
    tools=[web_search],
    model=model,
    instructions="""
You are a research agent.

Your job:
- Search the web
- Collect information
- Return research summaries

Always use tools when needed.
Tool calls must be valid JSON.
"""
)


# =========================================================
# VISION AGENT
# =========================================================

vision_agent = ToolCallingAgent(
    name="vision_agent",
    description="Analyzes images and screenshots.",
    tools=[vision_tool],
    model=model,
    instructions="""
You are a vision analysis agent.

Your job:
- Analyze images
- Describe screenshots/photos clearly

Always use the vision tool.
Tool calls must be valid JSON.
"""
)


# =========================================================
# WRITER AGENT
# =========================================================

writer_agent = ToolCallingAgent(
    name="writer_agent",
    description="Creates summaries and saves reports.",
    tools=[save_report],
    model=model,
    instructions="""
You are a writer agent.

Your job:
- Create summaries
- Save reports into files

Always use save_report when user asks to save.
Tool calls must be valid JSON.
"""
)


# =========================================================
# MANAGER AGENT
# =========================================================

manager_agent = ToolCallingAgent(
    tools=[],
    managed_agents=[
        research_agent,
        vision_agent,
        writer_agent
    ],
    model=model,
    instructions="""
You are the manager agent.

Your job:
- Understand user request
- Delegate tasks to correct agents
- Combine results

Use:
- research_agent for web research
- vision_agent for image analysis
- writer_agent for saving reports

Managed agent calls must be valid JSON.
"""
)


# =========================================================
# USER INPUT
# =========================================================

user_task = input("Enter your task: ")


# =========================================================
# RUN
# =========================================================

response = manager_agent.run(user_task)

print("\n")
print("=" * 60)
print("FINAL RESPONSE")
print("=" * 60)
print(response)