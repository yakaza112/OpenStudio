"""Quality reporter tool"""

import os
import json
from typing import Optional, Dict
from ..base import BaseTool, ToolResult


class QualityReporterTool(BaseTool):
    """Generate quality reports for audio files"""
    
    def __init__(self):
        super().__init__()
        self.provider = "internal"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "quality_reporting",
            "analysis",
            "validation"
        ]
    
    def execute(
        self,
        audio_path: str,
        target_lufs: float = -14.0,
        output_path: Optional[str] = None,
        **kwargs
    ) -> ToolResult:
        """Generate quality report"""
        try:
            from ..analyzers.audio_analyzer import AudioAnalyzerTool
            analyzer = AudioAnalyzerTool()
            
            analysis = analyzer.execute(audio_path, analysis_type="full")
            
            if not analysis.success:
                return ToolResult(success=False, data=None, error=analysis.error)
            
            data = analysis.data
            
            # Build quality report
            report = {
                "file": audio_path,
                "duration": data.get("duration"),
                "sample_rate": data.get("sample_rate"),
                "tempo": data.get("tempo"),
                "key": data.get("key"),
                "mood": data.get("mood"),
                "loudness_rms": data.get("loudness_rms"),
                "dynamic_range": data.get("dynamic_range"),
                "quality_score": self._calculate_score(data, target_lufs),
                "issues": self._find_issues(data, target_lufs),
                "recommendations": self._get_recommendations(data, target_lufs)
            }
            
            # Save report
            if output_path:
                os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
                with open(output_path, "w") as f:
                    json.dump(report, f, indent=2)
            
            return ToolResult(
                success=True,
                data=report,
                cost=0.0,
                metadata={"target_lufs": target_lufs}
            )
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _calculate_score(self, data: Dict, target_lufs: float) -> float:
        """Calculate quality score (0-100)"""
        score = 50  # Base score
        
        # Check loudness
        rms = data.get("loudness_rms", 0)
        if rms:
            lufs_approx = 20 * __import__('math').log10(rms) if rms > 0 else -100
            deviation = abs(lufs_approx - target_lufs)
            if deviation < 2:
                score += 20
            elif deviation < 5:
                score += 10
        
        # Check dynamic range
        dr = data.get("dynamic_range", 0)
        if 6 <= dr <= 20:
            score += 15
        elif dr > 0:
            score += 5
        
        # Check tempo detection
        if data.get("tempo"):
            score += 10
        
        # Check key detection
        if data.get("key"):
            score += 5
        
        return min(score, 100)
    
    def _find_issues(self, data: Dict, target_lufs: float) -> list:
        """Find quality issues"""
        issues = []
        
        rms = data.get("loudness_rms", 0)
        if rms:
            lufs_approx = 20 * __import__('math').log10(rms) if rms > 0 else -100
            if lufs_approx < target_lufs - 3:
                issues.append("Audio too quiet")
            elif lufs_approx > target_lufs + 3:
                issues.append("Audio too loud")
        
        dr = data.get("dynamic_range", 0)
        if dr and dr < 4:
            issues.append("Dynamic range too low (over-compressed)")
        elif dr and dr > 25:
            issues.append("Dynamic range too high")
        
        return issues
    
    def _get_recommendations(self, data: Dict, target_lufs: float) -> list:
        """Get recommendations"""
        recs = []
        
        if not data.get("tempo"):
            recs.append("Consider tempo detection for beat alignment")
        
        if not data.get("key"):
            recs.append("Consider key detection for harmonic analysis")
        
        return recs
