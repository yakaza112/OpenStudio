"""ElevenLabs TTS tool for voice generation"""

import os
import requests
from typing import Optional
from ..base import BaseTool, ToolResult


class ElevenLabsTool(BaseTool):
    """Generate speech using ElevenLabs API"""
    
    def __init__(self):
        super().__init__()
        self.provider = "elevenlabs"
        self.cost_per_call = 0.01
        self.requires_api_key = True
        self.capabilities = [
            "tts",
            "voice_generation",
            "speech_synthesis",
            "narration",
            "voice_acting"
        ]
    
    def execute(
        self,
        text: str,
        voice_id: str = "21m00Tcm4TlvDq8ikWAM",
        output_path: str = "output.mp3",
        stability: float = 0.5,
        similarity_boost: float = 0.75,
        **kwargs
    ) -> ToolResult:
        """Generate speech from text"""
        api_key = os.getenv("ELEVENLABS_API_KEY")
        if not api_key:
            return ToolResult(success=False, data=None, error="ELEVENLABS_API_KEY not set")
        
        try:
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
            headers = {
                "xi-api-key": api_key,
                "Content-Type": "application/json"
            }
            payload = {
                "text": text,
                "model_id": "eleven_monolingual_v1",
                "voice_settings": {
                    "stability": stability,
                    "similarity_boost": similarity_boost
                }
            }
            
            response = requests.post(url, headers=headers, json=payload)
            
            if response.status_code == 200:
                os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
                with open(output_path, "wb") as f:
                    f.write(response.content)
                
                return ToolResult(
                    success=True,
                    data={"path": output_path, "text": text},
                    cost=self.cost_per_call,
                    metadata={"voice_id": voice_id}
                )
            else:
                return ToolResult(success=False, data=None, error=response.text)
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def list_voices(self) -> list:
        """List available voices"""
        api_key = os.getenv("ELEVENLABS_API_KEY")
        if not api_key:
            return []
        
        headers = {"xi-api-key": api_key}
        response = requests.get("https://api.elevenlabs.io/v1/voices", headers=headers)
        
        if response.status_code == 200:
            return response.json().get("voices", [])
        return []
