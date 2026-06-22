# How to Use MusicGen for Music Generation

## Overview
MusicGen is Meta's open-source music generation model. Runs locally on GPU or CPU.

## Models Available

| Model | Size | Quality | Speed | VRAM |
|-------|------|---------|-------|------|
| musicgen-small | 300M | Good | Fast | 2GB |
| musicgen-medium | 1.5B | Better | Medium | 6GB |
| musicgen-large | 3.3B | Best | Slow | 12GB |

## Prompt Structure

### Best Format
```
[Genre] [mood] [instrumentation] [tempo] [production notes]
```

### Examples
```
Lo-fi hip hop beat, mellow piano, dusty drums, 85 BPM, chill vibes

Ambient electronic, dreamy pads, soft textures, 90 BPM, relaxing

Acoustic folk guitar, fingerpicking, warm, 100 BPM, intimate
```

## Parameters

| Parameter | Options | Default | Notes |
|-----------|---------|---------|-------|
| model | small, medium, large | small | Larger = better quality |
| duration | 1-300 seconds | 30 | Limited by VRAM |
| temperature | 0.0-1.0 | 0.8 | Higher = more creative |
| top_k | 1-200 | 250 | Sampling parameter |
| top_p | 0.0-1.0 | 0.0 | Nucleus sampling |

## Quality Tips

### DO
- Use descriptive prompts ("warm Rhodes piano" not "piano")
- Specify tempo ("85 BPM")
- Add mood ("chill, relaxing")
- Use medium/large model for best quality

### DON'T
- Use very long prompts (keep under 200 chars)
- Expect vocals (MusicGen is instrumental only)
- Use without GPU (CPU is very slow)

## Prompt Templates

### Beat
```
[Genre] beat, [instrumentation], [tempo], [mood]
```

### Ambient
```
Ambient [mood], [textures], [tempo], [atmosphere]
```

### Soundtrack
```
Cinematic [mood], [orchestration], [tempo], [use case]
```

## Cost
- Free (local generation)
- Requires GPU for reasonable speed
- CPU possible but very slow (10-60x slower)

## Hardware Requirements

### Minimum (musicgen-small)
- GPU: 2GB VRAM
- RAM: 8GB
- Speed: ~5 seconds per 30s clip

### Recommended (musicgen-medium)
- GPU: 6GB VRAM
- RAM: 16GB
- Speed: ~15 seconds per 30s clip

### Best (musicgen-large)
- GPU: 12GB VRAM
- RAM: 32GB
- Speed: ~30 seconds per 30s clip

## Installation

```bash
# Install audiocraft
pip install audiocraft

# Or with CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install audiocraft
```

## Common Issues

### Issue: CUDA out of memory
**Solution**: Use smaller model or reduce duration

### Issue: Very slow generation
**Solution**: Use GPU instead of CPU, or use smaller model

### Issue: Low quality output
**Solution**: Use larger model, add more descriptive prompt

## Fallback
If MusicGen is unavailable:
1. Try Suno/Udio (cloud, paid)
2. Try Riffusion (alternative local)
3. Use FFmpeg placeholder
