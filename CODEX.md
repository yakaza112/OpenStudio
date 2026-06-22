# OpenStudio for Codex

## Project Overview
OpenStudio is the world's first open-source, agentic music production system. 12 pipelines, 50+ tools, 500+ agent skills.

## Getting Started
1. Read `AGENT_GUIDE.md` for agent operating instructions
2. Read `PROJECT_CONTEXT.md` for architecture details
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add API keys

## Pipeline Selection
Based on user request, select the appropriate pipeline:

| Request Type | Pipeline |
|--------------|----------|
| Beat/loop | beat-factory |
| Full song | song-producer |
| Film/game music | soundtrack-creator |
| Background music | ambient-builder |
| Podcast music | podcast-music |
| Remix | remix-engine |
| Voice + music | voice-music |
| Video scoring | score-to-picture |
| Album | album-producer |
| Stem extraction | stems-separator |
| Mastering | master-polish |

## Tool Usage
```python
from tools.registry import registry
registry.discover()

# Select best tool
tool = registry.select("music_generation", {
    "task": "description",
    "duration": 60,
    "budget": 0.10
})

# Execute
result = tool.execute(prompt="...", duration=60)
```

## Quality Gates
- Key consistency check
- Tempo verification
- Loudness compliance
- Frequency balance
- Stereo width

## Budget Control
```python
from lib.budget import BudgetManager
bm = BudgetManager(total_budget=5.00)
# Estimate before executing
# Track actual spend
# Generate report
```
