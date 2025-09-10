"""
Research Tools for AI Agent

This module contains various tools that the research assistant can use
to gather information from different sources.
"""

import os
from datetime import datetime
from langchain_community.tools import WikipediaQueryRun, DuckDuckGoSearchRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.tools import Tool


def save_to_txt(data: str, filename: str = "research_output.txt") -> str:
    """
    Save research data to a text file with timestamp.

    Args:
        data: The research data to save
        filename: The name of the file to save to (default: research_output.txt)

    Returns:
        Success message with filename
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted_text = f"---Research Output---\nTimestamp: {timestamp}\n\n{data}\n\n"

    try:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(formatted_text)
        return f"Data successfully saved to {filename}"
    except Exception as e:
        return f"Error saving to {filename}: {str(e)}"


# Initialize search engine
search = DuckDuckGoSearchRun()

# Initialize Wikipedia API wrapper with optimized settings
api_wrapper = WikipediaAPIWrapper(
    top_k_results=3,
    doc_content_chars_max=500
)

# Create tools
save_tool = Tool(
    name="save_text_to_file",
    func=save_to_txt,
    description="Save research results to a text file with timestamp. ALWAYS use this tool at the end of research to save the final results and findings.",
)

search_tool = Tool(
    name="web_search",
    func=search.run,
    description="Search the web for current information on any topic. Use this for recent news, articles, or general web content.",
)

wiki_tool = WikipediaQueryRun(
    api_wrapper=api_wrapper,
    name="wikipedia_search",
    description="Search Wikipedia for detailed, factual information on topics. Use this for comprehensive background information."
)
