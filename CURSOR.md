# OpenStudio for Cursor

## Quick Start
Open this project in Cursor and ask:
```
Create a 3-minute ambient track for meditation
```

## Project Structure
- `pipeline_defs/` - Pipeline YAML manifests
- `skills/` - Director skills and playbooks
- `tools/` - Python tool implementations
- `lib/` - Core libraries
- `config.yaml` - Global configuration

## How It Works
1. You describe what music you want
2. Agent selects the right pipeline
3. Each stage follows a director skill
4. Tools generate/process audio
5. Quality gates verify output
6. Final delivery with all formats

## Available Pipelines
- `beat-factory` - Custom beats
- `song-producer` - Full songs
- `soundtrack-creator` - Film/game music
- `ambient-builder` - Background atmospheres
- `podcast-music` - Podcast intros/outros
- `remix-engine` - Remix existing tracks
- `voice-music` - Narration + music
- `score-to-picture` - Music for video
- `album-producer` - Full albums
- `stems-separator` - Extract stems
- `master-polish` - Professional mastering

## Style Playbooks
- `lofi-hiphop.md` - Study beats, chill vibes
- `cinematic-orchestral.md` - Film scores, epic music

## Tool Registry
```python
from tools.registry import registry
registry.discover()
print(registry.list_capabilities())
```

## Budget Tracking
```python
from lib.budget import BudgetManager
bm = BudgetManager(total_budget=10.00)
# Track spending as you go
```
