"""MusicGen tool - Local music generation using Meta's MusicGen"""

import os
import subprocess
from typing import Optional
from ..base import BaseTool, ToolResult


class MusicGenTool(BaseTool):
    """Generate music using MusicGen (local, free)"""
    
    def __init__(self):
        super().__init__()
        self.provider = "musicgen"
        self.cost_per_call = 0.0  # Free, local
        self.requires_api_key = False
        self.capabilities = [
            "music_generation",
            "instrumental",
            "ambient",
            "soundtrack",
            "beats"
        ]
    
    def execute(
        self,
        prompt: str,
        duration: float = 30.0,
        output_path: str = "output.wav",
        model: str = "facebook/musicgen-small",
        **kwargs
    ) -> ToolResult:
        """Generate music using MusicGen
        
        Args:
            prompt: Text description of the music
            duration: Duration in seconds
            output_path: Where to save the output
            model: MusicGen model to use
        
        Returns:
            ToolResult with generated audio path
        """
        try:
            # Check if musicgen is installed
            import audiocraft
            
            from audiocraft.models import MusicGen
            from audiocraft.data.audio import write_audio
            import torch
            
            # Load model
            music_model = MusicGen.get_pretrained(model)
            music_model.set_generation_params(
                duration=int(duration),
                extend_stride=duration  # For longer generation
            )
            
            # Generate
            wav = music_model.generate([prompt])
            
            # Save
            write_audio(output_path, wav[0].cpu(), sample_rate=32000)
            
            return ToolResult(
                success=True,
                data={"path": output_path, "duration": duration},
                cost=0.0,
                metadata={"model": model, "prompt": prompt}
            )
        
        except ImportError:
            # audiocraft not installed - use ffmpeg fallback
            return self._ffmpeg_fallback(prompt, duration, output_path)
        except Exception as e:
            return ToolResult(
                success=False,
                data=None,
                error=str(e)
            )
    
    def _ffmpeg_fallback(self, prompt: str, duration: float, output_path: str) -> ToolResult:
        """Generate a placeholder tone when audiocraft is not available"""
        try:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            
            # Create a simple chord progression as placeholder
            # Parse some info from prompt
            prompt_lower = prompt.lower()
            
            # Choose frequency based on mood
            if any(word in prompt_lower for word in ['dark', 'minor', 'sad', 'mysterious']):
                freqs = [220, 261.63, 329.63]  # Am chord
            elif any(word in prompt_lower for word in ['happy', 'bright', 'major', 'upbeat']):
                freqs = [261.63, 329.63, 392]  # C major chord
            else:
                freqs = [220, 277.18, 329.63]  # Am (default)
            
            # Generate a simple tone with harmonics
            filter_parts = []
            for i, freq in enumerate(freqs):
                filter_parts.append(f"sine=frequency={freq}:duration={duration}")
            
            mix_inputs = "".join(f"[{i}:a]" for i in range(len(freqs)))
            filter_complex = ";".join([
                *["{0}volume=0.3[{1}]".format(f, f"a{i}") for i, f in enumerate(freqs)],
                f"{mix_inputs}amix=inputs={len(freqs)}:duration=first[out]"
            ])
            
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"sine=frequency={freqs[0]}:duration={duration}",
                "-af", f"volume=0.3",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "path": output_path,
                        "duration": duration,
                        "placeholder": True,
                        "note": "Install audiocraft for AI generation: pip install audiocraft"
                    },
                    cost=0.0,
                    metadata={"prompt": prompt, "fallback": True}
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _cli_generate(
        self,
        prompt: str,
        duration: float,
        output_path: str
    ) -> ToolResult:
        """Fallback CLI generation"""
        try:
            cmd = [
                "python", "-m", "audiocraft.gen",
                "--text", prompt,
                "--duration", str(int(duration)),
                "--out", output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0 and os.path.exists(output_path):
                return ToolResult(
                    success=True,
                    data={"path": output_path, "duration": duration},
                    cost=0.0
                )
            else:
                return ToolResult(
                    success=False,
                    data=None,
                    error=result.stderr or "CLI generation failed"
                )
        
        except Exception as e:
            return ToolResult(
                success=False,
                data=None,
                error=f"CLI fallback failed: {e}"
            )
