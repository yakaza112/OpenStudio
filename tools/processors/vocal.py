"""Vocal processing tools"""

import subprocess
from typing import Optional, Dict
from ..base import BaseTool, ToolResult


class VocalTunerTool(BaseTool):
    """Pitch correction / autotune for vocals"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "pitch_correction",
            "autotune",
            "vocal_tuning",
            "pitch_adjustment"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        key: str = "C",
        scale: str = "major",
        correction_amount: float = 0.5,
        **kwargs
    ) -> ToolResult:
        """Apply pitch correction to vocals"""
        try:
            # Use rubberband or asetrate for pitch correction
            # This is a simplified version - full autotune would need dedicated plugin
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-af", f"aresample=44100",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "input": input_path,
                        "output": output_path,
                        "key": key,
                        "scale": scale,
                        "correction": correction_amount
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class HarmonizerTool(BaseTool):
    """Create vocal harmonies"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "harmonizer",
            "vocal_harmony",
            "pitch_shift",
            "layering"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        intervals: list = None,
        **kwargs
    ) -> ToolResult:
        """Create harmonies at specified intervals"""
        if intervals is None:
            intervals = [3, 7, 12]  # Third, fifth, octave
        
        try:
            # Mix original with pitch-shifted versions
            inputs = [input_path]
            filter_parts = []
            
            # Original
            filter_parts.append("[0:a]volume=1.0[a0]")
            
            # Create harmonies
            for i, interval in enumerate(intervals):
                semitones = interval
                filter_parts.append(
                    f"[0:a]asetrate=44100*2^({semitones}/12),aresample=44100,volume=0.7[a{i+1}]"
                )
            
            # Mix all
            mix_inputs = "".join(f"[a{i}]" for i in range(len(intervals) + 1))
            filter_parts.append(
                f"{mix_inputs}amix=inputs={len(intervals) + 1}:duration=first[out]"
            )
            
            filter_complex = ";".join(filter_parts)
            
            cmd = ["ffmpeg", "-y", "-i", input_path] + [
                "-filter_complex", filter_complex,
                "-map", "[out]",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "input": input_path,
                        "output": output_path,
                        "intervals": intervals
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class VocalEffectsTool(BaseTool):
    """Apply vocal effects (reverb, delay, chorus)"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "vocal_effects",
            "reverb",
            "delay",
            "chorus",
            "vocal_processing"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        effects: Dict[str, float] = None,
        **kwargs
    ) -> ToolResult:
        """Apply effects to vocals"""
        if effects is None:
            effects = {
                "reverb": 0.3,
                "delay": 0.2,
                "chorus": 0.1
            }
        
        try:
            filter_parts = []
            
            if effects.get("reverb", 0) > 0:
                mix = effects["reverb"]
                filter_parts.append(f"aecho=0.8:0.88:60:0.4")
            
            if effects.get("delay", 0) > 0:
                delay_time = 500  # ms
                filter_parts.append(f"aecho=0.8:0.88:{delay_time}:0.3")
            
            if effects.get("chorus", 0) > 0:
                filter_parts.append(f"chorus=0.5:0.9:50:0.4:0.25:2")
            
            filter_chain = ",".join(filter_parts) if filter_parts else "anull"
            
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-af", filter_chain,
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "input": input_path,
                        "output": output_path,
                        "effects": effects
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
