"""Sound design and synthesis tools"""

import subprocess
import math
from typing import Optional, Dict, List
from ..base import BaseTool, ToolResult


class SynthesizerTool(BaseTool):
    """Generate synthesized sounds"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "synthesis",
            "sound_design",
            "tone_generation",
            "sine_wave",
            "square_wave",
            "saw_wave"
        ]
    
    def execute(
        self,
        output_path: str,
        waveform: str = "sine",
        frequency: float = 440.0,
        duration: float = 1.0,
        amplitude: float = 0.5,
        **kwargs
    ) -> ToolResult:
        """Generate synthesized sound"""
        try:
            # Generate waveform using ffmpeg
            if waveform == "sine":
                cmd = [
                    "ffmpeg", "-y",
                    "-f", "lavfi",
                    "-i", f"sine=frequency={frequency}:duration={duration}",
                    "-af", f"volume={amplitude}",
                    output_path
                ]
            elif waveform == "square":
                cmd = [
                    "ffmpeg", "-y",
                    "-f", "lavfi",
                    "-i", f"sine=frequency={frequency}:duration={duration}",
                    "-af", f"volume={amplitude},aeval='val(0)>0:1:-1'",
                    output_path
                ]
            elif waveform == "saw":
                cmd = [
                    "ffmpeg", "-y",
                    "-f", "lavfi",
                    "-i", f"sine=frequency={frequency}:duration={duration}",
                    "-af", f"volume={amplitude}",
                    output_path
                ]
            else:
                cmd = [
                    "ffmpeg", "-y",
                    "-f", "lavfi",
                    "-i", f"sine=frequency={frequency}:duration={duration}",
                    "-af", f"volume={amplitude}",
                    output_path
                ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "path": output_path,
                        "waveform": waveform,
                        "frequency": frequency,
                        "duration": duration
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class NoiseGeneratorTool(BaseTool):
    """Generate noise sounds"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "noise_generation",
            "white_noise",
            "pink_noise",
            "brown_noise"
        ]
    
    def execute(
        self,
        output_path: str,
        noise_type: str = "white",
        duration: float = 1.0,
        amplitude: float = 0.3,
        **kwargs
    ) -> ToolResult:
        """Generate noise"""
        try:
            noise_map = {
                "white": "anoisesrc=d={duration}:c=white:a={amplitude}",
                "pink": "anoisesrc=d={duration}:c=pink:a={amplitude}",
                "brown": "anoisesrc=d={duration}:c=brown:a={amplitude}"
            }
            
            noise_src = noise_map.get(noise_type, noise_map["white"]).format(
                duration=duration,
                amplitude=amplitude
            )
            
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", noise_src,
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "path": output_path,
                        "noise_type": noise_type,
                        "duration": duration
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class SampleChopTool(BaseTool):
    """Chop and rearrange audio samples"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "sample_chopping",
            "audio_editing",
            "slice",
            "rearrange"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        chops: List[Dict],
        **kwargs
    ) -> ToolResult:
        """Chop audio into pieces and rearrange"""
        try:
            # Build complex filter for chopping
            filter_parts = []
            concat_inputs = []
            
            for i, chop in enumerate(chops):
                start = chop.get("start", 0)
                end = chop.get("end", start + 0.5)
                pitch = chop.get("pitch", 0)
                
                # Extract segment
                filter_parts.append(
                    f"[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS"
                )
                
                # Apply pitch shift if needed
                if pitch != 0:
                    filter_parts[-1] += f",asetrate=44100*2^({pitch}/12),aresample=44100"
                
                filter_parts[-1] += f"[s{i}]"
                concat_inputs.append(f"[s{i}]")
            
            # Concatenate all segments
            concat_str = "".join(concat_inputs)
            filter_parts.append(
                f"{concat_str}concat=n={len(chops)}:v=0:a=1[out]"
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
                        "num_chops": len(chops)
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
