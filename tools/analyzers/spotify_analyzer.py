"""Spotify analysis tool for music research"""

import os
import requests
from typing import Optional, Dict, List
from ..base import BaseTool, ToolResult


class SpotifyAnalyzerTool(BaseTool):
    """Analyze music using Spotify API"""
    
    def __init__(self):
        super().__init__()
        self.provider = "spotify"
        self.cost_per_call = 0.0
        self.requires_api_key = True
        self.capabilities = [
            "music_analysis",
            "track_analysis",
            "genre_analysis",
            "tempo_detection",
            "key_detection",
            "mood_analysis"
        ]
    
    def execute(
        self,
        track_id: Optional[str] = None,
        track_url: Optional[str] = None,
        **kwargs
    ) -> ToolResult:
        """Analyze a Spotify track"""
        client_id = os.getenv("SPOTIFY_CLIENT_ID")
        client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
        
        if not client_id or not client_secret:
            return ToolResult(success=False, data=None, error="Spotify credentials not set")
        
        try:
            # Get access token
            token = self._get_token(client_id, client_secret)
            
            # Extract track ID from URL if provided
            if track_url and not track_id:
                track_id = track_url.split("/")[-1].split("?")[0]
            
            # Get track analysis
            headers = {"Authorization": f"Bearer {token}"}
            
            # Track info
            track_response = requests.get(
                f"https://api.spotify.com/v1/tracks/{track_id}",
                headers=headers
            )
            
            # Audio features
            features_response = requests.get(
                f"https://api.spotify.com/v1/audio-features/{track_id}",
                headers=headers
            )
            
            if track_response.status_code == 200 and features_response.status_code == 200:
                track_data = track_response.json()
                features = features_response.json()
                
                return ToolResult(
                    success=True,
                    data={
                        "name": track_data.get("name"),
                        "artist": track_data.get("artists", [{}])[0].get("name"),
                        "album": track_data.get("album", {}).get("name"),
                        "tempo": features.get("tempo"),
                        "key": features.get("key"),
                        "mode": features.get("mode"),
                        "energy": features.get("energy"),
                        "danceability": features.get("danceability"),
                        "valence": features.get("valence"),
                        "acousticness": features.get("acousticness"),
                        "instrumentalness": features.get("instrumentalness"),
                        "duration_ms": track_data.get("duration_ms"),
                    },
                    cost=0.0
                )
            else:
                return ToolResult(success=False, data=None, error="Failed to fetch track data")
        
        except Exception as e:
            return ToolResult(success=False, data=None, error=str(e))
    
    def _get_token(self, client_id: str, client_secret: str) -> str:
        """Get Spotify access token"""
        response = requests.post(
            "https://accounts.spotify.com/api/token",
            data={
                "grant_type": "client_credentials",
                "client_id": client_id,
                "client_secret": client_secret
            }
        )
        return response.json().get("access_token", "")
    
    def search_tracks(self, query: str, limit: int = 10) -> List[Dict]:
        """Search for tracks"""
        client_id = os.getenv("SPOTIFY_CLIENT_ID")
        client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
        
        if not client_id or not client_secret:
            return []
        
        token = self._get_token(client_id, client_secret)
        headers = {"Authorization": f"Bearer {token}"}
        
        response = requests.get(
            "https://api.spotify.com/v1/search",
            headers=headers,
            params={"q": query, "type": "track", "limit": limit}
        )
        
        if response.status_code == 200:
            return response.json().get("tracks", {}).get("items", [])
        return []
