"""Metadata writer tool"""

import os
import json
from typing import Optional, Dict
from ..base import BaseTool, ToolResult


class MetadataWriterTool(BaseTool):
    """Write metadata to audio files"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "metadata_writing",
            "tagging",
            "id3_tags"
        ]
    
    def execute(
        self,
        audio_path: str,
        metadata: Dict[str, str],
        output_path: Optional[str] = None,
        **kwargs
    ) -> ToolResult:
        """Write metadata to audio file"""
        try:
            if output_path is None:
                output_path = audio_path
            
            # Build ffmpeg command for metadata
            cmd = ["ffmpeg", "-y", "-i", audio_path]
            
            # Add metadata
            for key, value in metadata.items():
                cmd.extend(["-metadata", f"{key}={value}"])
            
            cmd.append(output_path)
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={"path": output_path, "metadata": metadata},
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def write_json_metadata(
        self,
        audio_path: str,
        metadata: Dict,
        output_dir: str = "."
    ) -> ToolResult:
        """Write metadata as JSON sidecar file"""
        try:
            json_path = os.path.join(
                output_dir,
                os.path.splitext(os.path.basename(audio_path))[0] + ".json"
            )
            
            with open(json_path, "w") as f:
                json.dump(metadata, f, indent=2)
            
            return ToolResult(
                success=True,
                data={"json_path": json_path, "metadata": metadata},
                cost=0.0
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
