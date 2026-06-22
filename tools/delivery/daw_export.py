"""DAW integration tools"""

import os
import json
from typing import Optional, Dict, List
from ..base import BaseTool, ToolResult


class MidiExportTool(BaseTool):
    """Export MIDI files for DAW import"""
    
    def __init__(self):
        super().__init__()
        self.provider = "internal"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "midi_export",
            "daw_integration",
            "project_export",
            "midi_file"
        ]
    
    def execute(
        self,
        tracks: List[Dict],
        output_path: str,
        tempo: float = 120.0,
        **kwargs
    ) -> ToolResult:
        """Export multiple tracks to MIDI"""
        try:
            import sys
            sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
            from lib.midi import MidiWriter
            
            writer = MidiWriter(tempo=tempo, tracks=len(tracks))
            
            for i, track in enumerate(tracks):
                track_name = track.get("name", f"Track {i+1}")
                writer.add_track_name(i, track_name)
                
                # Add notes
                notes = track.get("notes", [])
                for note in notes:
                    pitch = note.get("pitch", 60)
                    start = note.get("start", 0)
                    duration = note.get("duration", 1)
                    velocity = note.get("velocity", 80)
                    
                    writer.midi.addNote(
                        track=i,
                        channel=0,
                        pitch=pitch,
                        time=start,
                        duration=duration,
                        volume=velocity
                    )
            
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            writer.write(output_path)
            
            return ToolResult(
                success=True,
                data={
                    "path": output_path,
                    "num_tracks": len(tracks),
                    "tempo": tempo
                },
                cost=0.0
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class ProjectFileTool(BaseTool):
    """Generate DAW project files"""
    
    def __init__(self):
        super().__init__()
        self.provider = "internal"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "project_file",
            "daw_project",
            "session_file",
            "ableton_export",
            "fl_studio_export"
        ]
    
    def execute(
        self,
        project_data: Dict,
        output_path: str,
        daw: str = "generic",
        **kwargs
    ) -> ToolResult:
        """Generate DAW project file"""
        try:
            # Generate project metadata
            project = {
                "name": project_data.get("name", "Untitled"),
                "tempo": project_data.get("tempo", 120),
                "key": project_data.get("key", "C"),
                "tracks": project_data.get("tracks", []),
                "markers": project_data.get("markers", []),
                "daw": daw
            }
            
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            
            if daw == "generic":
                # Save as JSON
                with open(output_path, "w") as f:
                    json.dump(project, f, indent=2)
            elif daw == "ableton":
                # Generate ALS-compatible XML (simplified)
                self._generate_ableton(project, output_path)
            elif daw == "fl_studio":
                # Generate FL Studio project (simplified)
                self._generate_fl(project, output_path)
            
            return ToolResult(
                success=True,
                data={
                    "path": output_path,
                    "daw": daw,
                    "project": project["name"]
                },
                cost=0.0
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _generate_ableton(self, project: Dict, output_path: str):
        """Generate simplified Ableton project"""
        # For full integration, would need proper ALS format
        with open(output_path, "w") as f:
            f.write(f"<!-- Ableton Live Project: {project['name']} -->\n")
            f.write(f"<!-- Tempo: {project['tempo']} -->\n")
            f.write(f"<!-- Key: {project['key']} -->\n")
    
    def _generate_fl(self, project: Dict, output_path: str):
        """Generate simplified FL Studio project"""
        with open(output_path, "w") as f:
            f.write(f"// FL Studio Project: {project['name']}\n")
            f.write(f"// Tempo: {project['tempo']}\n")
            f.write(f"// Key: {project['key']}\n")
