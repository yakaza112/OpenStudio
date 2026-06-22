"""Music theory tools for OpenStudio"""

import sys
from pathlib import Path
from typing import List, Optional, Tuple

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from tools.base import BaseTool, ToolResult


class ChordGeneratorTool(BaseTool):
    """Generate chord progressions"""
    
    def __init__(self):
        super().__init__()
        self.provider = "theory"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "chord_generation",
            "harmony",
            "progression",
            "music_theory"
        ]
    
    def execute(
        self,
        key: str = "C",
        scale: str = "major",
        progression: Optional[str] = None,
        num_chords: int = 4,
        style: Optional[str] = None,
        **kwargs
    ) -> ToolResult:
        """Generate chord progression
        
        Args:
            key: Root note (C, D, E, etc.)
            scale: Scale type (major, minor, dorian, etc.)
            progression: Roman numeral progression (e.g., "I-V-vi-IV")
            num_chords: Number of chords if no progression specified
            style: Style hint (pop, jazz, lofi, etc.)
        
        Returns:
            ToolResult with chord data
        """
        try:
            from lib.theory import MusicTheory, PROGRESSIONS, NOTES
            
            # Handle both "A" and "Am" formats
            key_clean = key.rstrip('m')
            if key_clean not in NOTES:
                return ToolResult(
                    success=False,
                    data=None,
                    error=f"Invalid key: {key}. Must be one of {NOTES}"
                )
            
            # Use style-based progression if specified
            if style and style.lower() in PROGRESSIONS:
                progression = "-".join(PROGRESSIONS[style.lower()])
            
            if progression:
                # Parse and generate from progression
                chords = MusicTheory.get_progression_chords(key_clean, scale, progression)
            else:
                # Generate diatonic chords
                chords = MusicTheory.get_chords_in_scale(key_clean, scale)[:num_chords]
            
            # Convert to MIDI notes
            from lib.midi import MidiWriter
            
            chord_data = []
            for chord in chords:
                midi_notes = [MusicTheory.note_to_midi(n) for n in chord.notes]
                chord_data.append({
                    "name": str(chord),
                    "root": chord.root,
                    "quality": chord.quality,
                    "notes": chord.notes,
                    "midi_notes": midi_notes
                })
            
            return ToolResult(
                success=True,
                data={
                    "key": key,
                    "scale": scale,
                    "chords": chord_data,
                    "progression": progression or "diatonic",
                },
                cost=0.0,
                metadata={"style": style}
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class MelodyGeneratorTool(BaseTool):
    """Generate melodies based on scale and constraints"""
    
    def __init__(self):
        super().__init__()
        self.provider = "theory"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "melody_generation",
            "lead_lines",
            "musical_phrases"
        ]
    
    def execute(
        self,
        key: str = "C",
        scale: str = "major",
        length: int = 16,
        octave: int = 4,
        pattern: str = "scalar",
        **kwargs
    ) -> ToolResult:
        """Generate a melody
        
        Args:
            key: Root note
            scale: Scale type
            length: Number of notes
            octave: Starting octave
            pattern: "scalar", "arpeggiated", "random"
        
        Returns:
            ToolResult with melody data
        """
        try:
            from lib.theory import Scale, MusicTheory, NOTES
            
            # Handle both "A" and "Am" formats
            key_clean = key.rstrip('m')
            if key_clean not in NOTES:
                return ToolResult(
                    success=False,
                    data=None,
                    error=f"Invalid key: {key}. Must be one of {NOTES}"
                )
            
            scale_obj = Scale.from_root_name(key_clean, scale)
            
            # Generate melody based on pattern
            melody_notes = []
            
            if pattern == "scalar":
                # Scale walk
                for i in range(length):
                    note_idx = i % len(scale_obj.notes)
                    octave_offset = (i // len(scale_obj.notes))
                    note = scale_obj.notes[note_idx]
                    midi = MusicTheory.note_to_midi(f"{note}{octave + octave_offset}")
                    melody_notes.append(midi)
            
            elif pattern == "arpeggiated":
                # Arpeggiate chords
                for i in range(length):
                    note_idx = (i * 2) % len(scale_obj.notes)
                    note = scale_obj.notes[note_idx]
                    midi = MusicTheory.note_to_midi(f"{note}{octave}")
                    melody_notes.append(midi)
            
            elif pattern == "random":
                import random
                for i in range(length):
                    note = random.choice(scale_obj.notes)
                    midi = MusicTheory.note_to_midi(f"{note}{octave}")
                    melody_notes.append(midi)
            
            # Convert to note names
            note_names = [MusicTheory.midi_to_note(m) for m in melody_notes]
            
            return ToolResult(
                success=True,
                data={
                    "key": key,
                    "scale": scale,
                    "pattern": pattern,
                    "midi_notes": melody_notes,
                    "note_names": note_names,
                    "length": length,
                },
                cost=0.0,
                metadata={"octave": octave}
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class ScaleFinderTool(BaseTool):
    """Find compatible scales for a set of notes"""
    
    def __init__(self):
        super().__init__()
        self.provider = "theory"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "scale_detection",
            "key_detection",
            "harmonic_analysis"
        ]
    
    def execute(
        self,
        notes: List[str],
        **kwargs
    ) -> ToolResult:
        """Find scales compatible with given notes
        
        Args:
            notes: List of note names (e.g., ["C", "E", "G"])
        
        Returns:
            ToolResult with compatible scales
        """
        try:
            from lib.theory import MusicTheory, NOTES, SCALES
            
            # Clean notes
            clean_notes = [n.rstrip('0123456789') for n in notes]
            
            compatible_scales = []
            
            for root in NOTES:
                for scale_name in SCALES:
                    scale = MusicTheory.get_scale(root, scale_name)
                    # Check how many input notes are in the scale
                    matches = len(set(clean_notes) & set(scale.notes))
                    if matches >= len(clean_notes) * 0.5:  # At least 50% match
                        compatible_scales.append({
                            "key": root,
                            "scale": scale_name,
                            "matches": matches,
                            "match_percent": matches / len(clean_notes) * 100,
                            "scale_notes": scale.notes
                        })
            
            # Sort by match percentage
            compatible_scales.sort(key=lambda x: x["match_percent"], reverse=True)
            
            return ToolResult(
                success=True,
                data={
                    "input_notes": clean_notes,
                    "compatible_scales": compatible_scales[:10],  # Top 10
                },
                cost=0.0
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
