"""Waveform visualization tool"""

import os
import subprocess
from typing import Optional
from ..base import BaseTool, ToolResult


class WaveformTool(BaseTool):
    """Generate waveform visualizations"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "waveform_generation",
            "visualization",
            "spectrogram"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        visualization_type: str = "waveform",
        width: int = 1920,
        height: int = 480,
        color: str = "0x00FF00",
        **kwargs
    ) -> ToolResult:
        """Generate audio visualization"""
        try:
            if visualization_type == "waveform":
                filter_str = f"showwavespic=s={width}x{height}:colors={color}"
            elif visualization_type == "spectrogram":
                filter_str = f"showfreqs=s={width}x{height}:mode=combined"
            elif visualization_type == "volume":
                filter_str = f"showvolume=s={width}x{height}"
            else:
                filter_str = f"showwavespic=s={width}x{height}:colors={color}"
            
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-filter_complex", filter_str,
                "-frames:v", "1",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={"path": output_path, "type": visualization_type},
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
