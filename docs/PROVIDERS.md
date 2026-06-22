# OpenStudio Provider Guide

## Overview

OpenStudio supports multiple providers for each capability. Providers are ranked using a 7-dimension scoring algorithm.

## Music Generation Providers

### MusicGen (Local, Free)
- **Cost**: $0.00
- **Requires API Key**: No
- **Quality**: Good for instrumental
- **Best For**: Offline, privacy-sensitive
- **Setup**: `pip install audiocraft`

### Suno (Cloud, Paid)
- **Cost**: ~$0.10 per generation
- **Requires API Key**: Yes
- **Quality**: Excellent with vocals
- **Best For**: Full songs, any genre
- **Setup**: Get API key from suno.ai

### Udio (Cloud, Paid)
- **Cost**: ~$0.10 per generation
- **Requires API Key**: Yes
- **Quality**: High quality
- **Best For**: Alternative to Suno
- **Setup**: Get API key from udio.com

## Voice/TTS Providers

### ElevenLabs (Cloud, Paid)
- **Cost**: ~$0.01 per character
- **Requires API Key**: Yes
- **Quality**: Premium, natural
- **Best For**: Professional narration
- **Setup**: Get API key from elevenlabs.io

### Google TTS (Cloud, Paid)
- **Cost**: ~$0.005 per character
- **Requires API Key**: Yes
- **Quality**: Good, many voices
- **Best For**: Multi-language
- **Setup**: Get API key from Google Cloud

### Piper (Local, Free)
- **Cost**: $0.00
- **Requires API Key**: No
- **Quality**: Good
- **Best For**: Offline, fast
- **Setup**: `pip install piper-tts`

## Audio Analysis Providers

### Librosa (Local, Free)
- **Cost**: $0.00
- **Requires API Key**: No
- **Quality**: Excellent
- **Best For**: All analysis tasks
- **Setup**: `pip install librosa`

### Spotify API (Cloud, Free)
- **Cost**: $0.00
- **Requires API Key**: Yes (free tier)
- **Quality**: Good for metadata
- **Best For**: Track analysis, genre
- **Setup**: Register at developer.spotify.com

## Audio Processing Providers

### FFmpeg (Local, Free)
- **Cost**: $0.00
- **Requires API Key**: No
- **Quality**: Industry standard
- **Best For**: All processing tasks
- **Setup**: Install ffmpeg

### Demucs (Local, Free)
- **Cost**: $0.00
- **Requires API Key**: No
- **Quality**: Excellent stem separation
- **Best For**: Vocal isolation, remixes
- **Setup**: `pip install demucs`

## Provider Selection

The registry automatically selects the best provider based on:
1. Available API keys
2. Task requirements
3. Budget constraints
4. Quality needs

Override selection by specifying provider:
```python
tool = registry.select("music_generation", {
    "task": "lo-fi beat",
    "preferred_provider": "musicgen"  # Force local
})
```
