# OpenStudio Architecture

## Overview

OpenStudio is an **agent-first** music production system. There is no code orchestrator. Your AI coding assistant IS the orchestrator.

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Request                            │
│            "Make a lo-fi hip hop beat"                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Pipeline Selection                        │
│              (YAML manifest from pipeline_defs/)            │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   Stage Execution                           │
│         (Director skill guides the agent)                   │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │ Research │→ │ Compose  │→ │ Arrange  │→ │   Mix    │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
│                                                             │
│  ┌──────────┐  ┌──────────┐                                │
│  │  Master  │→ │ Deliver  │                                │
│  └──────────┘  └──────────┘                                │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Tool Invocation                          │
│           (Registry selects best provider)                  │
│                                                             │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐      │
│  │ MusicGen│  │  Suno   │  │ ElevenL │  │  FFmpeg │      │
│  │ (local) │  │ (cloud) │  │  (TTS)  │  │ (mix)   │      │
│  └─────────┘  └─────────┘  └─────────┘  └─────────┘      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   Quality Check                             │
│           (Reviewer skill validates)                        │
│                                                             │
│  ✓ Key consistency  ✓ Tempo  ✓ Loudness  ✓ Frequency      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   Checkpoint                                │
│           (Save state, log decisions)                       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  Human Approval                             │
│           (Creative decision points)                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Final Delivery                           │
│              (Audio + Metadata + Report)                    │
└─────────────────────────────────────────────────────────────┘
```

## Core Components

### 1. Pipeline Definitions (`pipeline_defs/`)
YAML files that define:
- Stages to execute
- Tools available at each stage
- Review criteria
- Success gates
- Budget limits

### 2. Director Skills (`skills/`)
Markdown files that teach the agent HOW to:
- Execute each stage
- Use each tool
- Apply style playbooks
- Meet quality criteria

### 3. Tool Registry (`tools/`)
Python classes that:
- Auto-discover available tools
- Score tools across 7 dimensions
- Select best tool for each task
- Execute and return results

### 4. Core Libraries (`lib/`)
Utilities for:
- Music theory (scales, chords, keys)
- MIDI writing
- Budget management
- State checkpointing

### 5. Quality System
Validation at every stage:
- Musical correctness
- Technical quality
- Style compliance
- Budget compliance

## Data Flow

```
User Request
    ↓
Pipeline YAML → Stage Definitions
    ↓
Director Skill → Agent Instructions
    ↓
Tool Registry → Best Provider Selection
    ↓
Tool Execution → Audio/MIDI Output
    ↓
Quality Check → Pass/Fail
    ↓
Checkpoint → State Saved
    ↓
Human Approval → Continue/Revise
    ↓
Next Stage → Repeat
    ↓
Final Delivery → Audio + Metadata + Report
```

## Provider Selection Algorithm

Each tool selection scores across 7 dimensions:

| Dimension | Weight | Description |
|-----------|--------|-------------|
| Task Fit | 30% | Does the tool match the task? |
| Output Quality | 20% | Provider reputation |
| Control Features | 15% | How much control? |
| Reliability | 15% | Is the tool stable? |
| Cost Efficiency | 10% | How cheap? |
| Latency | 5% | How fast? |
| Continuity | 5% | Works with previous outputs? |

## Budget System

```
Estimate → Reserve → Execute → Reconcile → Report
```

Modes:
- `observe`: Track only, no limits
- `warn`: Log overruns
- `cap`: Hard limit, stop if exceeded

## Extension Points

### Adding a Tool
1. Create Python file in `tools/`
2. Inherit from `BaseTool`
3. Implement `execute()` method
4. Registry auto-discovers it

### Adding a Pipeline
1. Create YAML in `pipeline_defs/`
2. Create director skills in `skills/pipelines/`
3. Reference existing tools

### Adding a Playbook
1. Create markdown in `skills/playbooks/`
2. Define tempo, chords, instruments, mix
3. Reference in pipeline manifests
