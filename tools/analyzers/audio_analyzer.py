"""Audio analyzer tools for OpenStudio"""

import os
from typing import Dict, Any, Optional
from ..base import BaseTool, ToolResult


class AudioAnalyzerTool(BaseTool):
    """Analyze audio files for musical characteristics"""
    
    def __init__(self):
        super().__init__()
        self.provider = "librosa"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "audio_analysis",
            "tempo_detection",
            "key_detection",
            "loudness_analysis",
            "frequency_analysis",
            "mood_analysis"
        ]
    
    def execute(
        self,
        audio_path: str,
        analysis_type: str = "full",
        **kwargs
    ) -> ToolResult:
        """Analyze an audio file
        
        Args:
            audio_path: Path to audio file
            analysis_type: "full", "tempo", "key", "loudness", "frequency"
        
        Returns:
            ToolResult with analysis data
        """
        try:
            import librosa
            import numpy as np
            
            # Load audio
            y, sr = librosa.load(audio_path, sr=None)
            duration = librosa.get_duration(y=y, sr=sr)
            
            result = {"duration": duration, "sample_rate": sr}
            
            if analysis_type in ["full", "tempo"]:
                tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
                result["tempo"] = float(tempo)
                result["beats"] = len(beats)
            
            if analysis_type in ["full", "key"]:
                chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
                key_profile = chroma.mean(axis=1)
                key_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
                detected_key = key_names[np.argmax(key_profile)]
                result["key"] = detected_key
                result["key_confidence"] = float(np.max(key_profile))
            
            if analysis_type in ["full", "loudness"]:
                rms = librosa.feature.rms(y=y)
                result["loudness_rms"] = float(np.mean(rms))
                result["loudness_peak"] = float(np.max(rms))
                result["dynamic_range"] = float(np.max(rms) - np.min(rms))
            
            if analysis_type in ["full", "frequency"]:
                spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
                spectral_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)
                result["spectral_centroid"] = float(np.mean(spectral_centroid))
                result["spectral_rolloff"] = float(np.mean(spectral_rolloff))
            
            if analysis_type in ["full", "mood"]:
                # Simple mood detection based on features
                tempo = result.get("tempo", 120)
                key = result.get("key", "C")
                
                # Basic mood heuristics
                major_keys = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
                is_major = key in major_keys
                
                if tempo < 80:
                    mood = "calm" if is_major else "melancholic"
                elif tempo < 120:
                    mood = "relaxed" if is_major else "mysterious"
                else:
                    mood = "energetic" if is_major else "intense"
                
                result["mood"] = mood
                result["is_major"] = is_major
            
            return ToolResult(
                success=True,
                data=result,
                cost=0.0,
                metadata={"file": audio_path, "analysis": analysis_type}
            )
        
        except ImportError:
            return self._cli_analyze(audio_path, analysis_type)
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _cli_analyze(self, audio_path: str, analysis_type: str) -> ToolResult:
        """Fallback CLI analysis using ffprobe"""
        import subprocess
        import json
        
        try:
            cmd = [
                "ffprobe", "-v", "quiet",
                "-print_format", "json",
                "-show_format", "-show_streams",
                audio_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            data = json.loads(result.stdout)
            
            audio_stream = None
            for stream in data.get("streams", []):
                if stream.get("codec_type") == "audio":
                    audio_stream = stream
                    break
            
            if audio_stream:
                return ToolResult(
                    success=True,
                    data={
                        "duration": float(data["format"].get("duration", 0)),
                        "sample_rate": int(audio_stream.get("sample_rate", 0)),
                        "channels": int(audio_stream.get("channels", 0)),
                        "bit_rate": int(audio_stream.get("bit_rate", 0)),
                    },
                    cost=0.0
                )
            
            return ToolResult(success=False, data=None, error="No audio stream found")
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))


class KeyDetectorTool(BaseTool):
    """Detect musical key of audio"""
    
    def __init__(self):
        super().__init__()
        self.provider = "librosa"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = ["key_detection", "pitch_detection"]
    
    def execute(self, audio_path: str, **kwargs) -> ToolResult:
        """Detect the musical key"""
        analyzer = AudioAnalyzerTool()
        result = analyzer.execute(audio_path, analysis_type="key")
        
        if result.success:
            return ToolResult(
                success=True,
                data={
                    "key": result.data.get("key"),
                    "confidence": result.data.get("key_confidence"),
                },
                cost=0.0
            )
        return result


class TempoDetectorTool(BaseTool):
    """Detect tempo/BPM of audio"""
    
    def __init__(self):
        super().__init__()
        self.provider = "librosa"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = ["tempo_detection", "bpm_detection"]
    
    def execute(self, audio_path: str, **kwargs) -> ToolResult:
        """Detect the tempo"""
        analyzer = AudioAnalyzerTool()
        result = analyzer.execute(audio_path, analysis_type="tempo")
        
        if result.success:
            return ToolResult(
                success=True,
                data={
                    "tempo": result.data.get("tempo"),
                    "beats": result.data.get("beats"),
                },
                cost=0.0
            )
        return result
