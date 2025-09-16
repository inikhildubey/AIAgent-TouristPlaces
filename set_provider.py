#!/usr/bin/env python3
"""
Script to set default LLM provider
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'Agents'))

from Agents.config import AgentConfig

def main():
    config = AgentConfig()
    
    # Show current providers
    print("Available providers:")
    providers = config.list_available_providers()
    for name, configured in providers.items():
        status = "✅" if configured else "❌"
        current = " (current)" if name == config.config['default_provider'] else ""
        print(f"  {name}: {status}{current}")
    
    # Get user choice
    print(f"\nCurrent default: {config.config['default_provider']}")
    new_provider = input("Enter new default provider: ").strip().lower()
    
    try:
        config.set_default_provider(new_provider)
        print(f"✅ Default provider set to: {new_provider}")
    except ValueError as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()