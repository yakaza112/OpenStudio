"""Music Selector - Auto-discovers and routes to available music providers"""

import os
from typing import Dict, Any, Optional
from tools.base import BaseTool, ToolResult
from tools.registry import registry


class MusicSelector(BaseTool):
    """Auto-discovers and routes to available music generation providers"""
    
    def __init__(self):
        super().__init__()
        self.provider = "selector"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = [
            "music_generation",
            "provider_routing",
            "auto_discovery"
        ]
    
    def execute(
        self,
        prompt: str,
        duration: float = 60.0,
        preferred_provider: Optional[str] = None,
        budget: float = 1.0,
        **kwargs
    ) -> ToolResult:
        """Route to best available music provider
        
        Args:
            prompt: Music description
            duration: Duration in seconds
            preferred_provider: Force specific provider (suno, musicgen, etc.)
            budget: Maximum cost allowed
        
        Returns:
            ToolResult with generated audio
        """
        # Get all music generation tools
        providers = registry.get_tools_for_capability("music_generation")
        
        if not providers:
            return ToolResult(
                success=False,
                data=None,
                error="No music generation providers available. Install audiocraft or set SUNO_API_KEY."
            )
        
        # Score and rank providers
        scored = []
        for provider in providers:
            score = self._score_provider(provider, budget, preferred_provider)
            scored.append((provider, score))
        
        # Sort by score (highest first)
        scored.sort(key=lambda x: x[1], reverse=True)
        
        # Try each provider until one works
        for provider, score in scored:
            # Check if provider can afford
            if provider.cost_per_call > budget:
                continue
            
            # Check if API key is available (if required)
            if provider.requires_api_key:
                env_key = f"{provider.provider.upper()}_API_KEY"
                if not os.getenv(env_key):
                    continue
            
            # Try to execute
            try:
                result = provider.execute(
                    prompt=prompt,
                    duration=duration,
                    **kwargs
                )
                
                if result.success:
                    return ToolResult(
                        success=True,
                        data=result.data,
                        cost=result.cost,
                        metadata={
                            "provider": provider.provider,
                            "tool": provider.name,
                            "score": score
                        }
                    )
            except Exception as e:
                continue
        
        # All providers failed
        return ToolResult(
            success=False,
            data=None,
            error="All music providers failed. Check API keys and try again."
        )
    
    def _score_provider(
        self,
        provider: BaseTool,
        budget: float,
        preferred: Optional[str]
    ) -> float:
        """Score a provider for selection"""
        score = 50.0  # Base score
        
        # Preferred provider bonus
        if preferred and provider.provider == preferred:
            score += 30.0
        
        # Cost efficiency
        if provider.cost_per_call == 0:
            score += 20.0  # Free = best
        elif provider.cost_per_call <= budget * 0.1:
            score += 10.0  # Very affordable
        
        # Quality reputation
        quality_map = {
            "suno": 25,
            "udio": 23,
            "musicgen": 20,
            "google": 18,
            "stability": 17,
        }
        score += quality_map.get(provider.provider, 15)
        
        # Local vs cloud preference (free local wins)
        if provider.provider == "musicgen":
            score += 10.0  # Local, free
        
        return score
    
    def list_providers(self) -> Dict[str, Any]:
        """List all available music providers"""
        providers = registry.get_tools_for_capability("music_generation")
        
        result = {
            "available": [],
            "unavailable": []
        }
        
        for provider in providers:
            info = {
                "name": provider.provider,
                "tool": provider.name,
                "cost": provider.cost_per_call,
                "requires_key": provider.requires_api_key
            }
            
            if provider.requires_api_key:
                env_key = f"{provider.provider.upper()}_API_KEY"
                if os.getenv(env_key):
                    result["available"].append(info)
                else:
                    info["install_instructions"] = f"Set {env_key} in .env"
                    result["unavailable"].append(info)
            else:
                result["available"].append(info)
        
        return result
