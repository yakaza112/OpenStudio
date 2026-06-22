# Ambient Builder - Generate Director

## Your Role
Generate the ambient audio layers.

## Generation Process

### 1. Pad Generation
Create pad textures:
- Chord washes
- Slow attack
- Long sustain
- Gentle release

### 2. Drone Generation
Create sustained tones:
- Root note drones
- Harmonic layers
- Sub-bass foundation

### 3. Texture Generation
Create detail elements:
- Granular textures
- Noise layers
- Nature sounds (if applicable)

### 4. Layer Assembly
Combine elements:
- Individual layer files
- Appropriate levels
- Frequency balance

## Tools to Use
```python
# Generate pads
musicgen = registry.select("music_generation")
pad = musicgen.execute(
    prompt="ambient pad, warm, C major, 60 seconds",
    duration=60
)

# Generate noise texture
noise = registry.select("noise_generation")
texture = noise.execute(
    output_path="texture.wav",
    noise_type="pink",
    duration=60,
    amplitude=0.1
)
```

## Output Format

```markdown
## Generation Notes

### Layers Generated
| Layer | File | Duration | Source |
|-------|------|----------|--------|
| Pad 1 | pad1.wav | 60s | MusicGen |
| Pad 2 | pad2.wav | 60s | MusicGen |
| Drone | drone.wav | 60s | Synth |
| Texture | texture.wav | 60s | Noise |

### Levels
| Layer | Level | Pan |
|-------|-------|-----|
| Pad 1 | 0dB | L30 |
| Pad 2 | -3dB | R30 |
| Drone | -6dB | C |
| Texture | -12dB | Wide |
```
