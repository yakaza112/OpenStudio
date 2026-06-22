"""Suno tool - Cloud music generation via Suno API"""

import os
import requests
from typing import Optional, List
from ..base import BaseTool, ToolResult


class SunoTool(BaseTool):
    """Generate music using Suno AI (cloud, paid)"""
    
    def __init__(self):
        super().__init__()
        self.provider = "suno"
        self.cost_per_call = 0.10  # Approximate per generation
        self.requires_api_key = True
        self.capabilities = [
            "music_generation",
            "vocals",
            "lyrics",
            "full_song",
            "any_genre",
            "instruments"
        ]
    
    def execute(
        self,
        prompt: str,
        lyrics: Optional[str] = None,
        style: Optional[str] = None,
        title: Optional[str] = None,
        duration: float = 180.0,
        output_dir: str = "output",
        **kwargs
    ) -> ToolResult:
        """Generate music using Suno
        
        Args:
            prompt: Description of the music style/vibe
            lyrics: Optional lyrics (if None, Suno generates them)
            style: Genre/style tags
            title: Song title
            duration: Target duration in seconds
            output_dir: Directory to save outputs
        
        Returns:
            ToolResult with audio paths
        """
        api_key = os.getenv("SUNO_API_KEY")
        if not api_key:
            return ToolResult(
                success=False,
                data=None,
                error="SUNO_API_KEY not set"
            )
        
        try:
            # Prepare request
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "prompt": prompt,
                "make_instrumental": lyrics is None,
                "wait_audio": True
            }
            
            if lyrics:
                payload["lyrics"] = lyrics
            if style:
                payload["style"] = style
            if title:
                payload["title"] = title
            
            # Call Suno API
            response = requests.post(
                "https://api.suno.ai/v1/generate",
                headers=headers,
                json=payload,
                timeout=300
            )
            
            if response.status_code != 200:
                return ToolResult(
                    success=False,
                    data=None,
                    error=f"Suno API error: {response.text}"
                )
            
            data = response.json()
            
            # Download audio files
            os.makedirs(output_dir, exist_ok=True)
            audio_paths = []
            
            for i, clip in enumerate(data.get("clips", [])):
                audio_url = clip.get("audio_url")
                if audio_url:
                    audio_path = os.path.join(output_dir, f"suno_{i}.mp3")
                    audio_response = requests.get(audio_url)
                    with open(audio_path, "wb") as f:
                        f.write(audio_response.content)
                    audio_paths.append(audio_path)
            
            return ToolResult(
                success=True,
                data={
                    "paths": audio_paths,
                    "clip_ids": [c.get("id") for c in data.get("clips", [])],
                    "metadata": data
                },
                cost=self.cost_per_call,
                metadata={"provider": "suno", "prompt": prompt}
            )
        
        except Exception as e:
            return ToolResult(
                success=False,
                data=None,
                error=str(e)
            )
    
    def get_clip(self, clip_id: str) -> ToolResult:
        """Get a specific clip by ID"""
        api_key = os.getenv("SUNO_API_KEY")
        if not api_key:
            return ToolResult(success=False, data=None, error="SUNO_API_KEY not set")
        
        headers = {"Authorization": f"Bearer {api_key}"}
        response = requests.get(
            f"https://api.suno.ai/v1/clips/{clip_id}",
            headers=headers
        )
        
        if response.status_code == 200:
            return ToolResult(success=True, data=response.json())
        else:
            return ToolResult(success=False, data=None, error=response.text)
