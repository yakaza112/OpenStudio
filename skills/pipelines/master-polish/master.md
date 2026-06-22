# Master Polish - Master Director

## Your Role
Apply professional mastering to the track.

## Mastering Process

### 1. EQ Adjustments
Shape overall tone:
- High-pass at 30Hz
- Correct imbalances
- Enhance clarity
- Add air if needed

### 2. Compression
Control dynamics:
- Gentle bus compression
- Preserve transients
- Add cohesion

### 3. Limiting
Set final loudness:
- Target LUFS
- True peak limiting
- Preserve dynamics

### 4. Quality Control
Verify master:
- Loudness target
- No distortion
- Good translation

## Tools to Use
```python
# Master
mastering = registry.select("mastering")
result = mastering.execute(
    input_path="mix.wav",
    output_path="master.wav",
    target_lufs=-14.0
)
```

## Output Format

```markdown
## Master Notes

### Processing Chain
1. HPF: 30Hz
2. EQ: +1dB @ 12kHz
3. Compression: 2:1, 10ms
4. Limiting: -14 LUFS

### Result
- Input LUFS: -16.2
- Output LUFS: -14.0
- Dynamic Range: 7.5 dB
- True Peak: -1.1 dBTP

### Quality Check
- [ ] Loudness target met
- [ ] No clipping
- [ ] Transients preserved
- [ ] Translation good
```
