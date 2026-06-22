# OpenStudio Complete Documentation

## Table of Contents
1. [Overview](#overview)
2. [Audio Generation Flow](#audio-generation-flow)
3. [Supported AI Models](#supported-ai-models)
4. [Edge Cases](#edge-cases)
5. [Architecture](#architecture)
6. [Current State](#current-state)

---

## Overview

OpenStudio is the world's first open-source, agentic music production system. It orchestrates 35+ tools across 12 pipelines to produce finished music tracks from natural language descriptions.

---

## Audio Generation Flow

### High-Level Flow

```
User Request: "Make a lo-fi hip hop beat"
        │
        ▼
┌─────────────────────────────────────────┐
│  1. PIPELINE SELECTION                  │
│  Agent reads pipeline_defs/*.yaml       │
│  Selects: beat-factory.yaml            │
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│  2. RESEARCH STAGE                      │
│  - Analyze genre conventions            │
│  - Find reference tracks                │
│  - Define tempo, key, mood              │
│  Director skill: research.md            │
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│  3. COMPOSE STAGE                       │
│  - Generate chord progression           │
│  - Create melody                        │
│  - Define structure                     │
│  Tools: chord_generator, melody_generator│
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│  4. ARRANGE STAGE                       │
│  - Create drum patterns                 │
│  - Layer instruments                    │
│  - Build full arrangement               │
│  Tools: musicgen, midi_writer           │
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│  5. MIX STAGE                           │
│  - Balance levels                       │
│  - Apply EQ and effects                 │
│  - Create stereo image                  │
│  Tools: mixer, effects                  │
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│  6. MASTER STAGE                        │
│  - Final loudness normalization         │
│  - Dynamic range control                │
│  - Format conversion                    │
│  Tools: mastering, format_converter     │
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│  7. DELIVER                             │
│  - Generate WAV, MP3, FLAC              │
│  - Add metadata                         │
│  - Create quality report                │
│  Output: output/[track_name]/           │
└─────────────────────────────────────────┘
```

### Detailed Stage Breakdown

#### Stage 1: Pipeline Selection
```python
# Agent reads YAML manifest
pipeline = load("pipeline_defs/beat-factory.yaml")

# YAML defines:
stages:
  - id: research
    tools: [librosa_analyzer, musicgen]
    director_skill: skills/pipelines/beat-factory/research.md
    success_gates: [has_genre_analysis, has_tempo_range]
```

#### Stage 2: Research
```python
# Agent follows director skill instructions
# 1. Identify genre (lo-fi hip hop)
# 2. Determine tempo (70-90 BPM)
# 3. Choose key (Am, Cm, Dm)
# 4. Find references
# Output: research_brief.md
```

#### Stage 3: Compose
```python
# Agent uses theory tools
chord_tool = registry.select("chord_generation")
chords = chord_tool.execute(key="Am", progression="i-iv-v-i")

melody_tool = registry.select("melody_generation")
melody = melody_tool.execute(key="Am", scale="minor", length=16)

# Output: composition.md
```

#### Stage 4: Arrange
```python
# Agent generates audio layers
musicgen = registry.select("music_generation")
drums = musicgen.execute(prompt="lo-fi drums, 85 BPM", duration=30)
bass = musicgen.execute(prompt="warm bass line", duration=30)
piano = musicgen.execute(prompt="mellow Rhodes piano chords", duration=30)

# Output: individual audio files
```

#### Stage 5: Mix
```python
# Agent balances all elements
mixer = registry.select("audio_mixing")
result = mixer.execute(
    tracks=[
        {"path": "drums.wav", "volume": 1.0, "pan": 0},
        {"path": "bass.wav", "volume": 0.8, "pan": 0},
        {"path": "piano.wav", "volume": 0.7, "pan": 0.3},
    ],
    output_path="mix.wav",
    target_lufs=-14.0
)
```

#### Stage 6: Master
```python
# Agent applies final processing
mastering = registry.select("mastering")
result = mastering.execute(
    input_path="mix.wav",
    output_path="master.wav",
    target_lufs=-14.0
)
```

#### Stage 7: Deliver
```python
# Agent generates all formats
converter = registry.select("format_conversion")
converter.execute(input="master.wav", output="track.wav", format="wav")
converter.execute(input="master.wav", output="track.mp3", format="mp3")

# Agent writes metadata
metadata = registry.select("metadata_writing")
metadata.execute(audio_path="track.wav", metadata={"title": "Lo-Fi Beat", "bpm": 85})

# Agent generates quality report
reporter = registry.select("quality_reporting")
reporter.execute(audio_path="track.wav", output_path="quality_report.json")
```

---

## Supported AI Models

### Music Generation

| Provider | Model | Type | Cost | Quality | Notes |
|----------|-------|------|------|---------|-------|
| **MusicGen** | facebook/musicgen-small | Local | Free | Good | Requires GPU, 300M params |
| **MusicGen** | facebook/musicgen-medium | Local | Free | Better | Requires GPU, 1.5B params |
| **MusicGen** | facebook/musicgen-large | Local | Free | Best | Requires GPU, 3.3B params |
| **Suno** | v3/v4 | Cloud | ~$0.10 | Excellent | Full songs with vocals |
| **Udio** | v1/v2 | Cloud | ~$0.10 | Excellent | Alternative to Suno |

### Text-to-Speech

| Provider | Model | Type | Cost | Quality | Notes |
|----------|-------|------|------|---------|-------|
| **ElevenLabs** | Various voices | Cloud | ~$0.01/1K chars | Premium | Most natural |
| **Google TTS** | WaveNet/Neural2 | Cloud | ~$0.004/1K chars | Good | 700+ voices |
| **Piper** | Various | Local | Free | Good | Offline, fast |

### Audio Analysis

| Provider | Model | Type | Cost | Capabilities |
|----------|-------|------|------|--------------|
| **Librosa** | - | Local | Free | Tempo, key, loudness, mood |
| **FFmpeg** | ebur128 | Local | Free | Loudness measurement |
| **Spotify API** | Audio Features | Cloud | Free tier | Track analysis |

### Stem Separation

| Provider | Model | Type | Cost | Quality | Notes |
|----------|-------|------|------|---------|-------|
| **Demucs** | htdemucs | Local | Free | Excellent | Meta's latest |
| **Demucs** | mdx_extra | Local | Free | Good | Alternative |
| **Spleeter** | 2stem/4stem | Local | Free | Good | Deezer's model |

### Audio Processing

| Provider | Tool | Type | Capabilities |
|----------|------|------|--------------|
| **FFmpeg** | Various filters | Local | Mixing, effects, encoding |
| **SoX** | Various | Local | Effects, synthesis |
| **Rubberband** | Time/pitch | Local | Time stretching, pitch shifting |

---

## Edge Cases

### 1. Missing Dependencies

**Issue**: Required Python package not installed
```python
# Error: ModuleNotFoundError: No module named 'audiocraft'
```

**Solution**: Tool falls back to alternative
```python
# MusicGenTool._ffmpeg_fallback() generates placeholder tone
# Or user installs: pip install audiocraft
```

### 2. Missing API Keys

**Issue**: Cloud provider API key not set
```python
# Error: SUNO_API_KEY not set
```

**Solution**: Tool returns error, registry selects alternative
```python
# Falls back to local MusicGen (if installed)
# Or returns clear error message
```

### 3. GPU Not Available

**Issue**: CUDA not available for local models
```python
# Error: CUDA not available
```

**Solution**: CPU fallback
```python
# Uses CPU (slower but works)
# Or falls back to cloud provider
```

### 4. Audio File Issues

**Issue**: Corrupt or unsupported audio file
```python
# Error: Invalid audio file
```

**Solution**: Validation before processing
```python
# ffprobe validates file before processing
# Clear error message with file details
```

### 5. Budget Exceeded

**Issue**: API costs exceed budget
```python
# Error: Budget exceeded
```

**Solution**: Budget system prevents overruns
```python
# Can_afford() check before API calls
# User approval required above threshold
```

### 6. Quality Gate Failure

**Issue**: Output doesn't meet quality standards
```python
# Error: Loudness target not met
```

**Solution**: Automatic retry or user notification
```python
# Quality checks after each stage
# Agent can retry with different settings
# Or ask user for guidance
```

### 7. Memory Issues

**Issue**: Large audio files cause memory errors
```python
# Error: Out of memory
```

**Solution**: Chunked processing
```python
# Process audio in chunks
# Stream processing for large files
```

### 8. Network Failures

**Issue**: API call fails due to network
```python
# Error: Connection timeout
```

**Solution**: Retry logic with fallback
```python
# Retry 3 times
# Fall back to local tool
# Or queue for later
```

---

## Architecture

### Directory Structure
```
OpenStudio/
├── pipeline_defs/          # YAML pipeline manifests
├── skills/                 # Markdown director skills
│   ├── core/              # Core skills
│   ├── pipelines/         # Pipeline-specific skills
│   └── playbooks/         # Style playbooks
├── tools/                  # Python tool implementations
│   ├── generators/        # Music/TTS generation
│   ├── analyzers/         # Audio analysis
│   ├── processors/        # Audio processing
│   ├── theory/            # Music theory
│   └── delivery/          # Output/delivery
├── lib/                    # Core libraries
├── schemas/                # Data schemas
├── docs/                   # Documentation
├── tests/                  # Integration tests
├── config.yaml            # Global configuration
├── AGENT_GUIDE.md         # Agent instructions
├── PROJECT_CONTEXT.md     # Architecture reference
└── README.md              # Project overview
```

### Key Components

1. **Pipeline Definitions** (YAML)
   - Define stages, tools, gates
   - Agent reads and follows

2. **Director Skills** (Markdown)
   - Teach agent HOW to execute
   - Quality criteria, examples

3. **Tool Registry** (Python)
   - Auto-discover tools
   - Score and select best provider

4. **Core Libraries** (Python)
   - Music theory
   - Budget management
   - State checkpointing

---

## Current State (v0.1.2)

### Files: 174

### Tools: 35
- Generators: 5 (MusicGen, Suno, Udio, ElevenLabs, Google TTS)
- Analyzers: 6 (Audio, Key, Tempo, Spotify, Loudness, Waveform)
- Processors: 8 (Demucs, Mixer, Mastering, Effects, Pitch, Time, Vocal, Advanced Mixing)
- Theory: 3 (Chords, Melody, Scales)
- Delivery: 4 (Format, Metadata, Quality, DAW Export)
- Synthesis: 3 (Synth, Noise, Sample Chop)

### Capabilities: 120

### Pipelines: 12
- beat-factory, song-producer, soundtrack-creator, ambient-builder
- podcast-music, remix-engine, voice-music, score-to-picture
- album-producer, stems-separator, master-polish, jingle-maker

### Skills: 87
- 70 pipeline-specific
- 11 style playbooks
- 6 core skills

### Playbooks: 11
- lofi-hiphop, cinematic-orchestral, pop-electronic, hip-hop, ambient
- rock-metal, jazz-fusion, classical, rnb-soul, country-folk, reggae-dancehall

---

## API Key Setup

```bash
# .env file
SUNO_API_KEY=your-suno-key          # Music generation
UDIO_API_KEY=your-udio-key          # Music generation
ELEVENLABS_API_KEY=your-key         # Premium TTS
GOOGLE_API_KEY=your-google-key      # Google TTS
SPOTIFY_CLIENT_ID=your-id           # Track analysis
SPOTIFY_CLIENT_SECRET=your-secret   # Track analysis
```

---

## Usage Examples

### Basic Beat
```bash
python cli.py demo --prompt "lo-fi hip hop beat for studying"
```

### With API Keys
```bash
# Add keys to .env
python cli.py demo --prompt "cinematic orchestral soundtrack"
```

### Full Pipeline
```python
from tools.registry import registry
registry.discover()

# Select and execute
tool = registry.select("music_generation", {"task": "beat"})
result = tool.execute(prompt="lo-fi beat", duration=60)
```
