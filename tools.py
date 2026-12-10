
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper


# Search tool
search = DuckDuckGoSearchRun()

@tool
def search_tool(query: str) -> str:
    """Search the internet for information about a topic."""
    return search.run(query)


# Wikipedia tool
wikipedia = WikipediaAPIWrapper()

@tool
def wiki_tool(query: str) -> str:
    """Search Wikipedia for information about a topic."""
    return wikipedia.run(query)


# Save tool
@tool
def save_tool(data: str) -> str:
    """Save research information to a text file."""
    with open("research_output.txt", "a", encoding="utf-8") as file:
        file.write(data + "\n\n")

    return "Research saved successfully."
