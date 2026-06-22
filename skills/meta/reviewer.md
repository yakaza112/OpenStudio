# Reviewer Skill

## Purpose
Self-review quality after each stage execution.

## Review Protocol

### After Each Stage
1. Load review focus from pipeline manifest
2. Check quality criteria
3. Categorize findings
4. Take action based on severity

### Finding Categories

| Category | Action | Max Rounds |
|----------|--------|------------|
| Critical | Must fix before proceeding | 2 |
| Suggestion | Should fix, note and proceed | - |
| Nitpick | Nice-to-have, ignore | - |

### Review Focus by Stage

#### Research
- Genre analysis complete
- References identified
- Target defined

#### Compose
- Chords valid for key
- Melody in scale
- Structure clear

#### Arrange
- All layers present
- Duration target met
- Frequency balance

#### Mix
- No clipping
- Levels balanced
- Stereo image good

#### Master
- LUFS target met
- No distortion
- Translation good

### Review Template
```
REVIEW: [Stage Name]

PASS/FAIL

Findings:
- [Critical/Suggestion/Nitpick]: [description]

Action: [fix/continue/proceed with warnings]
```

### Maximum Review Rounds
- Round 1: Initial review
- Round 2: Fix critical, re-review
- After Round 2: Pass with warnings, move on

### Quality Gates
| Stage | Gate | Target |
|-------|------|--------|
| Research | Has references | 3+ |
| Compose | Key consistent | Yes |
| Mix | No clipping | Yes |
| Master | LUFS target | -14 ±1 |
