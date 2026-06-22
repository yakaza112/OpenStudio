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
    
    @abstractmethod
    def execute(self, **kwargs) -> ToolResult:
        """Execute the tool with given parameters"""
        pass
    
    def validate_inputs(self, **kwargs) -> bool:
        """Validate input parameters"""
        return True
    
    def get_info(self) -> Dict[str, Any]:
        """Get tool information"""
        return {
            "name": self.name,
            "provider": self.provider,
            "cost_per_call": self.cost_per_call,
            "requires_api_key": self.requires_api_key,
            "capabilities": self.capabilities,
        }
    
    def _check_api_key(self) -> bool:
        """Check if API key is available"""
        if not self.requires_api_key:
            return True
        
        import os
        env_key = f"{self.provider.upper()}_API_KEY"
        return os.getenv(env_key) is not None
