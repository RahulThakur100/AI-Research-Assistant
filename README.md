# AI Research Assistant

A powerful research assistant built with LangChain that leverages AI agents and tool calling to gather comprehensive information from multiple sources including web search, Wikipedia and file storage.

## 🚀 Features

- **Multi-source Research**: Combines web search, Wikipedia and file storage capabilities
- **Structured Output**: Uses Pydantic models for consistent, structured responses
- **Tool Calling**: Demonstrates LangChain's agent architecture with custom tools
- **Error Handling**: Robust error handling and user feedback
- **Extensible**: Easy to add new research tools and capabilities

## 🛠️ Tech Stack

- **LangChain**: Core framework for building LLM applications
- **OpenAI GPT-4**: Primary language model for research and analysis
- **Pydantic**: Data validation and structured output
- **DuckDuckGo Search**: Web search capabilities
- **Wikipedia API**: Encyclopedic information retrieval
- **Python 3.8+**: Core programming language

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Internet connection for web search and Wikipedia access

## 🔧 Installation

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd ai-research-assistant
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

## 🚀 Usage

1. **Run the research assistant**

   ```bash
   python main.py
   ```

2. **Enter your research query**

   ```
   What can I help you research? Artificial Intelligence in Healthcare
   ```

3. **View structured results**
   The assistant will provide:
   - Topic summary
   - Comprehensive research findings
   - Sources used
   - Tools utilized

## 🏗️ Architecture

### Core Components

- **`main.py`**: Main application with agent setup and execution
- **`tools.py`**: Custom research tools (web search, Wikipedia, file saving)
- **`ResearchResponse`**: Pydantic model for structured output

### Agent Flow

1. **User Input**: Research query received
2. **Tool Selection**: Agent chooses appropriate tools based on query
3. **Information Gathering**: Tools execute searches and retrieve data
4. **Synthesis**: LLM processes and synthesizes information
5. **Structured Output**: Results formatted using Pydantic model

## 🔧 Available Tools

### Web Search Tool

- **Purpose**: Search for current information on any topic
- **Best for**: Recent news, articles, current events
- **Powered by**: DuckDuckGo Search API

### Wikipedia Tool

- **Purpose**: Access detailed, factual information
- **Best for**: Background information, definitions, historical context
- **Configuration**: Optimized for 3 results with 500 character summaries

### File Save Tool

- **Purpose**: Save research results to text files
- **Features**: Timestamped entries, append mode
- **Output**: `research_output.txt`

## 📊 Example Output

```json
{
  "topic": "Artificial Intelligence in Healthcare",
  "summary": "AI is revolutionizing healthcare through diagnostic tools, treatment optimization and patient care automation...",
  "sources": [
    "Web Search Results",
    "Wikipedia: Artificial Intelligence",
    "Medical AI Research Papers"
  ],
  "tools_used": ["web_search", "wikipedia_search", "save_text_to_file"]
}
```

## 🎯 LangChain Concepts Demonstrated

This project showcases several key LangChain concepts:

### 1. **Tool Calling Agents**

- Uses `create_tool_calling_agent` for function calling capabilities
- Demonstrates how agents can dynamically choose and use tools

### 2. **Structured Output Parsing**

- Implements `PydanticOutputParser` for consistent response formatting
- Shows how to enforce output schemas with LLMs

### 3. **Prompt Engineering**

- Uses `ChatPromptTemplate` with system messages and placeholders
- Demonstrates proper prompt structure for agent-based applications

### 4. **Custom Tools**

- Creates custom tools using LangChain's `Tool` class
- Shows integration of external APIs and services

### 5. **Agent Execution**

- Uses `AgentExecutor` for running agents with error handling
- Demonstrates proper agent lifecycle management

## 🔄 Extending the Project

### Adding New Tools

1. **Create tool function** in `tools.py`:

   ```python
   def new_research_tool(query: str) -> str:
       # Your tool logic here
       return result

   new_tool = Tool(
       name="new_tool_name",
       func=new_research_tool,
       description="Description of what this tool does"
   )
   ```

2. **Add to tools list** in `main.py`:
   ```python
   tools = [search_tool, wiki_tool, save_tool, new_tool]
   ```

### Modifying Output Schema

Update the `ResearchResponse` model in `main.py`:

```python
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]
    # Add new fields here
    confidence_score: float
    research_date: str
```

## 🐛 Troubleshooting

### Common Issues

1. **API Key Error**

   - Ensure `OPENAI_API_KEY` is set in your `.env` file
   - Verify the API key is valid and has sufficient credits

2. **Import Errors**

   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Search Failures**
   - Verify internet connection
   - Check if DuckDuckGo or Wikipedia are accessible

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

If you encounter any issues or have questions, please open an issue on GitHub.

---

**Built with ❤️ using LangChain and OpenAI**
