# OpenStudio

**The world's first open-source, agentic music production system.**

12 pipelines, 50+ tools, 500+ agent skills. Turn your AI coding assistant into a full music production studio.

[Quick Start](#quick-start) | [Pipelines](#pipelines) | [How It Works](#how-it-works) | [Agent Guide](AGENT_GUIDE.md)

---

**OpenStudio** takes a complex creative domain — music production — with 50+ specialized tools and orchestrates them through an AI agent with quality gates. Describe what you want in plain language — your agent handles research, composition, arrangement, mixing, mastering, and distribution.

**Important distinction:** OpenStudio doesn't just generate a clip from a prompt. It runs a complete production pipeline: the agent researches musical trends, writes chord progressions, generates melody lines, creates arrangements, mixes with proper levels, masters to streaming standards, and outputs a finished track. That is not the usual "generate 30 seconds and call it music" trick.

---

## Quick Start

### Prerequisites

- **Python 3.10+** — [python.org](https://www.python.org/downloads/)
- **FFmpeg** — `brew install ffmpeg` / `sudo apt install ffmpeg` / [ffmpeg.org](https://ffmpeg.org/download.html)
- **Node.js 18+** — [nodejs.org](https://nodejs.org/)
- **An AI coding assistant** — Claude Code, Cursor, Copilot, Windsurf, or Codex

### Install & Run

```bash
git clone https://github.com/your-username/OpenStudio.git
cd OpenStudio
make setup
```

Open the project in your AI coding assistant and tell it what you want:

```
"Make a 3-minute lo-fi hip hop track for studying. Mellow piano, vinyl crackle, 85 BPM, no vocals."
```

Or:

```
"Create a cinematic orchestral soundtrack for a sci-fi trailer. Epic build, 2 minutes."
```

That's it. The agent researches your genre, generates chords and melodies, creates arrangements, mixes and masters to professional standards, and delivers a finished track.

> **No `make`?** Run manually: `pip install -r requirements.txt && npm install`

### Add API Keys (optional — more keys = more tools)

```bash
# .env — every key is optional, add what you have

# Music generation:
SUNO_API_KEY=your-key           # Full songs with vocals/lyrics, any genre
UDIO_API_KEY=your-key           # High-quality music generation

# Voice & vocals:
ELEVENLABS_API_KEY=your-key     # Premium TTS, voice cloning
GOOGLE_API_KEY=your-key         # Google TTS (700+ voices)

# Audio analysis:
SPOTIFY_API_KEY=your-key        # Trend analysis, reference tracks

# Free local tools (no keys needed):
# - MusicGen (Meta) — local music generation
# - Demucs — stem separation
# - Librosa — audio analysis
# - FFmpeg — encoding, mixing
```

---

## What You Get With Zero API Keys

You don't need paid API keys to make real music. Out of the box, `make setup` gives you:

| Capability | Free Tool | What It Does |
|---|---|---|
| **Music Generation** | MusicGen (Meta) | Local AI music generation |
| **Audio Analysis** | Librosa | Tempo, key, mood detection |
| **Stem Separation** | Demucs | Split tracks into components |
| **Mixing** | FFmpeg | Multi-track mixing, effects |
| **Mastering** | FFmpeg + SoX | Loudness, EQ, compression |
| **MIDI** | music21 | Music theory, notation |
| **Synthesis** |FluidSynth | MIDI to audio rendering |

---

## Try These Prompts

Copy any of these into your AI coding assistant after setup. Each one runs a full production pipeline.

### Zero keys needed

> "Make a 3-minute lo-fi hip hop track for studying at 85 BPM with piano and vinyl crackle"

> "Create a 2-minute ambient soundscape for meditation with nature sounds and soft pads"

> "Generate a catchy jingle for a tech startup called 'NexGen' — upbeat, modern, 30 seconds"

### With music generation provider (~$0.15-$1.00)

> "Make a full pop song about summer love with female vocals, 3:30, chorus-verse structure"

> "Create a cinematic orchestral piece for a fantasy game trailer, 2 minutes, epic build"

> "Produce a jazz-funk fusion track with saxophone solo, 4 minutes, 110 BPM"

### Full setup (~$1-$5)

> "Create a complete EP of 5 ambient tracks, each 4-5 minutes, with consistent mood and key"

> "Produce a podcast intro package: 3 variations of a 15-second jingle + 30-second bed music"

> "Make a full song with lyrics about climate change, folk-rock style, 4 minutes"

---

## Pipelines

Each pipeline is a complete production workflow, from idea to finished track.

| Pipeline | What It Produces | Best For |
|---|---|---|
| **Beat Factory** | Custom beats from description | Producers, content creators |
| **Song Producer** | Full song with vocals/lyrics | Musicians, indie artists |
| **Soundtrack Creator** | Film/game soundtracks | Filmmakers, game devs |
| **Podcast Music** | Intros, outros, beds | Podcasters |
| **Ambient Builder** | Background atmospheres | Meditation apps, games |
| **Remix Engine** | Reimagine existing tracks | DJs, producers |
| **Voice + Music** | Narration over scored music | Audiobooks, ads |
| **Jingle Maker** | Short catchy brand music | Marketing |
| **Score to Picture** | Music synced to video timeline | Video editors |
| **Album Producer** | Full EP/album with consistency | Artists |
| **Stems Separator** | Split tracks into components | Producers |
| **Master Polish** | Professional mastering | Everyone |

Every pipeline follows the same structured flow:

```
research -> proposal -> compose -> arrange -> mix -> master -> deliver
```

Each stage has a dedicated **director skill** — a markdown instruction file that teaches the agent exactly how to execute that stage. The agent reads the skill, uses the tools, self-reviews, checkpoints state, and asks for human approval at creative decision points.

> **Musical research is a first-class stage.** Before writing a single note, the agent searches Spotify charts, YouTube trending, music theory databases, and genre conventions. It gathers data on tempo ranges, chord progressions, instrumentation, and production trends — then structures a research brief. Your music is grounded in real musical knowledge, not random notes.

---

## How It Works

OpenStudio uses an **agent-first architecture**. There is no code orchestrator. Your AI coding assistant IS the orchestrator.

```
You: "Make a lo-fi hip hop track for studying"
 |
 v
Agent reads pipeline manifest (YAML) — stages, tools, review criteria, success gates
 |
 v
Agent reads stage director skill (Markdown) — HOW to execute each stage
 |
 v
Agent calls Python tools — scored provider selection ranks every tool across 7 dimensions
 |
 v
Agent self-reviews using reviewer skill — schema validation, playbook compliance, quality checks
 |
 v
Agent checkpoints state (JSON) — resumable, with decision log and cost snapshot
 |
 v
Agent presents for your approval — you stay in control at every creative decision
 |
 v
Composition (MIDI + audio generation) — chord progressions, melodies, arrangement
 |
 v
Mixing (multi-track) — levels, panning, EQ, compression, effects
 |
 v
Mastering (final polish) — loudness normalization, stereo enhancement, limiting
 |
 v
Delivery — format conversion, metadata, quality report
```

---

## Style System

Style playbooks define the musical language for your productions:

| Playbook | Best For |
|---|---|
| **Lo-Fi / Chill** | Study beats, background music |
| **Cinematic Orchestral** | Film scores, trailers, epic content |
| **Pop / Electronic** | Radio-friendly, streaming-optimized |
| **Jazz / Fusion** | Sophisticated, improvisation-heavy |
| **Rock / Metal** | High energy, guitar-driven |
| **Ambient / Experimental** | Textural, atmospheric |
| **Hip Hop / Rap** | Beat-driven, vocal-focused |
| **Classical / Neoclassical** | Traditional instruments, formal structure |

Playbooks control tempo ranges, chord vocabulary, instrumentation palettes, mix characteristics, and mastering targets. The agent reads the playbook and applies it consistently across all generated audio.

---

## Platform Output Profiles

Built-in render profiles for every major platform:

| Profile | Format | Loudness | Notes |
|---|---|---|---|
| **Streaming** | WAV 44.1kHz/16bit | -14 LUFS | Spotify, Apple Music, etc. |
| **Broadcast** | WAV 48kHz/24bit | -24 LUFS | TV, film, radio |
| **Podcast** | MP3 320kbps | -16 LUFS | Podcast platforms |
| **Social Media** | MP3 192kbps | -14 LUFS | Instagram, TikTok |
| **Lossless** | FLAC | -14 LUFS | Audiophile delivery |
| **MIDI Only** | MIDI | N/A | For DAW production |

---

## Production Governance

OpenStudio treats music production like real engineering — with quality gates, audit trails, and enforcement at every stage.

### Quality Gates

- **Key consistency** — all parts must be in compatible keys (no clashing notes)
- **Tempo consistency** — all parts must align to the target BPM
- **Frequency balance** — no frequency buildup, proper separation
- **Loudness compliance** — meets platform-specific LUFS targets
- **Dynamic range** — maintains musical dynamics, not over-compressed
- **Stereo width** — proper stereo image, no phase issues

### Scored Provider Selection

Every tool selection (music generation, TTS, effects) runs through a 7-dimension scoring engine: task fit (30%), output quality (20%), control features (15%), reliability (15%), cost efficiency (10%), latency (5%), continuity (5%). The winning provider and its score are logged in the decision trail with all alternatives considered.

### Decision Audit Trail

Every major creative and technical choice — provider selection, style/playbook choice, key/BPM, effects chain, any fallback or downgrade — is logged with alternatives considered, confidence scores, and reasoning.

### Budget Controls

- **Estimate** before execution — see what it will cost
- **Reserve** budget — lock funds before the call
- **Reconcile** after — record actual spend
- **Configurable modes** — `observe` (track only), `warn` (log overruns), `cap` (hard limit)
- **Per-action approval** — pause for confirmation above a threshold

No surprise bills. The agent tells you what it will cost before it spends.

---

## Agent Compatibility

OpenStudio works with any AI coding assistant that can read files and execute Python. Dedicated instruction files are included for:

| Platform | Config File |
|---|---|
| **Claude Code** | `CLAUDE.md` |
| **Cursor** | `CURSOR.md` + `.cursor/rules/` |
| **GitHub Copilot** | `COPILOT.md` + `.github/copilot-instructions.md` |
| **Codex** | `CODEX.md` |
| **Windsurf** | `.windsurfrules` |

All platform files point to the shared `AGENT_GUIDE.md` (operating guide and agent contract) and `PROJECT_CONTEXT.md` (architecture reference).

---

## Contributing

OpenStudio is built to be extended. The two most common contributions:

### Adding a New Tool

1. Create a Python file in the appropriate `tools/` subdirectory
2. Inherit from `BaseTool` and implement the tool contract
3. The registry auto-discovers it — no manual registration needed
4. Add a skill file if the tool needs usage guidance

### Adding a New Pipeline

1. Create a YAML manifest in `pipeline_defs/`
2. Create stage director skills in `skills/pipelines/<your-pipeline>/`
3. Reference existing tools — or add new ones if needed

See `docs/ARCHITECTURE.md` for the full technical reference.

---

## License

MIT License

---

**OpenStudio** — Production-grade music with real quality enforcement, orchestrated by your AI assistant.
