# AI Research Agent Tutorial

Learn how to build an intelligent research assistant powered by LangChain and OpenAI that autonomously gathers information, synthesizes it, and generates structured research papers.

## Overview

This project demonstrates a complete AI agent workflow that combines:
- **Language Models** (GPT via OpenAI API)
- **Tool Integration** (Web search, Wikipedia, file operations)
- **Agent Architecture** (ReAct pattern with tool-calling)
- **Output Parsing** (Pydantic for structured responses)

The agent accepts a research query, uses multiple tools to gather information, and outputs a structured research response with sources and metadata.

## Architecture

```
User Query
    ↓
LangChain Agent (GPT-based)
    ↓
Tool Selector (decides which tools to use)
    ├→ DuckDuckGo Web Search
    ├→ Wikipedia Query
    └→ File Saving
    ↓
Research Compilation
    ↓
Output Parser (Pydantic)
    ↓
Structured JSON Response
```

## Usage

Enter a research query when prompted:
```
Enter your research query: What are the latest developments in quantum computing?, save to a file
```

The agent will:
1. Search the web and Wikipedia for relevant information
2. Synthesize the findings into a structured response
3. Save the research output to `research_output.txt`
4. Display the structured response with sources


## How It Works: Step-by-Step

1. **Input**: User provides a research query
2. **Agent Reasoning**: LLM decides which tools to use based on the query
3. **Tool Execution**: Agent calls appropriate tools (search, wiki, etc.)
4. **Information Synthesis**: LLM combines all gathered information
5. **Output Formatting**: Response is structured using Pydantic
6. **Persistence**: Results are saved with timestamps

## Extending the Agent

To add new tools, modify `tools.py`:

```python
def custom_tool_function(input_text: str):
    # Your implementation
    return result

custom_tool = Tool(
    name="custom_tool",
    func=custom_tool_function,
    description="Description of what this tool does",
)
```

Then add it to the tools list in `main.py`:
```python
tools = [search_tool, wiki_tool, save_tool, custom_tool]
```

## Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Reference](https://platform.openai.com/docs/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
