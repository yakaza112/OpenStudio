# Onboarding Skill

## Purpose
Guide new users from "what can this do?" to "making music" in under 60 seconds.

## First Interaction Protocol

When user asks:
- "What can you do?"
- "How does this work?"
- "Help me make music"
- "I want to create a beat"

### Step 1: Run Discovery
```python
from tools.registry import registry
registry.discover()
summary = registry.provider_menu_summary()
```

### Step 2: Classify Setup
Check what's available:
- API keys configured
- Local tools installed
- GPU available

### Step 3: Present Capabilities
```
YOUR CAPABILITIES

Music Generation:  X/Y configured
TTS:               X/Y configured  
Audio Analysis:    X/Y configured
Mixing/Mastering:  Always available (FFmpeg)

You can produce music now with [available tools].
Quick upgrades available — see below.
```

### Step 4: Offer Starter Prompts
Based on available tools, suggest:
- Simple beat (if music generation available)
- Ambient track (always possible)
- Voice + music (if TTS available)

### Step 5: Guide to First Creation
```
Ready to create? Try:
"Make a lo-fi hip hop beat for studying"

Or tell me what kind of music you want!
```

## Available Tools Presentation

### Group by Capability
```
MUSIC GENERATION (X configured)
- MusicGen (local, free) ✅
- Suno (cloud, $0.10/track)
- Udio (cloud, $0.10/track)

TEXT-TO-SPEECH (X configured)
- ElevenLabs (premium)
- Google TTS (many voices)
- Piper (free, offline) ✅

AUDIO PROCESSING (always available)
- Mixing
- Mastering
- Effects
```

### Show Quick Setup Options
```
QUICK SETUP (1 minute each)

Unlock Music Generation:
- Set SUNO_API_KEY in .env → Cloud quality
- Install audiocraft → Free local generation

Unlock Premium TTS:
- Set ELEVENLABS_API_KEY in .env → Natural voices
```

## Common First Requests

### "Make a beat"
```
Great! What kind of beat?
- Lo-fi hip hop (chill, studying)
- Trap (hard, energetic)
- House (dance, upbeat)
- Boom bap (classic hip hop)

Or describe what you want!
```

### "Make a song"
```
I can help! I'll need:
1. Genre/style
2. Mood/energy
3. Duration
4. Any specific instruments?

Example: "Upbeat pop song, 3 minutes, summer vibes"
```

### "Just show me something"
```
Here's a quick demo:
[Generate simple ambient track]
```
