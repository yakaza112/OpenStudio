"""Google TTS tool for voice generation"""

import os
import subprocess
from typing import Optional
from ..base import BaseTool, ToolResult


class GoogleTTS(BaseTool):
    """Generate speech using Google TTS"""
    
    def __init__(self):
        super().__init__()
        self.provider = "google"
        self.cost_per_call = 0.005
        self.requires_api_key = True
        self.capabilities = [
            "tts",
            "voice_generation",
            "speech_synthesis",
            "narration",
            "multi_language"
        ]
    
    def execute(
        self,
        text: str,
        language: str = "en-US",
        voice_name: str = "en-US-Wavenet-D",
        output_path: str = "output.mp3",
        **kwargs
    ) -> ToolResult:
        """Generate speech from text using Google Cloud TTS"""
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return ToolResult(success=False, data=None, error="GOOGLE_API_KEY not set")
        
        try:
            from google.cloud import texttospeech
            
            client = texttospeech.TextToSpeechClient()
            
            synthesis_input = texttospeech.SynthesisInput(text=text)
            
            voice = texttospeech.VoiceSelectionParams(
                language_code=language,
                name=voice_name
            )
            
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.MP3
            )
            
            response = client.synthesize_speech(
                input=synthesis_input,
                voice=voice,
                audio_config=audio_config
            )
            
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "wb") as f:
                f.write(response.audio_content)
            
            return ToolResult(
                success=True,
                data={"path": output_path, "text": text},
                cost=self.cost_per_call,
                metadata={"language": language, "voice": voice_name}
            )
        
        except ImportError:
            return self._fallback_tts(text, language, output_path)
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _fallback_tts(self, text: str, language: str, output_path: str) -> ToolResult:
        """Fallback using gtts library"""
        try:
            from gtts import gTTS
            
            tts = gTTS(text=text, lang=language[:2])
            tts.save(output_path)
            
            return ToolResult(
                success=True,
                data={"path": output_path, "text": text},
                cost=0.0,
                metadata={"language": language, "fallback": True}
            )
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
