import json
import re
import sqlite3
import urllib.request
from pathlib import Path

import pandas as pd

MODEL = "llama3.2"  # on a slower laptop try "llama3.2"
OLLAMA_URL = "http://localhost:11434/api/chat"
FOLDER = Path(__file__).parent
KNOWLEDGE = (FOLDER / "knowledge_base.md").read_text(encoding="utf-8")


def ask_ai_for_sql(question):
    body = {
        "model": MODEL,
        "stream": False,
        "options": {"temperature": 0, "num_ctx": 8192},
        "messages": [
            {"role": "system", "content": "You are a SQLite analyst. Use this knowledge base:\n"
             + KNOWLEDGE + "\nReturn only one SELECT query. No explanation, no markdown."},
            {"role": "user", "content": question},
        ],
    }
    request = urllib.request.Request(
        OLLAMA_URL, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as response:
        return json.load(response)["message"]["content"]


def clean_sql(text):
    """Remove markdown fences and extra text around the query."""
    fenced = re.search(r"```(?:sql|sqlite)?\s*(.*?)```", text, re.S | re.I)
    if fenced:
        text = fenced.group(1)
    start = re.search(r"\b(select|delete|update|drop|insert|alter|create)\b", text, re.I)
    if start:
        text = text[start.start():]
    return text.split(";")[0].strip()


def is_safe(sql):
    s = sql.strip().lower()
    blocked = r"\b(delete|update|drop|insert|alter|create|attach|pragma)\b"
    return s.startswith("select") and not re.search(blocked, s)


def answer(question):
    try:
        sql = clean_sql(ask_ai_for_sql(question))
    except OSError as error:
        return "", f"Could not get a reply from Ollama. Is it running, and is {MODEL} pulled? ({error})"
    if not is_safe(sql):
        return sql, "Blocked: only SELECT queries are allowed."
    # mode=ro: the database itself refuses any write
    uri = (FOLDER / "election.db").resolve().as_uri() + "?mode=ro"
    try:
        conn = sqlite3.connect(uri, uri=True)
        try:
            return sql, pd.read_sql(sql, conn)
        finally:
            conn.close()
    except Exception as error:
        return sql, f"SQL error: {error}"


if __name__ == "__main__":
    while True:
        question = input("\nAsk (or type exit): ").strip()
        if question.lower() == "exit":
            break
        if question:
            sql, result = answer(question)
            print("\nSQL:", sql)
            print(result)
