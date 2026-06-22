# Style Playbook: Jazz / Fusion

name: jazz-fusion
description: Jazz and fusion music production guide

# Tempo
tempo:
  range: [80, 160]
  target: 120
  bpm_feel: "swing, behind beat"

# Key
key:
  preferred: ["Bb", "Eb", "Ab", "F", "C"]
  scale: ["major", "dorian", "mixolydian", "blues", "whole_tone"]
  mood: "sophisticated, smooth, complex"

# Chord Vocabulary
chords:
  types: ["major7", "minor7", "dom7", "dim7", "half_dim", "alt", "minMaj7"]
  progressions:
    - ["Dm7", "G7", "Cmaj7"]
    - ["Ebmaj7", "Abmaj7", "Dm7", "G7"]
    - ["Cm7", "F7", "Bbmaj7", "Ebmaj7"]
  voicings: "rootless, spread, shell voicings"
  extensions: ["9th", "11th", "13th", "b9", "#11", "b13"]

# Instrumentation
instruments:
  rhythm:
    - "drums (brushes)"
    - "drums (sticks)"
    - "upright bass"
    - "electric bass"
    - "piano"
    - "rhodes"
    - "wurlitzer"
  
  lead:
    - "saxophone (alto/tenor)"
    - "trumpet"
    - "guitar (clean)"
    - "vibraphone"
  
  texture:
    - "strings"
    - "flute"
    - "clarinet"

# Rhythm
rhythm:
  swing: 0.67
  groove: "swing feel"
  quantize: "85% (not perfectly on grid)"
  hi_hats: "varied, swung"

# Structure
structure:
  sections:
    - "head (melody statement)"
    - "solos (improvisation)"
    - "trading (call and response)"
    - "head out (melody repeat)"
  dynamics: "subtle, nuanced"

# Mix Characteristics
mix:
  low_end: "warm, round"
  mid_range: "presence, clarity"
  high_end: "smooth, not harsh"
  stereo_width: "natural, spacious"
  reverb: "room, natural"
  compression: "minimal, transparent"

# Mastering
mastering:
  target_lufs: -16.0
  dynamic_range: "wide (10+ dB)"
  eq_curve: "flat, natural"
  limiter: "gentle"

# Mood
mood:
  - "sophisticated"
  - "smooth"
  - "complex"
  - "relaxed"
  - "expressive"
