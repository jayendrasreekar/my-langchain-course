# LangChain Course 🦜🔗

Personal learning repository for exploring **LangChain** and **LangGraph** — building AI agents with real-world tools.

## 🌿 Branches

Each branch contains a self-contained project:

| Branch | Description |
|--------|-------------|
| `project/hello-world` | First AI agent — basic LLM integration |
| `project/react-search-agent` | ReAct search agent with Tavily + structured outputs |

## ⚙️ Setup

```bash
# Clone the repo
git clone https://github.com/jayendrasreekar/my-langchain-course
cd langchain-course

# Activate the virtual environment
source .venv/bin/activate

# Install dependencies
uv sync

# Add your API keys
cp .env.example .env  # then fill in your keys

# Run
python main.py
```

## 🔑 Environment Variables

Create a `.env` file with:

```
OPENAI_API_KEY=your-openai-key
TAVILY_API_KEY=your-tavily-key
```
