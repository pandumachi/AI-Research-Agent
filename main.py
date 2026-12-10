
from dotenv import load_dotenv
from pydantic import BaseModel

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool
import os 

load_dotenv()


# Define structured response
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


# Initialize Gemini 2.5 Flash
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    disable_streaming=True
)

# Output parser
parser = PydanticOutputParser(
    pydantic_object=ResearchResponse
)


# Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.

            Answer the user query and use necessary tools.

            Wrap the final output in this format and provide no other text:

            {format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(
    format_instructions=parser.get_format_instructions()
)


# Available tools
tools = [search_tool, wiki_tool, save_tool]


# Create agent
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools
)


# Create agent executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)


# Get user query
query = input("What can I help you research? ")

raw_response = agent_executor.invoke(
    {
        "query": query,
        "chat_history": []
    }
)


# Parse structured response
try:
    structured_response = parser.parse(
        raw_response["output"]
    )

    print("\nStructured Research Response:")
    print(structured_response.model_dump_json(indent=4))

except Exception as e:
    print("Error parsing response:", e)
    print("Raw Response:", raw_response)
