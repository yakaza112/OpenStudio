# Style Playbook: Classical / Neoclassical

name: classical
description: Classical and neoclassical music production guide

# Tempo
tempo:
  range: [40, 180]
  target: 80
  bpm_feel: "flexible, expressive"
  rubato: true

# Key
key:
  preferred: ["C", "G", "D", "A", "F", "Bb", "Eb"]
  scale: ["major", "minor", "harmonic_minor", "melodic_minor"]
  mood: "emotional, dramatic, elegant"

# Chord Vocabulary
chords:
  types: ["major", "minor", "diminished", "augmented", "dom7", "maj7", "min7"]
  progressions:
    - ["I", "IV", "V", "I"]
    - ["i", "iv", "V", "i"]
    - ["I", "vi", "IV", "V"]
  voicings: "orchestral spacing, voice leading"

# Instrumentation
instruments:
  strings:
    - "violin I"
    - "violin II"
    - "viola"
    - "cello"
    - "double bass"
  
  woodwinds:
    - "flute"
    - "oboe"
    - "clarinet"
    - "bassoon"
  
  brass:
    - "french horn"
    - "trumpet"
    - "trombone"
  
  percussion:
    - "timpani"
    - "cymbals"
    - "triangle"
    - "harp"
  
  keyboard:
    - "piano"
    - "harpsichord"
    - "organ"

# Rhythm
rhythm:
  swing: 0.0
  groove: "on the beat, flexible"
  quantize: "none (expressive timing)"
  dynamics: "pp to ff, gradual changes"

# Structure
structure:
  forms:
    - "sonata"
    - "rondo"
    - "theme_and_variations"
    - "fugue"
    - "minuet"
  movements: "multi-movement works"

# Mix Characteristics
mix:
  low_end: "warm, resonant"
  mid_range: "orchestral warmth"
  high_end: "brilliant, airy"
  stereo_width: "concert hall"
  reverb: "hall, long decay"
  compression: "minimal, preserve dynamics"

# Mastering
mastering:
  target_lufs: -20.0
  dynamic_range: "very wide (15+ dB)"
  eq_curve: "flat, natural"
  limiter: "none or very gentle"

# Mood
mood:
  - "elegant"
  - "dramatic"
  - "emotional"
  - "timeless"
  - "expressive"
