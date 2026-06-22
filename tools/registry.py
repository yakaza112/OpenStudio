"""Tool registry for OpenStudio"""

import os
import importlib
from pathlib import Path
from typing import Any, Dict, List, Optional, Type
from dataclasses import dataclass

from .base import BaseTool


@dataclass
class ToolScore:
    """Score for a tool selection"""
    tool_name: str
    provider: str
    score: float
    breakdown: Dict[str, float]
    reason: str


class ToolRegistry:
    """Auto-discovers and manages all tools"""
    
    def __init__(self):
        self.tools: Dict[str, BaseTool] = {}
        self.tools_by_capability: Dict[str, List[str]] = {}
    
    def discover(self):
        """Auto-discover all tools in the tools directory"""
        tools_dir = Path(__file__).parent
        
        for subdir in tools_dir.iterdir():
            if subdir.is_dir() and not subdir.name.startswith('_'):
                for py_file in subdir.glob("*.py"):
                    if py_file.name.startswith('_'):
                        continue
                    
                    module_name = py_file.stem
                    try:
                        module = importlib.import_module(
                            f".{subdir.name}.{module_name}",
                            package="tools"
                        )
                        
                        # Find BaseTool subclasses
                        for attr_name in dir(module):
                            attr = getattr(module, attr_name)
                            if (isinstance(attr, type) and 
                                issubclass(attr, BaseTool) and 
                                attr != BaseTool):
                                
                                tool_instance = attr()
                                self.register(tool_instance)
                    
                    except Exception as e:
                        print(f"Failed to load {py_file}: {e}")
    
    def register(self, tool: BaseTool):
        """Register a tool"""
        key = f"{tool.provider}_{tool.name}".lower()
        self.tools[key] = tool
        
        # Index by capability
        for cap in tool.capabilities:
            if cap not in self.tools_by_capability:
                self.tools_by_capability[cap] = []
            self.tools_by_capability[cap].append(key)
    
    def get_tool(self, name: str) -> Optional[BaseTool]:
        """Get a tool by name"""
        return self.tools.get(name.lower())
    
    def get_tools_for_capability(self, capability: str) -> List[BaseTool]:
        """Get all tools that have a specific capability"""
        tool_keys = self.tools_by_capability.get(capability, [])
        return [self.tools[k] for k in tool_keys if k in self.tools]
    
    def select(
        self,
        capability: str,
        context: Dict[str, Any]
    ) -> Optional[BaseTool]:
        """Select the best tool for a capability using scored selection"""
        tools = self.get_tools_for_capability(capability)
        if not tools:
            return None
        
        scores = []
        for tool in tools:
            score = self._score_tool(tool, context)
            scores.append(score)
        
        # Sort by score descending
        scores.sort(key=lambda x: x.score, reverse=True)
        
        # Return best tool
        if scores:
            return self.tools[scores[0].tool_name]
        return None
    
    def _score_tool(self, tool: BaseTool, context: Dict) -> ToolScore:
        """Score a tool across 7 dimensions"""
        breakdown = {}
        
        # Task fit (30%) - does the tool match the task?
        task_keywords = context.get("task", "").lower()
        tool_caps = [c.lower() for c in tool.capabilities]
        task_match = sum(1 for kw in task_keywords.split() if any(kw in cap for cap in tool_caps))
        breakdown["task_fit"] = min(task_match / 3, 1.0) * 30
        
        # Output quality (20%) - provider reputation
        quality_map = {
            "suno": 0.9, "udio": 0.85, "musicgen": 0.7,
            "elevenlabs": 0.95, "google": 0.8, "local": 0.7
        }
        breakdown["quality"] = quality_map.get(tool.provider, 0.7) * 20
        
        # Control features (15%) - how much control does the tool offer?
        control = len(tool.capabilities) / 10  # More caps = more control
        breakdown["control"] = min(control, 1.0) * 15
        
        # Reliability (15%) - is the tool stable?
        breakdown["reliability"] = 0.8 * 15  # Default, could track historical
        
        # Cost efficiency (10%) - how cheap?
        budget = context.get("budget", 1.0)
        if tool.cost_per_call == 0:
            breakdown["cost"] = 1.0 * 10  # Free = best
        else:
            cost_ratio = min(budget / tool.cost_per_call, 1.0)
            breakdown["cost"] = cost_ratio * 10
        
        # Latency (5%) - how fast?
        latency_map = {"local": 0.9, "cloud": 0.6, "api": 0.5}
        breakdown["latency"] = latency_map.get(tool.provider, 0.7) * 5
        
        # Continuity (5%) - does it work with previous outputs?
        breakdown["continuity"] = 0.8 * 5  # Default
        
        total_score = sum(breakdown.values())
        
        return ToolScore(
            tool_name=f"{tool.provider}_{tool.name}".lower(),
            provider=tool.provider,
            score=total_score,
            breakdown=breakdown,
            reason=f"Scored {total_score:.1f}/100"
        )
    
    def list_tools(self) -> List[Dict]:
        """List all registered tools"""
        return [tool.get_info() for tool in self.tools.values()]
    
    def list_capabilities(self) -> List[str]:
        """List all available capabilities"""
        return list(self.tools_by_capability.keys())
    
    def support_envelope(self) -> Dict[str, Any]:
        """Get complete support envelope"""
        return {
            "tools": self.list_tools(),
            "capabilities": self.list_capabilities(),
            "total_tools": len(self.tools),
        }
    
    def capability_catalog(self) -> Dict[str, Any]:
        """Get capabilities grouped by type (OpenMontage-style)"""
        catalog = {}
        for cap, tool_keys in self.tools_by_capability.items():
            tools = [self.tools[k] for k in tool_keys if k in self.tools]
            configured = sum(1 for t in tools if t.status == "available")
            catalog[cap] = {
                "configured": configured,
                "total": len(tools),
                "tools": [t.get_info() for t in tools]
            }
        return catalog
    
    def provider_catalog(self) -> Dict[str, Any]:
        """Get tools grouped by provider"""
        catalog = {}
        for tool in self.tools.values():
            provider = tool.provider
            if provider not in catalog:
                catalog[provider] = []
            catalog[provider].append(tool.get_info())
        return catalog
    
    def provider_menu_summary(self) -> Dict[str, Any]:
        """Human-readable capability summary (OpenMontage-style)"""
        summary = {
            "capabilities": [],
            "setup_offers": [],
            "runtime_warnings": []
        }
        
        for cap, tool_keys in self.tools_by_capability.items():
            tools = [self.tools[k] for k in tool_keys if k in self.tools]
            configured = sum(1 for t in tools if t.status == "available")
            total = len(tools)
            
            summary["capabilities"].append({
                "name": cap,
                "configured": configured,
                "total": total,
                "providers": [t.provider for t in tools]
            })
            
            # Find tools that could be enabled
            for tool in tools:
                if tool.status != "available" and tool.install_instructions:
                    summary["setup_offers"].append({
                        "tool": tool.name,
                        "provider": tool.provider,
                        "capability": cap,
                        "instructions": tool.install_instructions
                    })
        
        return summary


# Global registry instance
registry = ToolRegistry()
