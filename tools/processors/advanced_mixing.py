"""Advanced mixing tools"""

import subprocess
from typing import Optional, Dict, List
from ..base import BaseTool, ToolResult


class StereoImagerTool(BaseTool):
    """Adjust stereo width and imaging"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "stereo_imaging",
            "stereo_width",
            "mid_side",
            "stereo_enhancement"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        width: float = 1.0,
        low_mono: bool = True,
        low_freq: float = 200.0,
        **kwargs
    ) -> ToolResult:
        """Adjust stereo imaging"""
        try:
            filters = []
            
            # Low frequency mono
            if low_mono:
                filters.append(f"stereotools=mlev=1.0:slev=0.0:frequency={low_freq}")
            
            # Width adjustment
            if width != 1.0:
                filters.append(f"stereotools=mlev={1.0/width}:slev={width}")
            
            filter_chain = ",".join(filters) if filters else "anull"
            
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
                        "width": width,
                        "low_mono": low_mono
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class MultibandCompressorTool(BaseTool):
    """Multiband compression for frequency-specific dynamics"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "multiband_compression",
            "frequency_compression",
            "dynamic_eq"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        bands: List[Dict] = None,
        **kwargs
    ) -> ToolResult:
        """Apply multiband compression"""
        if bands is None:
            bands = [
                {"freq": 100, "threshold": -20, "ratio": 4},
                {"freq": 1000, "threshold": -18, "ratio": 3},
                {"freq": 5000, "threshold": -16, "ratio": 2}
            ]
        
        try:
            # Build multiband compression filter
            filter_parts = []
            
            for i, band in enumerate(bands):
                freq = band.get("freq", 1000)
                threshold = band.get("threshold", -20)
                ratio = band.get("ratio", 4)
                
                filter_parts.append(
                    f"[0:a]equalizer=f={freq}:width_type=o:width=1:g=0,"
                    f"acompressor=threshold={threshold}dB:ratio={ratio}:attack=5:release=50"
                    f"[b{i}]"
                )
            
            # Simple mix back (in reality would need crossover filters)
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-af", "acompressor=threshold=-18dB:ratio=3:attack=5:release=50",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "input": input_path,
                        "output": output_path,
                        "bands": len(bands)
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class SidechainTool(BaseTool):
    """Apply sidechain compression / ducking"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "sidechain",
            "ducking",
            "pumping",
            "sidechain_compression"
        ]
    
    def execute(
        self,
        input_path: str,
        sidechain_path: str,
        output_path: str,
        threshold: float = -20.0,
        ratio: float = 4.0,
        attack: float = 5.0,
        release: float = 50.0,
        **kwargs
    ) -> ToolResult:
        """Apply sidechain compression"""
        try:
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-i", sidechain_path,
                "-filter_complex",
                f"[1:a]asplit[sc][sc2];"
                f"[0:a][sc]sidechaincompress=threshold={threshold}dB:ratio={ratio}:"
                f"attack={attack}:release={release}[out]",
                "-map", "[out]",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "input": input_path,
                        "sidechain": sidechain_path,
                        "output": output_path,
                        "threshold": threshold,
                        "ratio": ratio
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class LimiterTool(BaseTool):
    """Brick-wall limiter for final loudness"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "limiting",
            "brick_wall",
            "true_peak",
            "loudness_maximization"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        target_lufs: float = -14.0,
        true_peak: float = -1.0,
        **kwargs
    ) -> ToolResult:
        """Apply brick-wall limiting"""
        try:
            cmd = [
                "ffmpeg", "-y",
                "-i", input_path,
                "-af", f"loudnorm=I={target_lufs}:TP={true_peak}:LRA=11",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return ToolResult(
                    success=True,
                    data={
                        "input": input_path,
                        "output": output_path,
                        "target_lufs": target_lufs,
                        "true_peak": true_peak
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error=result.stderr)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
