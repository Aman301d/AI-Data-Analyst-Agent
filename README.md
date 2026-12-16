✦ NEXUS AI — AI Data Analyst Agent
Turn raw data into clear answers, interactive visualizations, and actionable insights.

NEXUS AI is an AI-powered data analysis application that lets users upload CSV or Excel datasets, explore their data visually, and ask questions in natural language. A LangGraph-powered agent uses Pandas and SQLite tools to inspect and analyze the currently active dataset.
Application Screenshots
Add your own screenshots to the screenshots/ folder using the filenames below. These image links will display automatically on GitHub once the files are committed.

Main Dashboard

Dataset Preview

Analytics Studio

AI Analyst

Key Features
- Dataset upload: Import CSV and Excel (.xlsx) files.
- Dataset exploration: Preview records and inspect row counts, columns, data types, and missing values.
- Interactive analytics: Explore categorical comparisons and numerical distributions with Plotly charts.
- Natural-language analysis: Ask questions about the active dataset in a conversational interface.
- Pandas analysis tools: Perform dataset overview, column statistics, grouped analysis, and record searches.
- SQL analysis tools: Use SQLite to run aggregations, grouped analysis, dataset overviews, and searches.
- Tool-using AI agent: Gemini selects appropriate analysis tools through LangChain and LangGraph.
- API backend: FastAPI provides endpoints for dataset upload, dataset information, and AI questions.
- Custom interface: A dark-themed Streamlit workspace branded as NEXUS AI.
Tech Stack
Area	Technologies
Frontend	Streamlit
Backend API	FastAPI, Pydantic
AI model	Google Gemini
Agent orchestration	LangChain, LangGraph
Data analysis	Python, Pandas, NumPy
Database	SQLite
Visualization	Plotly
File formats	CSV, Excel
Architecture
                       User
                         |
                         v
                Streamlit Frontend
                 /             \
        Dataset Upload       Questions
               |                 |
               v                 v
                   FastAPI
                      |
                      v
                LangGraph Agent
                      |
                Gemini + Tools
                      |
             +--------+--------+
             |                 |
             v                 v
        Pandas Tools       SQLite Tools
             |                 |
             +--------+--------+
                      |
                      v
                Active Dataset
Project Structure
AI Data Analyst Agent/
├── backend/
│   ├── agent/
│   │   ├── graph.py
│   │   ├── llm.py
│   │   ├── tools.py
│   │   └── sql_tools.py
│   ├── analysis/
│   │   ├── dataset_manager.py
│   │   ├── data_loader.py
│   │   ├── data_cleaner.py
│   │   ├── analyzer.py
│   │   ├── sql_database.py
│   │   └── sql_analyzer.py
│   └── api/
│       └── main.py
├── frontend/
│   └── app.py
├── data/
│   └── uploads/
├── screenshots/
│   ├── dashboard.png
│   ├── dataset-preview.png
│   ├── analytics-studio.png
│   └── ai-analyst.png
├── tests/
├── .streamlit/
│   └── config.toml
├── .env.example
├── .gitignore
└── README.md
Getting Started
1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL
cd "AI Data Analyst Agent"
2. Create a virtual environment
On Windows PowerShell:
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
3. Install dependencies
Install the packages used by the application:
python -m pip install streamlit fastapi uvicorn pandas numpy openpyxl plotly requests python-multipart python-dotenv langchain langchain-core langchain-google-genai langgraph
If a requirements.txt file is included in the repository, you can instead install from it:
python -m pip install -r requirements.txt
4. Configure the Gemini API key
Create a .env file in the project root:
GOOGLE_API_KEY=your_google_gemini_api_key
Add your own Gemini API key. Never commit the .env file or share your API key publicly.
Run the Application
Run the backend and frontend in two separate terminals from the project root. Activate the virtual environment in both terminals.
Terminal 1 — FastAPI backend
python -m uvicorn backend.api.main:app --reload
FastAPI documentation:

http://127.0.0.1:8000/docs
Terminal 2 — Streamlit frontend
python -m streamlit run frontend/app.py
Open the local address shown in the terminal, usually:

http://localhost:8501
Using NEXUS AI
1. Start the FastAPI backend.
2. Start the Streamlit frontend.
3. Upload a CSV or Excel dataset.
4. Explore the dataset preview and interactive charts.
5. Ask questions about the uploaded data in the AI Analyst chat.
6. Review the analysis and recommendations returned by the agent.
Example Questions
- Give me a complete overview of this dataset.
- Compare the total sales and profit across all products.
- Which region has the highest average sales?
- Find the top five records by a selected numerical column.
- Identify unusual patterns or potential data-quality issues.
- Summarize the most important insights and suggest actionable recommendations.
The available questions depend on the columns and contents of the uploaded dataset.
API Endpoints
Method	Endpoint	Purpose
GET	/	Check that the API is running
GET	/health	Check backend health
GET	/dataset	Retrieve active dataset information
POST	/upload	Upload and activate a CSV or Excel dataset
POST	/ask	Send a natural-language question to the agent
Important Notes
- The backend loads the sample dataset from data/sales.csv when it starts. Make sure this file is present if you want to use the default dataset.
- Uploaded data becomes the active dataset used by the agent's Pandas and SQLite tools.
- The active dataset is stored in backend process memory. Restarting FastAPI resets it to the default dataset; upload your dataset again after a restart.
- Run a single FastAPI worker because the active dataset is maintained in process memory.
- Uploaded files under data/uploads/ are intended to remain local and should not be committed.
Security
- Keep API keys in .env.
- Do not commit .env, credentials, or private datasets.
- Check .gitignore before pushing the repository to GitHub.
Built with Python, Streamlit, FastAPI, LangChain, LangGraph, Google Gemini, Pandas, SQLite, and Plotly.
