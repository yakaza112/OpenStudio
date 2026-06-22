# Project Context

## What Is OpenStudio?

OpenStudio is the world's first open-source, agentic music production system. It orchestrates 50+ audio tools through AI agents to produce finished music tracks from natural language descriptions.

## Architecture

```
OpenStudio/
├── pipeline_defs/          # YAML pipeline manifests
│   ├── beat-factory.yaml
│   ├── song-producer.yaml
│   ├── soundtrack-creator.yaml
│   ├── podcast-music.yaml
│   ├── ambient-builder.yaml
│   ├── remix-engine.yaml
│   ├── voice-music.yaml
│   ├── jingle-maker.yaml
│   ├── score-to-picture.yaml
│   ├── album-producer.yaml
│   ├── stems-separator.yaml
│   └── master-polish.yaml
├── skills/                 # Markdown director skills
│   ├── core/              # Core skills
│   │   ├── research.md
│   │   ├── compose.md
│   │   ├── arrange.md
│   │   ├── mix.md
│   │   ├── master.md
│   │   └── deliver.md
│   ├── pipelines/         # Pipeline-specific skills
│   ├── playbooks/         # Style playbooks
│   │   ├── lofi-hiphop.md
│   │   ├── cinematic-orchestral.md
│   │   └── ...
│   └── providers/         # Provider-specific skills
├── tools/                  # Python tool implementations
│   ├── __init__.py
│   ├── base.py            # BaseTool class
│   ├── registry.py        # Tool registry
│   ├── generators/        # Music generation tools
│   │   ├── suno.py
│   │   ├── udio.py
│   │   ├── musicgen.py
│   │   └── ...
│   ├── analyzers/         # Audio analysis tools
│   │   ├── librosa_analyzer.py
│   │   ├── key_detector.py
│   │   ├── tempo_detector.py
│   │   └── ...
│   ├── processors/        # Audio processing tools
│   │   ├── demucs.py
│   │   ├── ffmpeg_mixer.py
│   │   ├── mastering.py
│   │   └── ...
│   ├── theory/            # Music theory tools
│   │   ├── chord_generator.py
│   │   ├── scale_finder.py
│   │   ├── midi_writer.py
│   │   └── ...
│   └── delivery/          # Output/delivery tools
│       ├── format_converter.py
│       ├── metadata_writer.py
│       └── quality_reporter.py
├── schemas/                # Data schemas
│   ├── project.json       # Project state schema
│   ├── track.json         # Track metadata schema
│   ├── decision.json      # Decision log schema
│   └── quality.json       # Quality report schema
├── lib/                    # Core libraries
│   ├── audio.py           # Audio utilities
│   ├── midi.py            # MIDI utilities
│   ├── theory.py          # Music theory utilities
│   ├── budget.py          # Budget management
│   └── checkpoint.py      # State checkpointing
├── config.yaml             # Global configuration
├── .env.example           # API key template
├── requirements.txt       # Python dependencies
├── package.json           # Node.js dependencies
├── Makefile               # Build automation
├── AGENT_GUIDE.md         # Agent instructions
├── PROJECT_CONTEXT.md     # This file
├── CLAUDE.md              # Claude Code config
├── CURSOR.md              # Cursor config
├── CODEX.md               # Codex config
└── README.md              # Project overview
```

## Core Concepts

### Pipeline
A complete production workflow from idea to finished track. Defined in YAML, executed by the agent.

### Stage
A step within a pipeline (research, compose, arrange, mix, master, deliver). Each stage has a director skill.

### Director Skill
A markdown file that teaches the agent HOW to execute a stage. Contains instructions, quality criteria, and tool recommendations.

### Tool
A Python class that performs a specific task (generate music, analyze audio, mix tracks). Inherits from BaseTool.

### Registry
Auto-discovers and manages all tools. Provides scored selection across multiple providers.

### Playbook
A style guide that defines musical characteristics for a genre (tempo, chords, instruments, mix).

### Checkpoint
Saved state after each stage. Enables resumption and audit trails.

## Data Flow

```
User Request
    ↓
Pipeline Selection (YAML manifest)
    ↓
Stage Execution (director skill guides agent)
    ↓
Tool Invocation (registry selects best provider)
    ↓
Quality Check (reviewer skill validates)
    ↓
Checkpoint (save state, log decisions)
    ↓
Human Approval (creative decisions)
    ↓
Next Stage (or final delivery)
```

## Quality System

Every output is validated against:
- **Musical correctness**: Key, tempo, harmony
- **Technical quality**: Loudness, frequency balance, stereo width
- **Style compliance**: Matches playbook characteristics
- **Budget compliance**: Within cost limits
- **Format compliance**: Meets target platform specs

## Budget System

- Estimate before execution
- Reserve funds before API calls
- Reconcile after completion
- Configurable modes: observe, warn, cap
- Per-action approval thresholds

## Extension Points

### Adding a Tool
1. Create Python file in `tools/`
2. Inherit from `BaseTool`
3. Implement required methods
4. Registry auto-discovers it

### Adding a Pipeline
1. Create YAML in `pipeline_defs/`
2. Create director skills in `skills/pipelines/`
3. Reference existing tools

### Adding a Playbook
1. Create markdown in `skills/playbooks/`
2. Define tempo, chords, instruments, mix characteristics
3. Reference in pipeline manifests
