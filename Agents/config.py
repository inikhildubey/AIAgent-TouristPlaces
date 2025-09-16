"""
Configuration management for AI agents
"""

import os
from typing import Dict, Any, Optional
from .llm_providers import LLMProvider, OpenAIProvider, AnthropicProvider, GoogleProvider, LocalProvider


class AgentConfig:
    """Configuration manager for AI agents"""
    
    def __init__(self, config_file: Optional[str] = None):
        self.config_file = config_file
        self.providers = {}
        self._load_default_config()
    
    def _load_default_config(self):
        """Load default configuration"""
        # Read default provider from environment variable
        default_provider = os.getenv("DEFAULT_PROVIDER", "local").lower()
        
        self.config = {
            "default_provider": default_provider,
            "providers": {
                "openai": {
                    "model": "gpt-3.5-turbo",
                    "max_tokens": 1000,
                    "temperature": 0.7
                },
                "anthropic": {
                    "model": "claude-3-sonnet-20240229",
                    "max_tokens": 1000
                },
                "google": {
                    "model": "gemini-1.5-flash",
                    "max_tokens": 1000
                },
                "local": {
                    "enabled": True
                }
            }
        }
    
    def get_provider(self, provider_name: str = None) -> LLMProvider:
        """Get configured LLM provider"""
        
        if provider_name is None:
            provider_name = self.config.get("default_provider", "local")
        
        provider_name = provider_name.lower()
        
        # Return cached provider if available
        if provider_name in self.providers:
            return self.providers[provider_name]
        
        # Create new provider
        if provider_name == "openai":
            provider = OpenAIProvider(
                model=self.config["providers"]["openai"]["model"]
            )
        elif provider_name == "anthropic":
            provider = AnthropicProvider(
                model=self.config["providers"]["anthropic"]["model"]
            )
        elif provider_name == "google":
            provider = GoogleProvider(
                model=self.config["providers"]["google"]["model"]
            )
        elif provider_name == "local":
            provider = LocalProvider()
        else:
            raise ValueError(f"Unknown provider: {provider_name}")
        
        # Cache the provider
        self.providers[provider_name] = provider
        return provider
    
    def list_available_providers(self) -> Dict[str, bool]:
        """List all available providers and their configuration status"""
        
        providers_status = {}
        
        for provider_name in self.config["providers"].keys():
            try:
                provider = self.get_provider(provider_name)
                providers_status[provider_name] = provider.is_configured()
            except Exception:
                providers_status[provider_name] = False
        
        return providers_status
    
    def set_default_provider(self, provider_name: str):
        """Set the default provider"""
        
        if provider_name.lower() not in self.config["providers"]:
            raise ValueError(f"Unknown provider: {provider_name}")
        
        self.config["default_provider"] = provider_name.lower()
    
    def get_provider_config(self, provider_name: str) -> Dict[str, Any]:
        """Get configuration for a specific provider"""
        
        provider_name = provider_name.lower()
        if provider_name not in self.config["providers"]:
            raise ValueError(f"Unknown provider: {provider_name}")
        
        return self.config["providers"][provider_name].copy()
    
    def update_provider_config(self, provider_name: str, config_updates: Dict[str, Any]):
        """Update configuration for a specific provider"""
        
        provider_name = provider_name.lower()
        if provider_name not in self.config["providers"]:
            raise ValueError(f"Unknown provider: {provider_name}")
        
        self.config["providers"][provider_name].update(config_updates)
        
        # Clear cached provider to force recreation with new config
        if provider_name in self.providers:
            del self.providers[provider_name]