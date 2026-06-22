# How to Use Piper for TTS

## Overview
Piper is a free, offline text-to-speech engine. Fast and lightweight.

## Installation

```bash
pip install piper-tts
```

## Voice Selection

### Available Voices
- en_US-lessac-medium (default, good quality)
- en_US-amy-medium (female, warm)
- en_US-danny-medium (male, deep)
- en_US-libritts_r-medium (narration)
- Many more on Hugging Face

### Voice Quality Levels
- low: Fast, lower quality
- medium: Balanced (default)
- high: Slower, better quality

## Usage

### Basic
```python
from piper import PiperVoice

voice = PiperVoice.load("en_US-lessac-medium")
voice.synthesize("Hello world", output_file)
```

### With Options
```python
voice.synthesize(
    text="Hello world",
    output_file=output_file,
    length_scale=1.0,  # Speed (lower = faster)
    noise_scale=0.667,  # Phoneme noise
    noise_w=0.8         # Phoneme width noise
)
```

## Parameters

| Parameter | Range | Default | Effect |
|-----------|-------|---------|--------|
| length_scale | 0.5-2.0 | 1.0 | Speech speed |
| noise_scale | 0.0-1.0 | 0.667 | Voice variation |
| noise_w | 0.0-1.0 | 0.8 | Phoneme variation |

## Quality Tips

### DO
- Use proper punctuation
- Choose appropriate voice for content
- Test different voices

### DON'T
- Expect ElevenLabs quality (it's free)
- Use for very long content (may be slow)
- Expect perfect emotion (limited expressiveness)

## Cost
- Free
- Offline
- No API limits

## Common Issues

### Issue: Voice sounds flat
**Solution**: Try different voice, add punctuation

### Issue: Slow generation
**Solution**: Use smaller model, shorter text chunks

### Issue: Audio quality low
**Solution**: Use medium/high quality setting

## When to Use
- Offline environments
- Budget constraints
- High-volume TTS needs
- Privacy-sensitive content

## Fallback
If Piper is unavailable:
1. Try Google TTS (cloud, cheap)
2. Try ElevenLabs (cloud, premium)
3. Use FFmpeg sine wave (placeholder)
