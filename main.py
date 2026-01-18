# Load environment variables from .env file
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from tools import search_tool, wiki_tool, save_tool

load_dotenv()

# Define the structure of the research response using Pydantic
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

# Initialize the language model
llm = ChatOpenAI(model="gpt-5-nano")

# Create a parser to convert LLM output into ResearchResponse objects
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

# Build the prompt template with system instructions and placeholders for dynamic content
prompt = ChatPromptTemplate.from_messages(
    [
        # System prompt defining the assistant's role and behavior
        (
            "system", 
            """
            You are a research assistant that will help generate a research paper (three paragraphs max).
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        # Placeholder for conversation history
        ("placeholder", "{chat_history}"),
        # Placeholder for user input
        ("human", "{query}"),
        # Placeholder for agent's intermediate steps and reasoning
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

# Define available tools for the agent
tools = [search_tool, wiki_tool, save_tool]

# Create the agent with tool-calling capabilities
agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt,
)

# Wrap the agent with an executor to manage tool invocation and response handling
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# Get user query and invoke the agent
query = input("Enter your research query: ")
raw_response = agent_executor.invoke({"query": query})

# Parse the response and handle any errors
try:
    structured_response = parser.parse(raw_response.get("output")[0]["text"])
    print(structured_response)
except Exception as e:
    print("Failed to parse response: ", e, "Raw response: ", raw_response)