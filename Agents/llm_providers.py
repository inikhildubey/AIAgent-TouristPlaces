"""
LLM Provider implementations for different AI services
"""

import os
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any


class LLMProvider(ABC):
    """Abstract base class for LLM providers"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.provider_name = self.__class__.__name__
        
    @abstractmethod
    def generate_response(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        """Generate response from the LLM"""
        pass
    
    @abstractmethod
    def is_configured(self) -> bool:
        """Check if the provider is properly configured"""
        pass


class OpenAIProvider(LLMProvider):
    """OpenAI GPT provider"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-3.5-turbo"):
        super().__init__(api_key or os.getenv("OPENAI_API_KEY"))
        self.model = model
        self.provider_name = "OpenAI"
        
    def generate_response(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        if not self.is_configured():
            return "Error: OpenAI API key not configured"
            
        try:
            import openai
            
            client = openai.OpenAI(api_key=self.api_key)
            
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            response = client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=kwargs.get("max_tokens", 1000),
                temperature=kwargs.get("temperature", 0.7)
            )
            
            return response.choices[0].message.content
            
        except ImportError:
            return "Error: openai package not installed. Run: pip install openai"
        except Exception as e:
            return f"Error calling OpenAI API: {str(e)}"
    
    def is_configured(self) -> bool:
        return self.api_key is not None


class AnthropicProvider(LLMProvider):
    """Anthropic Claude provider"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "claude-3-sonnet-20240229"):
        super().__init__(api_key or os.getenv("ANTHROPIC_API_KEY"))
        self.model = model
        self.provider_name = "Anthropic"
        
    def generate_response(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        if not self.is_configured():
            return "Error: Anthropic API key not configured"
            
        try:
            import anthropic
            
            client = anthropic.Anthropic(api_key=self.api_key)
            
            messages = [{"role": "user", "content": prompt}]
            
            response = client.messages.create(
                model=self.model,
                max_tokens=kwargs.get("max_tokens", 1000),
                system=system_prompt or "",
                messages=messages
            )
            
            return response.content[0].text
            
        except ImportError:
            return "Error: anthropic package not installed. Run: pip install anthropic"
        except Exception as e:
            return f"Error calling Anthropic API: {str(e)}"
    
    def is_configured(self) -> bool:
        return self.api_key is not None


class GoogleProvider(LLMProvider):
    """Google Gemini provider"""
    
    def __init__(self, api_key: Optional[str] = None, model: str = "gemini-1.5-flash"):
        super().__init__(api_key or os.getenv("GOOGLE_API_KEY"))
        self.model = model
        self.provider_name = "Google"
        
    def generate_response(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        if not self.is_configured():
            return "Error: Google API key not configured"
            
        try:
            import google.generativeai as genai
            
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(self.model)
            
            full_prompt = prompt
            if system_prompt:
                full_prompt = f"System: {system_prompt}\n\nUser: {prompt}"
            
            response = model.generate_content(full_prompt)
            return response.text
            
        except ImportError:
            return "Error: google-generativeai package not installed. Run: pip install google-generativeai"
        except Exception as e:
            return f"Error calling Google API: {str(e)}"
    
    def is_configured(self) -> bool:
        return self.api_key is not None


class LocalProvider(LLMProvider):
    """Local/Offline provider using simple templates"""
    
    def __init__(self):
        super().__init__()
        self.provider_name = "Local"
        
    def generate_response(self, prompt: str, system_prompt: Optional[str] = None, **kwargs) -> str:
        """Simple template-based responses for demonstration"""
        prompt_lower = prompt.lower()
        
        # Simple keyword-based responses
        if any(word in prompt_lower for word in ["paris", "france"]):
            return "Paris is the capital of France, famous for the Eiffel Tower, Louvre Museum, and Notre-Dame Cathedral. It's known for its art, fashion, and cuisine."
        elif any(word in prompt_lower for word in ["london", "england", "uk"]):
            return "London is the capital of the UK, home to Big Ben, Tower of London, and Buckingham Palace. It's a global financial center with rich history."
        elif any(word in prompt_lower for word in ["tokyo", "japan"]):
            return "Tokyo is Japan's capital, featuring modern skyscrapers, traditional temples, and world-class cuisine. Must-visit spots include Shibuya, Senso-ji Temple, and Tokyo Skytree."
        elif any(word in prompt_lower for word in ["new york", "nyc"]):
            return "New York City is famous for Times Square, Central Park, Statue of Liberty, and Broadway shows. It's a cultural and financial hub."
        elif any(word in prompt_lower for word in ["boston"]):
            return "Boston is a historic American city known for the Freedom Trail, USS Constitution, Harvard University, MIT, Boston Tea Party Ships, and Fenway Park. Don't miss the North End for Italian food and Boston Common for a peaceful walk."
        elif any(word in prompt_lower for word in ["rome", "italy"]):
            return "Rome, the Eternal City, offers the Colosseum, Vatican City, Trevi Fountain, Roman Forum, and Pantheon. It's a perfect blend of ancient history and modern Italian culture."
        elif any(word in prompt_lower for word in ["barcelona", "spain"]):
            return "Barcelona features Gaudí's architecture including Sagrada Familia and Park Güell, Gothic Quarter, Las Ramblas, and beautiful Mediterranean beaches."
        elif any(word in prompt_lower for word in ["sydney", "australia"]):
            return "Sydney is famous for the Opera House, Harbour Bridge, Bondi Beach, The Rocks district, and Royal Botanic Gardens. Great for both city exploration and beach activities."
        else:
            return f"Here are some general tourist recommendations for {prompt.title()}:\n\n1. Visit the main city center and historic district\n2. Try local cuisine and traditional restaurants\n3. Explore museums and cultural sites\n4. Check out parks and natural attractions\n5. Look for unique local markets or shopping areas\n\nNote: This is a basic local response. For detailed, AI-powered recommendations, please configure an LLM provider (OpenAI, Anthropic, or Google) in your .env file."
    
    def is_configured(self) -> bool:
        return True