# How to Use Suno for Music Generation

## Overview
Suno is a cloud-based AI music generator that creates full songs with vocals, lyrics, and instrumentation.

## Prompt Structure

### Best Format
```
[Genre] [mood] [instrumentation] [tempo] [production notes]
```

### Examples
```
Lo-fi hip hop beat, mellow Rhodes piano, dusty drums, vinyl crackle, 85 BPM, study music, chill vibes

Cinematic orchestral, epic build, strings and brass, 100 BPM, film trailer, dramatic

Upbeat pop song, female vocals, synth bass, 120 BPM, summer vibes, radio-ready
```

## Parameters

| Parameter | Options | Default | Notes |
|-----------|---------|---------|-------|
| model | v3, v4 | v3 | v4 is newest, v3 is most stable |
| style | instrumental, vocal, custom | auto | instrumental for beats |
| duration | 30-300 seconds | 60 | Longer = more expensive |
| lyrics | text or [instrumental] | [instrumental] | For vocal tracks |

## Quality Tips

### DO
- Reference specific genres ("lo-fi hip hop" not "chill music")
- Include instrumentation ("Rhodes piano, dusty drums")
- Specify tempo ("85 BPM")
- Add production notes ("vinyl crackle, warm mix")
- Use "high quality, professional mix" at end

### DON'T
- Be vague ("make some music")
- Overload with conflicting styles
- Forget tempo specification
- Skip production notes

## Prompt Templates

### Beat/Instrumental
```
[Genre] beat, [instrumentation], [tempo], [mood], [production notes], high quality
```

### Full Song
```
[Genre] song, [vocal style] vocals, [instrumentation], [tempo], [lyrics theme], radio-ready
```

### Soundtrack
```
Cinematic [mood], [instrumentation], [tempo], [use case], professional orchestration
```

## Cost
- ~$0.10 per generation
- Longer tracks cost more
- Instrumental cheaper than vocal

## Common Issues

### Issue: Generated audio is low quality
**Solution**: Add "high quality, professional mix, studio quality" to prompt

### Issue: Wrong genre
**Solution**: Be more specific with genre subgenre ("lo-fi hip hop" not "hip hop")

### Issue: Vocals sound bad
**Solution**: Use instrumental mode or specify "clean vocals, professional singer"

## Fallback
If Suno is unavailable:
1. Try Udio (similar quality)
2. Try MusicGen (local, free)
3. Use FFmpeg placeholder
