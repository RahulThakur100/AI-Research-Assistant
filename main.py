"""
AI Research Assistant

A LangChain-based research assistant that uses tool calling to gather information
from multiple sources including web search, Wikipedia, and save results to files.
"""

import os
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool


# Load environment variables
load_dotenv()


class ResearchResponse(BaseModel):
    """Structured response model for research results."""
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


def setup_llm_and_parser():
    """Initialize the LLM and output parser."""
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY")
    )
    parser = PydanticOutputParser(pydantic_object=ResearchResponse)
    return llm, parser


def create_research_prompt(parser):
    """Create the chat prompt template for the research agent."""
    return ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query in **pure JSON only**, no backticks or markdown and use necessary tools.
            IMPORTANT: Always use the save_text_to_file tool at the end to save your research results.
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]).partial(format_instructions=parser.get_format_instructions())


def create_research_agent(llm, prompt):
    """Create the research agent with tools."""
    tools = [search_tool, wiki_tool, save_tool]
    agent = create_tool_calling_agent(
        llm=llm,
        prompt=prompt,
        tools=tools
    )
    return AgentExecutor(agent=agent, tools=tools, verbose=True)


def main():
    """Main function to run the research assistant."""
    # Check for required environment variables
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required.")
        return

    # Setup components
    llm, parser = setup_llm_and_parser()
    prompt = create_research_prompt(parser)
    agent_executor = create_research_agent(llm, prompt)

    # Get user query
    query = input("What can I help you research? ")

    if not query.strip():
        print("Please provide a research query.")
        return

    try:
        # Execute research
        print("\n🔍 Starting research...")
        raw_response = agent_executor.invoke({"query": query})

        # Parse and display results
        structured_response = parser.parse(raw_response["output"])
        print("\n📊 Research Results:")
        print(f"Topic: {structured_response.topic}")
        print(f"Summary: {structured_response.summary}")
        print(f"Sources: {', '.join(structured_response.sources)}")
        print(f"Tools Used: {', '.join(structured_response.tools_used)}")
        
        # Auto-save results if save tool wasn't used
        if "save_text_to_file" not in structured_response.tools_used:
            print("\n💾 Auto-saving results...")
            from tools import save_to_txt
            save_result = save_to_txt(
                f"Topic: {structured_response.topic}\n"
                f"Summary: {structured_response.summary}\n"
                f"Sources: {', '.join(structured_response.sources)}\n"
                f"Tools Used: {', '.join(structured_response.tools_used)}"
            )
            print(f"✅ {save_result}")

    except Exception as e:
        print(f"❌ Error during research: {e}")
        print(
            f"Raw Response: {raw_response.get('output', 'No output available')}")


if __name__ == "__main__":
    main()
