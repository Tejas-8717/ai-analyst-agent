# ai-analyst-agent
End-to-end Text-to-SQL AI Analyst Agent built with Python, SQLite, Ollama (local LLM), and Streamlit to query Indian Lok Sabha election data in natural language—paired with a Power BI dashboard powered by a unified semantic layer.

# AI Analyst Agent

AI based data analyst agent which converts English questions into SQL queries
and gives answer with chart. Built using Python, Streamlit and Ollama LLM.

## About the project
User asks question in simple English, like "Which party won most seats?"
Agent understands the question, generates SQL query, runs it on database
and shows answer with chart and SQL query.

## Dataset
Lok Sabha Successful Candidates dataset - 542 rows, 20 columns.
Data includes candidate name, party, state, constituency, votes etc.

## How it works
1. User enters question in Streamlit app
2. Knowledge base gives table and column information to LLM
3. Ollama LLM generates SQL query locally
4. Safety check - only SELECT queries are allowed
5. Query runs on SQLite database
6. Answer, chart and SQL query are shown to user

## Tech stack
- Python
- Streamlit
- SQLite
- Ollama (local LLM)
- Pandas

## How to run
1. Clone the repo
   git clone https://github.com/Tejas-8717/ai-analyst-agent.git
2. Install Ollama from ollama.com and pull model
   ollama pull llama3
3. Install requirements
   pip install -r requirements.txt
4. Run the app
   streamlit run app.py

## Features
- English to SQL conversion using local LLM, no API key needed
- SELECT only safety check, no delete or update allowed
- Answer with chart visualization
- SQL query shown for transparency