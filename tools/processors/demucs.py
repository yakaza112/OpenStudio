"""Stem separator tool using Demucs"""

import os
import subprocess
from typing import Optional
from ..base import BaseTool, ToolResult


class DemucsTool(BaseTool):
    """Separate audio into stems using Demucs"""
    
    def __init__(self):
        super().__init__()
        self.provider = "demucs"
        self.cost_per_call = 0.0  # Free, local
        self.requires_api_key = False
        self.capabilities = [
            "stem_separation",
            "vocal_isolation",
            "instrument_separation",
            "drum_extraction",
            "bass_extraction"
        ]
    
    def execute(
        self,
        audio_path: str,
        output_dir: str = "stems",
        model: str = "htdemucs",
        stems: Optional[list] = None,
        **kwargs
    ) -> ToolResult:
        """Separate audio into stems
        
        Args:
            audio_path: Path to input audio
            output_dir: Directory for output stems
            model: Demucs model to use
            stems: Specific stems to extract (None = all)
        
        Returns:
            ToolResult with stem paths
        """
        try:
            os.makedirs(output_dir, exist_ok=True)
            
            cmd = [
                "demucs",
                "--out", output_dir,
                "--name", model,
                audio_path
            ]
            
            if stems:
                cmd.extend(["--stems", ",".join(stems)])
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode != 0:
                return ToolResult(
                    success=False,
                    data=None,
                    error=f"Demucs failed: {result.stderr}"
                )
            
            # Find output files
            stem_files = {}
            base_name = os.path.splitext(os.path.basename(audio_path))[0]
            stems_dir = os.path.join(output_dir, model, base_name)
            
            if os.path.exists(stems_dir):
                for f in os.listdir(stems_dir):
                    if f.endswith(('.wav', '.mp3', '.flac')):
                        stem_name = os.path.splitext(f)[0]
                        stem_files[stem_name] = os.path.join(stems_dir, f)
            
            return ToolResult(
                success=True,
                data={
                    "stems": stem_files,
                    "output_dir": stems_dir,
                    "input": audio_path
                },
                cost=0.0,
                metadata={"model": model, "num_stems": len(stem_files)}
            )
        
        except FileNotFoundError:
            return ToolResult(
                success=False,
                data=None,
                error="Demucs not installed. Run: pip install demucs"
            )
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
