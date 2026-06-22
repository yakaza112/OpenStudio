"""Loudness meter tool"""

import subprocess
import json
from typing import Dict
from ..base import BaseTool, ToolResult


class LoudnessMeterTool(BaseTool):
    """Measure loudness of audio files"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "loudness_measurement",
            "loudness_analysis",
            "ebur128"
        ]
    
    def execute(
        self,
        audio_path: str,
        **kwargs
    ) -> ToolResult:
        """Measure integrated loudness"""
        try:
            cmd = [
                "ffmpeg", "-i", audio_path,
                "-af", "ebur128=peak=true",
                "-f", "null", "-"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            # Parse ebur128 output
            output = result.stderr
            metrics = self._parse_ebur128(output)
            
            return ToolResult(
                success=True,
                data=metrics,
                cost=0.0,
                metadata={"file": audio_path}
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _parse_ebur128(self, output: str) -> Dict:
        """Parse ebur128 filter output"""
        metrics = {
            "integrated_lufs": None,
            "loudness_range": None,
            "true_peak": None,
            "momentary_max": None,
        }
        
        for line in output.split("\n"):
            if "I:" in line and "LUFS" in line:
                try:
                    parts = line.split("I:")
                    if len(parts) > 1:
                        lufs_str = parts[1].split("LUFS")[0].strip()
                        metrics["integrated_lufs"] = float(lufs_str)
                except:
                    pass
            
            elif "LRA:" in line and "LU" in line:
                try:
                    parts = line.split("LRA:")
                    if len(parts) > 1:
                        lra_str = parts[1].split("LU")[0].strip()
                        metrics["loudness_range"] = float(lra_str)
                except:
                    pass
            
            elif "Peak:" in line and "dBFS" in line:
                try:
                    parts = line.split("Peak:")
                    if len(parts) > 1:
                        peak_str = parts[1].split("dBFS")[0].strip()
                        metrics["true_peak"] = float(peak_str)
                except:
                    pass
        
        return metrics
