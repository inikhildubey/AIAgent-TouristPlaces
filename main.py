#!/usr/bin/env python3

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the Agents directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'Agents'))

from Agents.config import AgentConfig
from Agents.tourist_agent import TouristAgent


def display_welcome():
    """Display welcome message and available providers"""
    print("🤖 Welcome to AI Tourist Agent!")
    print("Powered by multiple LLM providers for intelligent travel recommendations")
    print("=" * 60)


def display_providers(config: AgentConfig):
    """Display available LLM providers and their status"""
    providers = config.list_available_providers()
    
    print("\n🔧 Available LLM Providers:")
    for provider, is_configured in providers.items():
        status = "✅ Ready" if is_configured else "❌ Not configured"
        print(f"  • {provider.title()}: {status}")
    
    print(f"\n🎯 Current provider: {config.config['default_provider'].title()}")


def get_provider_choice(config: AgentConfig) -> str:
    """Let user choose LLM provider"""
    providers = config.list_available_providers()
    available_providers = [name for name, configured in providers.items() if configured]
    default_provider = config.config['default_provider']
    
    # If default provider is configured, use it automatically
    if default_provider in available_providers:
        return default_provider
    
    # If only one provider available, use it
    if len(available_providers) == 1:
        return available_providers[0]
    
    # If multiple providers and default not available, let user choose
    print(f"\n🔄 Choose LLM provider (default provider '{default_provider}' not configured):")
    for i, provider in enumerate(available_providers, 1):
        print(f"  {i}. {provider.title()}")
    
    while True:
        choice = input("\nEnter choice (number or name): ").strip()
        
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(available_providers):
                return available_providers[idx]
        
        choice_lower = choice.lower()
        if choice_lower in available_providers:
            return choice_lower
        
        print("❌ Invalid choice. Please try again.")


def get_advanced_preferences():
    """Get user preferences for personalized recommendations"""
    print("\n🎨 Optional: Customize your recommendations")
    
    interests = input("Interests (e.g., history, food, nature, art): ").strip()
    budget = input("Budget preference (budget/mid-range/luxury): ").strip()
    duration = input("Duration of visit (e.g., 1 day, weekend, week): ").strip()
    
    return {
        "interests": [i.strip() for i in interests.split(",") if i.strip()],
        "budget": budget,
        "duration": duration
    }


def main():
    try:
        # Initialize configuration
        config = AgentConfig()
        
        # Display welcome and provider information
        display_welcome()
        display_providers(config)
        
        # Let user choose provider
        provider_name = get_provider_choice(config)
        provider = config.get_provider(provider_name)
        
        # Initialize the tourist agent
        agent = TouristAgent(provider)
        
        print(f"\n🚀 Tourist Agent initialized with {provider.provider_name}")
        print("Enter a city or country name to get AI-powered recommendations.")
        print("Type 'quit' to exit, 'switch' to change provider, 'advanced' for preferences.\n")
        
        while True:
            location = input("🌍 Enter location: ").strip()
            
            if location.lower() in ['quit', 'exit', 'q']:
                print("👋 Thank you for using AI Tourist Agent!")
                break
            
            if location.lower() == 'switch':
                provider_name = get_provider_choice(config)
                provider = config.get_provider(provider_name)
                agent = TouristAgent(provider)
                print(f"✅ Switched to {provider.provider_name}")
                continue
            
            if location.lower() == 'advanced':
                preferences = get_advanced_preferences()
                print("\n📍 Enter location for personalized recommendations:")
                location = input("🌍 Location: ").strip()
                
                if location:
                    print(f"\n🔍 Getting personalized recommendations for {location}...")
                    result = agent.get_recommendations_with_preferences(
                        location=location,
                        **preferences
                    )
                    formatted_response = agent.format_response(result)
                    print(formatted_response)
                    print("-" * 60)
                continue
            
            if not location:
                print("Please enter a valid location name.\n")
                continue
            
            print(f"\n🔍 Getting AI recommendations for {location}...")
            
            # Get recommendations from AI agent
            result = agent.process_request(location)
            formatted_response = agent.format_response(result)
            
            print(formatted_response)
            print("-" * 60)
            
    except KeyboardInterrupt:
        print("\n👋 Thank you for using AI Tourist Agent!")
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")
        print("Make sure you have the required dependencies installed:")
        print("pip install -r requirements.txt")


if __name__ == "__main__":
    main()