# Agent Mode quick start

Agent Mode is added alongside the original RAG application. Your existing files and saved index are kept.

## Run the original RAG app
```powershell
python app.py
```

## Run Agent Mode
1. Open PowerShell in the project folder.
2. Activate your virtual environment:
```powershell
.\.venv\Scripts\Activate.ps1
```
3. Make sure Ollama is running.
4. Start the agent:
```powershell
python agent_app.py
```

## Agent tools
- `search_notes` searches your existing ASTU lecture index.
- `get_progress` reads saved study scores.
- `save_progress` asks you to confirm before writing a score.
- Conversation context is kept while Agent Mode is running.

The agent reuses `storage`; it does not rebuild the index.
