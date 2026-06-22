"""Base tool class for OpenStudio"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from dataclasses import dataclass


@dataclass
class ToolResult:
    """Result from a tool execution"""
    success: bool
    data: Any
    error: Optional[str] = None
    cost: float = 0.0
    metadata: Optional[Dict] = None


class BaseTool(ABC):
    """Base class for all OpenStudio tools"""
    
    def __init__(self):
        self.name = self.__class__.__name__
        self.provider = "unknown"
        self.cost_per_call = 0.0
        self.requires_api_key = False
        self.capabilities = []
        # Rich metadata (OpenMontage-style)
        self.best_for = []  # What this tool is best for
        self.install_instructions = ""  # How to install/configure
        self.runtime = "LOCAL"  # LOCAL, API, LOCAL_GPU, HYBRID
        self.status = "available"  # available, unavailable, degraded
        self.agent_skills = []  # Layer 3 skills for this tool
        self.fallback_tools = []  # Alternative tools
        self.version = "1.0.0"
        self.tier = "free"  # free, basic, premium
    
    @abstractmethod
    def execute(self, **kwargs) -> ToolResult:
        """Execute the tool with given parameters"""
        pass
    
    def validate_inputs(self, **kwargs) -> bool:
        """Validate input parameters"""
        return True
    
    def get_info(self) -> Dict[str, Any]:
        """Get tool information (OpenMontage-style)"""
        return {
            "name": self.name,
            "provider": self.provider,
            "cost_per_call": self.cost_per_call,
            "requires_api_key": self.requires_api_key,
            "capabilities": self.capabilities,
            "best_for": self.best_for,
            "install_instructions": self.install_instructions,
            "runtime": self.runtime,
            "status": self.status,
            "agent_skills": self.agent_skills,
            "fallback_tools": self.fallback_tools,
            "version": self.version,
            "tier": self.tier,
        }
    
    def _check_api_key(self) -> bool:
        """Check if API key is available"""
        if not self.requires_api_key:
            return True
        
        import os
        env_key = f"{self.provider.upper()}_API_KEY"
        return os.getenv(env_key) is not None
