# Music Reference Analyzer

## Purpose
Analyze reference tracks to inform production decisions.

## When to Use
- User provides a reference track
- User says "make something like this"
- User shares a Spotify/YouTube link

## Analysis Process

### Step 1: Extract Information
If audio file provided:
```python
from tools.analyzers.audio_analyzer import AudioAnalyzerTool

analyzer = AudioAnalyzerTool()
analysis = analyzer.execute("reference.wav", analysis_type="full")

# Get: tempo, key, loudness, duration
```

If URL provided:
```python
from tools.analyzers.spotify_analyzer import SpotifyAnalyzerTool

spotify = SpotifyAnalyzerTool()
analysis = spotify.execute(track_url="https://open.spotify.com/track/...")

# Get: tempo, key, energy, danceability, mood
```

### Step 2: Identify Characteristics
- Genre and subgenre
- Tempo (BPM)
- Key and scale
- Mood/emotion
- Instrumentation
- Production style

### Step 3: Create Production Brief
```markdown
## Reference Analysis

### Source
- Track: [name]
- Artist: [name]
- Duration: [length]

### Musical Characteristics
- Genre: [genre]
- Tempo: [BPM]
- Key: [key]
- Mood: [adjectives]

### Production Notes
- Instrumentation: [list]
- Mix character: [description]
- Dynamics: [description]

### What Makes It Work
1. [Element 1]
2. [Element 2]
3. [Element 3]

### How to Differentiate
1. [Change 1]
2. [Change 2]
3. [Change 3]
```

### Step 4: Generate Concepts
Create 2-3 differentiated concepts:
- Keep: What to preserve from reference
- Change: What to make unique
- Add: New elements to bring

## Output Format

```markdown
## Reference Analysis Complete

### Reference Track
- Name: [track]
- Artist: [artist]
- Genre: [genre]

### Analysis
- Tempo: [BPM]
- Key: [key]
- Mood: [mood]
- Energy: [level]

### Production Plan
1. Match tempo and key
2. Use similar instrumentation
3. [Differentiation strategy]

### Concept Directions
1. [Concept 1 - keeping X, changing Y]
2. [Concept 2 - keeping X, adding Z]
3. [Concept 3 - completely new angle]
```
