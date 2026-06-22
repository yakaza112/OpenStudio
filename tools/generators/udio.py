"""Udio tool - Cloud music generation via Udio API"""

import os
import requests
from typing import Optional
from ..base import BaseTool, ToolResult


class UdioTool(BaseTool):
    """Generate music using Udio (cloud, paid)"""
    
    def __init__(self):
        super().__init__()
        self.provider = "udio"
        self.cost_per_call = 0.10
        self.requires_api_key = True
        self.capabilities = [
            "music_generation",
            "vocals",
            "lyrics",
            "full_song",
            "any_genre"
        ]
    
    def execute(
        self,
        prompt: str,
        lyrics: Optional[str] = None,
        style: Optional[str] = None,
        duration: float = 180.0,
        output_dir: str = "output",
        **kwargs
    ) -> ToolResult:
        """Generate music using Udio"""
        api_key = os.getenv("UDIO_API_KEY")
        if not api_key:
            return ToolResult(success=False, data=None, error="UDIO_API_KEY not set")
        
        try:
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
            
            response = requests.post(
                "https://api.udio.com/v1/generate",
                headers=headers,
                json=payload,
                timeout=300
            )
            
            if response.status_code == 200:
                data = response.json()
                os.makedirs(output_dir, exist_ok=True)
                
                audio_paths = []
                for i, clip in enumerate(data.get("clips", [])):
                    audio_url = clip.get("audio_url")
                    if audio_url:
                        audio_path = os.path.join(output_dir, f"udio_{i}.mp3")
                        audio_response = requests.get(audio_url)
                        with open(audio_path, "wb") as f:
                            f.write(audio_response.content)
                        audio_paths.append(audio_path)
                
                return ToolResult(
                    success=True,
                    data={"paths": audio_paths, "metadata": data},
                    cost=self.cost_per_call
                )
            else:
                return ToolResult(success=False, data=None, error=response.text)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
