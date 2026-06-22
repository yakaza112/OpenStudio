"""Audio mixing and mastering tools"""

import os
import subprocess
from typing import List, Optional, Dict
from ..base import BaseTool, ToolResult


class MixerTool(BaseTool):
    """Mix multiple audio tracks"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "audio_mixing",
            "multi_track",
            "panning",
            "volume_adjustment",
            "effects"
        ]
    
    def execute(
        self,
        tracks: List[Dict],
        output_path: str,
        target_lufs: float = -14.0,
        **kwargs
    ) -> ToolResult:
        """Mix multiple tracks
        
        Args:
            tracks: List of dicts with 'path' and optional 'volume', 'pan', 'effects'
            output_path: Output file path
            target_lufs: Target loudness in LUFS
        
        Returns:
            ToolResult with mixed audio path
        """
        try:
            if not tracks:
                return ToolResult(success=False, data=None, error="No tracks provided")
            
            # Build ffmpeg command
            inputs = []
            filter_parts = []
            
            for i, track in enumerate(tracks):
                path = track['path']
                volume = track.get('volume', 1.0)
                pan = track.get('pan', 0.0)  # -1.0 (left) to 1.0 (right)
                
                inputs.extend(["-i", path])
                
                # Apply volume and panning
                filters = [f"volume={volume}"]
                
                if pan != 0.0:
                    if pan < 0:
                        # Pan left
                        balance = 1.0 + pan
                        filters.append(f"stereotools=mlev={balance}")
                    else:
                        # Pan right
                        balance = 1.0 - pan
                        filters.append(f"stereotools=mlev={balance}")
                
                filter_chain = ",".join(filters)
                filter_parts.append(f"[{i}:a]{filter_chain}[a{i}]")
            
            # Mix all tracks
            mix_inputs = "".join(f"[a{i}]" for i in range(len(tracks)))
            filter_parts.append(
                f"{mix_inputs}amix=inputs={len(tracks)}:duration=first:dropout_transition=2[mixed]"
            )
            
            # Apply loudness normalization
            filter_parts.append(
                f"[mixed]loudnorm=I={target_lufs}:TP=-1:LRA=11[out]"
            )
            
            filter_complex = ";".join(filter_parts)
            
            cmd = ["ffmpeg", "-y"] + inputs + [
                "-filter_complex", filter_complex,
                "-map", "[out]",
                "-ar", "44100",
                output_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode != 0:
                return ToolResult(
                    success=False,
                    data=None,
                    error=f"Mixing failed: {result.stderr}"
                )
            
            return ToolResult(
                success=True,
                data={
                    "path": output_path,
                    "num_tracks": len(tracks),
                    "target_lufs": target_lufs
                },
                cost=0.0,
                metadata={"tracks": [t['path'] for t in tracks]}
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class MasteringTool(BaseTool):
    """Master audio to professional standards"""
    
    def __init__(self):
        super().__init__()
        self.provider = "ffmpeg"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "mastering",
            "loudness_normalization",
            "eq",
            "compression",
            "limiting",
            "stereo_enhancement"
        ]
    
    def execute(
        self,
        input_path: str,
        output_path: str,
        target_lufs: float = -14.0,
        target_format: str = "wav",
        sample_rate: int = 44100,
        bit_depth: int = 16,
        eq_settings: Optional[Dict] = None,
        **kwargs
    ) -> ToolResult:
        """Master audio to professional standards
        
        Args:
            input_path: Input audio file
            output_path: Output file path
            target_lufs: Target loudness (streaming: -14, broadcast: -24)
            target_format: Output format (wav, mp3, flac)
            sample_rate: Output sample rate
            bit_depth: Output bit depth
            eq_settings: Optional EQ adjustments
        
        Returns:
            ToolResult with mastered audio path
        """
        try:
            # Build mastering chain
            filters = []
            
            # EQ if specified
            if eq_settings:
                eq_filter = self._build_eq_filter(eq_settings)
                if eq_filter:
                    filters.append(eq_filter)
            
            # Compression
            filters.append(
                "acompressor=threshold=-20dB:ratio=4:attack=5:release=50"
            )
            
            # Stereo enhancement
            filters.append("stereotools=mlev=1.2")
            
            # Loudness normalization
            filters.append(
                f"loudnorm=I={target_lufs}:TP=-1:LRA=11"
            )
            
            filter_chain = ",".join(filters)
            
            # Build command
            cmd = ["ffmpeg", "-y", "-i", input_path]
            
            if filter_chain:
                cmd.extend(["-af", filter_chain])
            
            cmd.extend(["-ar", str(sample_rate)])
            
            # Format-specific options
            if target_format == "wav":
                cmd.extend(["-sample_fmt", f"s{bit_depth}"])
            elif target_format == "mp3":
                cmd.extend(["-codec:a", "libmp3lame", "-b:a", "320k"])
            elif target_format == "flac":
                cmd.extend(["-codec:a", "flac"])
            
            cmd.append(output_path)
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode != 0:
                return ToolResult(
                    success=False,
                    data=None,
                    error=f"Mastering failed: {result.stderr}"
                )
            
            # Analyze output
            from ..analyzers.audio_analyzer import AudioAnalyzerTool
            analyzer = AudioAnalyzerTool()
            analysis = analyzer.execute(output_path, analysis_type="full")
            
            return ToolResult(
                success=True,
                data={
                    "path": output_path,
                    "format": target_format,
                    "sample_rate": sample_rate,
                    "bit_depth": bit_depth,
                    "target_lufs": target_lufs,
                    "actual_lufs": analysis.data.get("loudness_rms") if analysis.success else None,
                    "duration": analysis.data.get("duration") if analysis.success else None,
                },
                cost=0.0,
                metadata={"input": input_path, "mastering_chain": filters}
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _build_eq_filter(self, settings: Dict) -> Optional[str]:
        """Build ffmpeg EQ filter from settings"""
        filters = []
        
        if "low_cut" in settings:
            filters.append(f"highpass=f={settings['low_cut']}")
        
        if "high_cut" in settings:
            filters.append(f"lowpass=f={settings['high_cut']}")
        
        if "bass_boost" in settings:
            freq = settings.get("bass_freq", 100)
            gain = settings["bass_boost"]
            filters.append(f"equalizer=f={freq}:width_type=o:width=2:g={gain}")
        
        if "treble_boost" in settings:
            freq = settings.get("treble_freq", 10000)
            gain = settings["treble_boost"]
            filters.append(f"equalizer=f={freq}:width_type=o:width=2:g={gain}")
        
        return ",".join(filters) if filters else None
