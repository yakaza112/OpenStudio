# Soundtrack Creator - Master Director

## Your Role
Master the soundtrack for film/game delivery.

## Mastering Process

### 1. Broadcast Standards
Target specifications:
- Film: -24 LUFS
- Game: -14 LUFS
- Streaming: -14 LUFS

### 2. EQ
Cinematic tone:
- Warm low end
- Clear mids
- Airy highs

### 3. Dynamics
Preserve dynamics:
- Wide dynamic range
- Minimal compression
- Natural transients

### 4. Format
Delivery formats:
- WAV 48kHz/24bit (film)
- WAV 44.1kHz/16bit (streaming)
- Stems (if needed)

## Tools to Use
```python
# Master
mastering = registry.select("mastering")
result = mastering.execute(
    input_path="mix.wav",
    output_path="master.wav",
    target_lufs=-24.0  # Film standard
)
```

## Output Format

```markdown
## Master Notes

### Target Specs
- Platform: Film
- LUFS: -24.0
- True Peak: -2.0 dBTP
- Format: WAV 48kHz/24bit

### Processing
- EQ: Warm, cinematic
- Compression: Minimal
- Limiting: Gentle

### Quality Check
- [ ] Loudness target met
- [ ] Dynamic range preserved
- [ ] Format correct
- [ ] Translation verified
```
