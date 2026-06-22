# Remix Engine - Separate Director

## Your Role
Separate stems from the source track.

## Separation Process

### 1. Source Analysis
Analyze source:
- Quality assessment
- Genre identification
- Difficulty rating

### 2. Separation Settings
Configure:
- Model selection
- Quality vs speed
- Stem count

### 3. Separation Execution
Run separation:
- Extract stems
- Verify quality
- Check for artifacts

### 4. Post-Processing
Clean up:
- Noise reduction
- Level normalization
- Format conversion

## Tools to Use
```python
# Separate stems
demucs = registry.select("stem_separation")
result = demucs.execute(
    "source.wav",
    output_dir="stems/",
    model="htdemucs"
)
```

## Output Format

```markdown
## Separation Report

### Source
- File: source.wav
- Duration: 3:30
- Quality: Good

### Stems Extracted
| Stem | File | Quality | Bleed |
|------|------|---------|-------|
| Vocals | vocals.wav | Good | Low |
| Drums | drums.wav | Good | Medium |
| Bass | bass.wav | Fair | Low |
| Other | other.wav | Fair | Medium |

### Quality Check
- [ ] All stems extracted
- [ ] Quality acceptable
- [ ] Minimal bleed
```
