# Music Mastering Techniques

## Overview
Mastering is the final step in audio production - preparing the mix for distribution.

## Target Specifications

### By Platform
| Platform | LUFS | True Peak | Format |
|----------|------|-----------|--------|
| Streaming | -14 | -1 | WAV 44.1/16 |
| Broadcast | -24 | -2 | WAV 48/24 |
| Podcast | -16 | -1 | MP3 320 |
| Vinyl | -14 | -2 | WAV 44.1/24 |
| CD | -14 | -1 | WAV 44.1/16 |

## Mastering Chain

### Standard Chain
1. **High-Pass Filter** (30Hz) - Remove rumble
2. **EQ** - Shape tone
3. **Compression** - Control dynamics
4. **Limiting** - Set loudness

### EQ Settings
| Band | Frequency | Gain | Purpose |
|------|-----------|------|---------|
| Low Shelf | 100Hz | +1-2dB | Warmth |
| Cut | 300Hz | -1-2dB | Reduce mud |
| Boost | 3kHz | +1-2dB | Presence |
| High Shelf | 12kHz | +1-2dB | Air |

### Compression Settings
- Ratio: 1.5-2:1
- Attack: 10-30ms
- Release: Auto
- Gain reduction: 1-3dB

### Limiting Settings
- Ceiling: -1 dBTP
- Target: Platform LUFS
- Release: Auto

## Quality Checks

### Technical
- [ ] No clipping
- [ ] LUFS target met
- [ ] True peak below limit
- [ ] Dynamic range adequate

### Creative
- [ ] Tonal balance good
- [ ] Translation verified
- [ ] Matches references
- [ ] No artifacts

## Common Issues

### Issue: Too quiet
**Solution**: Increase input gain before limiter

### Issue: Too loud/compressed
**Solution**: Reduce limiter input, use less compression

### Issue: Harsh high end
**Solution**: EQ cut at harsh frequency, de-ess

### Issue: muddy low end
**Solution**: HPF, cut 200-400Hz, check mono compatibility

## Translation Checks
- Car speakers
- Headphones
- Phone speaker
- Bluetooth speaker
- Club system
