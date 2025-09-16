"""
Base Agent class for all AI agents
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from .llm_providers import LLMProvider


class BaseAgent(ABC):
    """Base class for all AI agents"""
    
    def __init__(self, llm_provider: LLMProvider, name: str = "BaseAgent"):
        self.llm_provider = llm_provider
        self.name = name
        self.conversation_history = []
        
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Return the system prompt for this agent"""
        pass
    
    @abstractmethod
    def process_request(self, user_input: str, **kwargs) -> Dict[str, Any]:
        """Process user request and return structured response"""
        pass
    
    def generate_response(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Generate response using the LLM provider"""
        if system_prompt is None:
            system_prompt = self.get_system_prompt()
            
        try:
            response = self.llm_provider.generate_response(
                prompt=prompt,
                system_prompt=system_prompt
            )
            
            # Store conversation history
            self.conversation_history.append({
                "user": prompt,
                "assistant": response,
                "provider": self.llm_provider.provider_name
            })
            
            return response
            
        except Exception as e:
            error_msg = f"Error generating response: {str(e)}"
            return error_msg
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history.clear()
    
    def get_history(self) -> list:
        """Get conversation history"""
        return self.conversation_history.copy()