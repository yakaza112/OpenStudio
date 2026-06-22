# OpenStudio for Claude Code

## Quick Start
Open this project in Claude Code and say:
```
Make a lo-fi hip hop beat for studying at 85 BPM
```

## How to Use
1. Read `AGENT_GUIDE.md` for operating instructions
2. Read `PROJECT_CONTEXT.md` for architecture
3. Select the right pipeline from `pipeline_defs/`
4. Follow the stage director skills in `skills/`
5. Use tools from `tools/` via the registry

## Key Commands
```python
# Discover available tools
from tools.registry import registry
registry.discover()

# List capabilities
registry.list_capabilities()

# Select best tool for a job
tool = registry.select("music_generation", {"task": "lo-fi beat", "budget": 0.10})

# Generate music
result = tool.execute(prompt="lo-fi hip hop beat", duration=60)
```

## Pipeline Selection
| Request | Pipeline |
|---------|----------|
| "Make a beat" | beat-factory |
| "Create a song" | song-producer |
| "Film soundtrack" | soundtrack-creator |
| "Background music" | ambient-builder |
| "Podcast intro" | podcast-music |
| "Remix this track" | remix-engine |
| "Voice over music" | voice-music |
| "Music for video" | score-to-picture |
| "Full album" | album-producer |
| "Separate stems" | stems-separator |
| "Master this track" | master-polish |

## Style Playbooks
Read before composing:
- `skills/playbooks/lofi-hiphop.md`
- `skills/playbooks/cinematic-orchestral.md`

## Quality Gates
Always run quality checks:
```python
from tools.analyzers.audio_analyzer import AudioAnalyzerTool
analyzer = AudioAnalyzerTool()
report = analyzer.execute("output.wav", analysis_type="full")
```

## Budget Control
```python
from lib.budget import BudgetManager
bm = BudgetManager(total_budget=5.00)
bm.spend(0.10, "suno", "generate")
print(bm.report())
```
