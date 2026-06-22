# How to Use ElevenLabs for TTS

## Overview
ElevenLabs is a premium cloud-based TTS service with natural-sounding voices.

## Voice Selection

### Available Voices
- Rachel - Female, professional
- Drew - Male, conversational
- Clyde - Male, authoritative
- Bella - Female, warm
- Antoni - Male, friendly
- Elli - Female, young
- Josh - Male, deep
- Arnold - Male, bold
- Domi - Female, confident
- Grace - Female, elegant
- Emily - Female, American

### Voice Settings

| Parameter | Range | Default | Effect |
|-----------|-------|---------|--------|
| stability | 0.0-1.0 | 0.5 | Lower = more expressive |
| similarity_boost | 0.0-1.0 | 0.75 | Higher = more like original voice |
| style | 0.0-1.0 | 0.0 | Higher = more styled |
| use_speaker_boost | true/false | true | Enhances speaker similarity |

## Prompt Structure

### Best Practice
```
[Clear text with punctuation]
- Use periods for pauses
- Use commas for short pauses
- Use exclamation for emphasis
- Use question marks for rising intonation
```

### Examples
```
Welcome to our show. Today we're discussing artificial intelligence.

[excited] This is amazing! [pause] Can you believe it?

[whisper] This is a secret. [normal] But don't tell anyone.
```

## SSML Support

### Tags
```xml
<break time="500ms"/> - Pause
<prosody rate="slow">slow speech</prosody>
<prosody pitch="+20%">higher pitch</prosody>
<emphasis level="strong">emphasized</emphasis>
```

## Parameters

| Parameter | Options | Notes |
|-----------|---------|-------|
| model_id | eleven_monolingual_v1, eleven_multilingual_v2 | v2 supports more languages |
| voice_id | See voice list | Or clone your own |
| stability | 0.0-1.0 | Affect expressiveness |
| similarity_boost | 0.0-1.0 | Voice similarity |

## Quality Tips

### DO
- Use proper punctuation
- Add pauses with periods/commas
- Test different voices for your content
- Use SSML for fine control

### DON'T
- Send very long texts (split into chunks)
- Use without punctuation (sounds robotic)
- Expect perfect pronunciation of technical terms

## Cost
- ~$0.01 per 1000 characters
- Free tier: 10,000 characters/month
- Subscription plans available

## Common Issues

### Issue: Voice sounds robotic
**Solution**: Add more punctuation, use SSML pauses

### Issue: Wrong pronunciation
**Solution**: Use phonetic spelling or SSML

### Issue: Too fast/slow
**Solution**: Use SSML prosody rate control

## Fallback
If ElevenLabs is unavailable:
1. Try Google TTS (cheaper, more voices)
2. Try OpenAI TTS (good quality)
3. Use Piper (free, offline)
