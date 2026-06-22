"""Format converter tool"""

import os
import subprocess
from typing import Optional, Dict
from ..base import BaseTool, ToolResult


class FormatConverterTool(BaseTool):
    """Convert audio between formats"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "format_conversion",
            "sample_rate_conversion",
            "bit_depth_conversion",
            "encoding"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        format: str = "wav",
        sample_rate: int = 44100,
        bit_depth: int = 16,
        bitrate: Optional[str] = None,
        **kwargs
    ) -> ToolResult:
        """Convert audio format"""
        try:
            cmd = ["ffmpeg", "-y", "-i", input_path]
            
            if format == "wav":
                cmd.extend(["-ar", str(sample_rate)])
                if bit_depth:
                    cmd.extend(["-sample_fmt", f"s{bit_depth}"])
            elif format == "mp3":
                cmd.extend(["-codec:a", "libmp3lame"])
                if bitrate:
                    cmd.extend(["-b:a", bitrate])
                else:
                    cmd.extend(["-b:a", "320k"])
            elif format == "flac":
                cmd.extend(["-codec:a", "flac"])
            elif format == "ogg":
                cmd.extend(["-codec:a", "libvorbis"])
            
            cmd.append(output_path)
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={"input": input_path, "output": output_path, "format": format},
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def batch_convert(
        self,
        input_paths: list,
        output_dir: str,
        format: str = "wav",
        **kwargs
    ) -> ToolResult:
        """Convert multiple files"""
        results = []
        for input_path in input_paths:
            filename = os.path.splitext(os.path.basename(input_path))[0]
            output_path = os.path.join(output_dir, f"{filename}.{format}")
            result = self.execute(input_path, output_path, format, **kwargs)
            results.append(result)
        
        success_count = sum(1 for r in results if r.success)
        return ToolResult(
            success=success_count > 0,
            data={"results": results, "success_count": success_count},
            cost=0.0
        )
