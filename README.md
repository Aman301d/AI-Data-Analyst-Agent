<div align="center">

# ⚡ NEXUS AI
### THE INTELLIGENT DATA ANALYST

**Turn raw data into clear answers, meaningful insights, and data-driven decisions.**

An AI-powered data analysis agent combining **Google Gemini, LangGraph, Pandas, SQL, FastAPI, and Streamlit** — built to let users explore datasets and ask questions in natural language.

<br/>

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agent_Workflow-1C3C3C?style=for-the-badge)](https://www.langchain.com/langgraph)
[![Gemini](https://img.shields.io/badge/Google_Gemini-AI_Model-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

<br/>

**UPLOAD → EXPLORE → ASK → ANALYZE → UNDERSTAND**

</div>

---

## ✨ Overview

Data is everywhere. Useful answers are not.

Exploring a dataset often means writing queries, filtering rows, calculating statistics, building charts, and switching between multiple tools. For someone who simply wants to understand their data, that process can become a barrier.

**NEXUS AI** brings these steps together in one interactive workspace.

Upload a CSV or Excel dataset, inspect its structure, explore its statistics and visualizations, and ask questions in plain English. The agent interprets the request, selects suitable analytical tools, works with the active dataset, and returns a natural-language response.

Rather than being just a chatbot that talks about data, NEXUS AI connects an LLM to real data-analysis operations using a tool-enabled, graph-orchestrated workflow.

### 🎯 The Core Idea

> **Don't just ask an AI model about data. Give it the tools to work with the data.**

---
## 🖥️ NEXUS AI — Application Showcase

Experience the intelligence, analytics, and interactive capabilities of **NEXUS AI** through the application screenshots below.

### 📊 01. Executive Dashboard
Get a unified overview of your dataset, key metrics, and analytical insights.

![NEXUS AI Dashboard](AI%20Data%20Analyst%20Agent/screenshots/dashboard.png)

### 🗂️ 02. Dataset Explorer
Explore uploaded datasets with structured previews, data summaries, and dataset-level insights.

![Dataset Preview](AI%20Data%20Analyst%20Agent/screenshots/dataset-preview.png)

### 📈 03. Analytics Studio
Transform raw data into meaningful visualizations and interactive analytical insights.

![Analytics Studio](AI%20Data%20Analyst%20Agent/screenshots/analytics-studio.png)

### 🤖 04. AI Analyst
Interact with your data using natural language and let the AI-powered agent investigate questions, execute analytical tools, and generate intelligent responses.

![AI Analyst](AI%20Data%20Analyst%20Agent/screenshots/ai-analyst.png)






## 🖥️ Application Screenshots

### 📊 Main Dashboard
![NEXUS AI Dashboard](screenshots/dashboard.png)

### 🗂️ Dataset Preview
![Dataset Preview](screenshots/dataset-preview.png)

### 📈 Analytics Studio
![Analytics Studio](screenshots/analytics-studio.png)

### 🤖 AI Analyst
![AI Analyst](screenshots/ai-analyst.png)

![NEXUS AI Dashboard](AI%20Data%20Analyst%20Agent/screenshots/dashboard.png)

![Dataset Preview](AI%20Data%20Analyst%20Agent/screenshots/dataset-preview.png)

![Analytics Studio](AI%20Data%20Analyst%20Agent/screenshots/analytics-studio.png)

![AI Analyst](AI%20Data%20Analyst%20Agent/screenshots/ai-analyst.png)


## 🚀 What Can NEXUS AI Do?

### 📂 1. Upload and Work with Your Own Dataset

Bring your data into the workspace.

- Upload CSV files.
- Upload Excel workbooks (`.xlsx`).
- Load the dataset into the backend for analysis.
- Inspect the active dataset's dimensions and columns.
- Work with a sample dataset included in the repository.

### 🔎 2. Understand Your Dataset

Get a quick view of what your data contains before asking deeper questions.

- Preview dataset records.
- Inspect rows and columns.
- View dataset-level information and summary metrics.
- Identify numeric and other column types.
- Review missing-value information.

### 📊 3. Explore Data Visually

The analytics workspace turns selected columns into interactive visual exploration.

- Generate Plotly-based visualizations.
- Explore numeric distributions.
- Compare values across categories.
- View patterns and relationships in the dataset.
- Use charts alongside the underlying dataset context.

### 🤖 4. Ask Questions in Natural Language

Interact with the dataset conversationally instead of writing every operation manually.

Example questions:

- "Give me an overview of this dataset."
- "Which product has the highest sales?"
- "Compare sales and profit across regions."
- "Which category performs best?"
- "Are there any unusual patterns in this dataset?"
- "What recommendations can you make based on these results?"

The agent uses the available dataset and analytical tools to work toward an answer.

### 🧰 5. Tool-Enabled Data Analysis

The agent is connected to analytical tools rather than relying only on its language-model response.

The project includes tools for working with the active Pandas dataset and executing SQL-based analysis. This allows the workflow to use programmatic operations when answering data questions.

### 🔀 6. LangGraph Agent Orchestration

The agent workflow is organized with LangGraph.

- Maintains a structured agent state.
- Connects the language model to available tools.
- Allows the model to request tool execution.
- Returns tool results to the agent for response generation.
- Separates model configuration, tool definitions, and graph construction into modules.

### 🧩 7. Separate Frontend and Backend

The application uses a two-part architecture:

- **Streamlit** provides the interactive user interface.
- **FastAPI** exposes backend operations through HTTP endpoints.
- The frontend communicates with the backend rather than directly owning the agent workflow.

This separation keeps interface code and analytical logic organized independently.

---

## 🏗️ System Architecture

NEXUS AI is structured into presentation, API, agent, and data-analysis layers.

### High-Level Architecture

```mermaid
flowchart TB
    USER(["👤 User"])

    subgraph FRONTEND["PRESENTATION LAYER"]
        UI["Streamlit Application"]
        DASH["Dataset Preview & Metrics"]
        CHARTS["Plotly Analytics"]
        CHAT["AI Analyst Chat"]
        UI --> DASH
        UI --> CHARTS
        UI --> CHAT
    end

    subgraph API["BACKEND API LAYER"]
        FASTAPI["FastAPI"]
        UPLOAD["Dataset Upload"]
        ASK["Ask Endpoint"]
        INFO["Dataset Information"]
        FASTAPI --> UPLOAD
        FASTAPI --> ASK
        FASTAPI --> INFO
    end

    subgraph AGENT["INTELLIGENCE LAYER — LANGGRAPH"]
        LLM["Google Gemini"]
        GRAPH["LangGraph Agent"]
        TOOLCALL{"Tool Required?"}
        PANDAS["Pandas Analysis Tools"]
        SQLTOOLS["SQL Analysis Tools"]
        RESPONSE["Natural-Language Response"]

        GRAPH --> LLM
        LLM --> TOOLCALL
        TOOLCALL -->|Yes| PANDAS
        TOOLCALL -->|Yes| SQLTOOLS
        PANDAS --> GRAPH
        SQLTOOLS --> GRAPH
        TOOLCALL -->|No| RESPONSE
    end

    subgraph DATA["DATA LAYER"]
        FILES[("CSV / Excel Dataset")]
        ACTIVE[("Active Dataset")]
        SQLITE[("SQLite Database")]
        FILES --> ACTIVE
        ACTIVE --> SQLITE
    end

    USER --> UI
    UI <-->|HTTP| FASTAPI
    UPLOAD --> FILES
    ASK --> GRAPH
    INFO --> ACTIVE
    PANDAS <--> ACTIVE
    SQLTOOLS <--> SQLITE
    RESPONSE --> FASTAPI
    FASTAPI --> UI
```

### Request Lifecycle

When a user asks a question:

1. The user enters a natural-language question in the Streamlit interface.
2. Streamlit sends the request to the FastAPI backend.
3. The backend passes the question to the LangGraph agent.
4. The agent uses Google Gemini to interpret the request and determine whether a tool is needed.
5. When appropriate, the agent invokes a Pandas or SQL analysis tool.
6. The tool performs an operation against the active dataset and returns its result.
7. The agent uses the tool output to formulate a response.
8. FastAPI returns the response to Streamlit.
9. The frontend displays the answer to the user.

### Dataset Upload Lifecycle

1. A user selects a CSV or Excel file in the interface.
2. The frontend sends the file to the upload endpoint.
3. FastAPI receives and processes the uploaded file.
4. Pandas loads the file into a DataFrame.
5. The backend sets that DataFrame as the active dataset.
6. The dataset information becomes available to the application's analysis workflow.

---

## 🧠 Inside the Agent

The key engineering idea behind NEXUS AI is the connection between a language model and executable data tools.

### 1. Language Model

Google Gemini is used as the reasoning and response-generation model.

The model helps interpret user questions and decide how to use the tools made available to the agent.

### 2. LangGraph Workflow

LangGraph coordinates the agent's execution flow.

The graph brings together:

- Model invocation.
- Tool-call handling.
- Tool execution.
- Tool-result processing.
- Final response generation.

This provides a more structured approach than putting all agent logic inside a single application function.

### 3. Pandas Analysis Tools

Pandas provides the programmatic foundation for working with tabular data.

The agent's Pandas tools operate on the active dataset and support data-oriented analysis.

### 4. SQL Analysis Tools

The project also includes a SQLite-based analysis path.

The SQL layer makes it possible to perform dataset queries through a relational database interface. The database is refreshed from the active dataset when the SQL execution path is used.

### 5. Active Dataset Management

The dataset manager provides a shared way for the backend components to access the currently active DataFrame.

This allows the upload flow and analysis tools to work against the same selected dataset during an application session.

---

## 🧩 Technology Stack

| Technology | Role in the Project |
|---|---|
| **Python** | Core programming language |
| **Google Gemini** | Language model for agent reasoning and responses |
| **LangGraph** | Agent workflow orchestration |
| **LangChain** | Model and tool integration |
| **Pandas** | Data loading and tabular analysis |
| **NumPy** | Numerical computing |
| **SQLite** | Relational database for SQL-based analysis |
| **FastAPI** | Backend API and request handling |
| **Streamlit** | Interactive frontend |
| **Plotly** | Interactive data visualizations |
| **Pydantic** | Request and data validation |
| **Uvicorn** | ASGI server |
| **python-dotenv** | Environment-variable configuration |

---

## 📁 Project Structure

```text
AI Data Analyst Agent/
│
├── backend/
│   ├── agent/
│   │   ├── graph.py              # LangGraph agent workflow
│   │   ├── llm.py                # Gemini model configuration
│   │   ├── tools.py              # Pandas / data-analysis tools
│   │   └── sql_tools.py          # SQL tool definitions
│   │
│   ├── analysis/
│   │   ├── dataset_manager.py    # Active dataset management
│   │   ├── data_loader.py        # Dataset loading
│   │   ├── data_cleaner.py       # Data cleaning operations
│   │   ├── analyzer.py           # Dataset analysis
│   │   ├── sql_database.py       # SQLite database operations
│   │   ├── sql_analyzer.py       # SQL analysis logic
│   │   └── sql_queries.py        # SQL query utilities
│   │
│   ├── api/
│   │   └── main.py               # FastAPI application and endpoints
│   │
│   └── __init__.py
│
├── frontend/
│   └── app.py                    # Streamlit user interface
│
├── data/
│   ├── sales.csv                 # Sample dataset
│   └── messy_sales.csv           # Sample dataset for data-quality exploration
│
├── screenshots/
│   ├── dashboard.png
│   ├── dataset-preview.png
│   ├── analytics-studio.png
│   └── ai-analyst.png
│
├── .streamlit/
│   └── config.toml
│
├── .env.example
├── .gitignore
└── README.md
```

---

## 🔌 Backend API

The FastAPI backend exposes the application's core operations.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Root endpoint |
| `GET` | `/health` | Health check |
| `GET` | `/dataset` | Retrieve active dataset information |
| `POST` | `/upload` | Upload a CSV or Excel dataset |
| `POST` | `/ask` | Submit a question to the AI agent |

### Interactive API Documentation

Once the backend is running, open:

**http://127.0.0.1:8000/docs**

FastAPI provides an interactive Swagger UI for exploring the available endpoints.

---

## ⚙️ Installation and Setup

Follow these steps to run NEXUS AI locally.

### Prerequisites

- Python installed
- Git
- A Google Gemini API key
- VS Code or another Python IDE

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "AI Data Analyst Agent"
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

Install the project dependencies used by the application:

```bash
python -m pip install pandas numpy openpyxl plotly streamlit fastapi "uvicorn[standard]" python-multipart python-dotenv requests pydantic langchain langchain-core langchain-google-genai langgraph
```

> If the repository includes a `requirements.txt` file, use `python -m pip install -r requirements.txt` instead.

### 4. Configure the Gemini API Key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

Keep your real API key private. **Never commit your `.env` file to GitHub.**

### 5. Start the Backend

Open a terminal in the project root:

```bash
python -m uvicorn backend.api.main:app --reload
```

The FastAPI backend should be available at:

```text
http://127.0.0.1:8000
```

### 6. Start the Frontend

Open a second terminal in the same project root, activate the virtual environment, and run:

```bash
python -m streamlit run frontend/app.py
```

Streamlit will display the local application URL in the terminal. Open that URL in your browser.

---

## 💬 Example Questions to Ask NEXUS AI

Try these prompts with the included sales dataset:

### Dataset Understanding
- "Give me a complete overview of this dataset."
- "How many rows and columns are there?"
- "Which columns are numeric?"

### Business Analysis
- "Which product has the highest sales?"
- "Compare sales and profit across products."
- "Which region performs best?"
- "Find the top-performing categories."

### Deeper Insights
- "Are there any unusual patterns in the data?"
- "What factors appear to be associated with higher profit?"
- "Identify possible business issues in this dataset."
- "Give me five actionable recommendations based on the data."

*The quality and specificity of answers depend on the uploaded dataset, its columns, and the operations available to the agent.*

---

## 🔐 Security and Data Handling

- Store API credentials in environment variables.
- Keep `.env` out of version control.
- Uploaded datasets are stored locally under the upload directory.
- The Git repository should contain sample data, not private user uploads.
- Do not upload confidential, personal, or sensitive datasets to a public repository.
- Review the data you upload before sharing or publishing it.

---

## ⚖️ Current Scope and Limitations

NEXUS AI is a portfolio project designed to demonstrate an end-to-end AI-assisted data-analysis workflow. It is not presented as a production-ready analytics platform.

Current implementation considerations:

- The active dataset is maintained in backend memory during the running application session.
- Restarting the backend resets the active dataset to the application's default dataset; a previously uploaded dataset may need to be uploaded again.
- The application is designed for local use and currently runs as a single backend process.
- Agent responses depend on the model, the available tools, and the structure and quality of the uploaded data.
- Generated insights should be checked against the underlying data before being used for important business decisions.
- Large datasets may require additional performance and memory optimizations.

---

## 🛣️ Possible Future Enhancements

The current project establishes the core workflow. Potential next steps could include:

- Automated data-quality reports.
- More advanced statistical analysis.
- Additional chart recommendations.
- Stronger validation of generated SQL.
- Agent evaluation and test coverage.
- Dataset persistence across backend restarts.
- User authentication and multi-user dataset isolation.
- Deployment and production monitoring.

---

## 🎓 Engineering Concepts Demonstrated

This project brings together practical concepts from AI engineering, backend development, and data analytics:

- Large Language Models (LLMs)
- Tool-calling agents
- LangGraph workflow orchestration
- Agent state and tool execution
- Natural-language-to-data-analysis interaction
- Pandas DataFrame operations
- SQL and SQLite
- CSV and Excel ingestion
- Data cleaning and exploratory data analysis
- REST API development
- Frontend/backend separation
- Interactive data visualization
- Environment-variable and API-key management

---

## 👨‍💻 About NEXUS AI

NEXUS AI is an end-to-end AI Data Analyst Agent project built to explore how language models can interact with real datasets through analytical tools.

It brings together a conversational interface, a structured agent workflow, programmatic data analysis, SQL operations, and interactive visual exploration.

The goal is simple:

**Make data analysis more accessible by allowing people to ask questions about their data in natural language — while the system uses real analytical tools to do the work.**

<br/>

<div align="center">

### ⚡ NEXUS AI
**From raw rows to meaningful reasoning.**

*Built with Python · Gemini · LangGraph · Pandas · SQL · FastAPI · Streamlit*

</div>
