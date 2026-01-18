# Import necessary tools and utilities from LangChain
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import Tool
from datetime import datetime

# Function to save research data to a text file with timestamp
def save_to_txt(data: str, filename: str = "research_output.txt"):
    # Get current date and time formatted as a string
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Format the data with a header and timestamp
    formatted_text = f"--- Research Output ---\nTimestamp: {timestamp}\n\n{data}\n\n"

    # Append the formatted text to the specified file
    with open(filename, "a", encoding="utf-8") as f:
        f.write(formatted_text)
    
    # Return confirmation message
    return f"Data successfully saved to {filename}"

# Create a LangChain tool wrapper for the save_to_txt function
save_tool = Tool(
    name="save_text_to_file",
    func=save_to_txt,
    description="Saves the provided research data to a text file with a timestamp.",
)

# Initialize DuckDuckGo search engine
search = DuckDuckGoSearchRun()
# Wrap it as a LangChain tool for web searching
search_tool = Tool(
    name="search",
    func=search.run,
    description="Search the web for information.",
)

# Set up Wikipedia API wrapper with result limits
api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100)
# Create a Wikipedia query tool with the configured wrapper
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)