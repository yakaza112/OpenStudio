"""Audio effects processing tools"""

import subprocess
from typing import Optional, Dict
from ..base import BaseTool, ToolResult


class EffectsTool(BaseTool):
    """Apply audio effects"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "reverb",
            "delay",
            "chorus",
            "distortion",
            "eq",
            "compression",
            "filtering"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        effects: list,
        **kwargs
    ) -> ToolResult:
        """Apply effects chain"""
        try:
            filter_chain = self._build_filter_chain(effects)
            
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
                    data={"input": input_path, "output": output_path, "effects": effects},
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _build_filter_chain(self, effects: list) -> str:
        """Build ffmpeg filter chain from effects list"""
        filters = []
        
        for effect in effects:
            effect_type = effect.get("type")
            params = effect.get("params", {})
            
            if effect_type == "reverb":
                room = params.get("room", 0.6)
                damp = params.get("damp", 0.5)
                filters.append(f"aecho=0.8:0.88:{int(room*100)}:{damp}")
            
            elif effect_type == "delay":
                time = params.get("time", 0.5)
                decay = params.get("decay", 0.5)
                filters.append(f"aecho=0.8:0.88:{int(time*1000)}:{decay}")
            
            elif effect_type == "chorus":
                delay = params.get("delay", 50)
                speed = params.get("speed", 0.5)
                filters.append(f"chorus=0.5:0.9:{delay}:{0.4}:{speed}:{2}")
            
            elif effect_type == "eq":
                freq = params.get("freq", 1000)
                gain = params.get("gain", 0)
                q = params.get("q", 1)
                filters.append(f"equalizer=f={freq}:width_type=o:width={q}:g={gain}")
            
            elif effect_type == "lowpass":
                freq = params.get("freq", 1000)
                filters.append(f"lowpass=f={freq}")
            
            elif effect_type == "highpass":
                freq = params.get("freq", 100)
                filters.append(f"highpass=f={freq}")
            
            elif effect_type == "volume":
                level = params.get("level", 1.0)
                filters.append(f"volume={level}")
        
        return ",".join(filters) if filters else "anull"


class PitchShiftTool(BaseTool):
    """Shift pitch of audio"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = ["pitch_shift", "pitch_correction"]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        semitones: float = 0,
        **kwargs
    ) -> ToolResult:
        """Shift pitch by semitones"""
        try:
            # Use rubberband or asetrate for pitch shifting
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-af", f"asetrate=44100*2^({semitones}/12),aresample=44100",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={"input": input_path, "output": output_path, "semitones": semitones},
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class TimeStretchTool(BaseTool):
    """Stretch audio duration"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = ["time_stretch", "tempo_change"]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        tempo_factor: float = 1.0,
        **kwargs
    ) -> ToolResult:
        """Stretch audio by tempo factor"""
        try:
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-af", f"atempo={tempo_factor}",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={"input": input_path, "output": output_path, "tempo_factor": tempo_factor},
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
