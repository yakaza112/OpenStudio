# Voice + Music - Compose Music Director

## Your Role
Compose background music for the narration.

## Composition Process

### 1. Mood Planning
Define music mood:
- Supporting narration
- Not distracting
- Appropriate energy

### 2. Structure
Plan music structure:
- Intro (before voice)
- Bed (under voice)
- Outro (after voice)

### 3. Chord Progression
Simple harmony:
- Major keys (positive)
- Minor keys (serious)
- Sparse voicings

### 4. Duration
Match script length:
- Total duration
- Loop points
- Fade in/out

## Tools to Use
```python
# Generate music
musicgen = registry.select("music_generation")
music = musicgen.execute(
    prompt="ambient background music, calm, 3 minutes",
    duration=180
)
```

## Output Format

```markdown
## Music Composition

### Mood
- Character: [adjectives]
- Energy: [level]
- Style: [genre]

### Structure
| Section | Duration | Notes |
|---------|----------|-------|
| Intro | 5s | Music only |
| Bed | 2:50 | Under voice |
| Outro | 5s | Music only |

### Chords
- Key: [key]
- Progression: [chords]
- Character: [description]
```
