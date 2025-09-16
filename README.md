# AI Tourist Agent 🤖🌍

An intelligent travel recommendation system powered by multiple Large Language Model (LLM) providers including OpenAI GPT, Anthropic Claude, and Google Gemini.

## What We Built

This project is an AI-powered tourist agent that provides personalized travel recommendations for destinations worldwide. The system is designed with a modular architecture that supports multiple LLM providers, allowing users to switch between different AI models for varied recommendation styles.

### Key Features

- **Multi-LLM Support**: Choose between OpenAI GPT, Anthropic Claude, Google Gemini, or local models
- **Personalized Recommendations**: Get tailored suggestions based on interests, budget, and trip duration  
- **Interactive CLI Interface**: Easy-to-use command-line interface with real-time provider switching
- **Comprehensive Travel Data**: Covers attractions, cultural sites, dining, and practical travel tips
- **Fallback System**: Gracefully handles missing data with fallback recommendations

### Technologies Used

- **Python 3.x**: Core programming language
- **OpenAI API**: For GPT model integration
- **Anthropic API**: For Claude model integration  
- **Google Generative AI**: For Gemini model integration
- **python-dotenv**: Environment variable management
- **Pydantic**: Data validation and settings management
- **Requests**: HTTP client for API calls

### Project Structure

```
Gen AI/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # Your API keys (create from .env.example)
├── tourist_agent.py       # Legacy tourist agent implementation
├── set_provider.py        # Provider configuration utility
├── Agents/                # Core agent framework
│   ├── __init__.py
│   ├── base_agent.py      # Base agent class
│   ├── config.py          # Configuration management
│   ├── llm_providers.py   # LLM provider implementations
│   └── tourist_agent.py   # AI-powered tourist agent
└── Envs/                  # Environment configurations
```

## How to Run

### Prerequisites

- Python 3.7 or higher
- API keys for at least one LLM provider (OpenAI, Anthropic, or Google)

### Installation

1. **Clone or download the project**
   ```bash
   cd "Gen AI"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env with your API keys
   nano .env  # or use your preferred editor
   ```

4. **Add your API keys to `.env` file**
   ```env
   # Add at least one API key
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here  
   GOOGLE_API_KEY=your_google_api_key_here
   
   # Set your preferred default provider
   DEFAULT_PROVIDER=openai  # or anthropic, google, local
   ```

### Running the Application

```bash
python main.py
```

### Usage Examples

1. **Basic Usage**
   ```
   🌍 Enter location: Paris
   ```

2. **Advanced Personalized Recommendations**
   ```
   🌍 Enter location: advanced
   Interests (e.g., history, food, nature, art): history, art, food
   Budget preference (budget/mid-range/luxury): mid-range
   Duration of visit (e.g., 1 day, weekend, week): weekend
   📍 Enter location for personalized recommendations:
   🌍 Location: Rome
   ```

3. **Switch LLM Provider**
   ```
   🌍 Enter location: switch
   🔄 Choose LLM provider:
     1. OpenAI
     2. Anthropic
     3. Google
   Enter choice (number or name): 2
   ```

### Available Commands

- **Location name**: Get AI-powered recommendations for any city or country
- **`advanced`**: Enter personalized recommendation mode with preferences
- **`switch`**: Change LLM provider during runtime
- **`quit`** or **`exit`**: Exit the application

### API Key Setup

#### OpenAI
1. Visit https://platform.openai.com/api-keys
2. Create a new API key
3. Add to `.env` as `OPENAI_API_KEY=your_key_here`

#### Anthropic
1. Visit https://console.anthropic.com/
2. Create an API key
3. Add to `.env` as `ANTHROPIC_API_KEY=your_key_here`

#### Google (Gemini)
1. Visit https://makersuite.google.com/app/apikey
2. Create an API key
3. Add to `.env` as `GOOGLE_API_KEY=your_key_here`

### Troubleshooting

- **"No configured providers"**: Make sure you have at least one valid API key in your `.env` file
- **API errors**: Check that your API keys are valid and have sufficient credits
- **Import errors**: Ensure all dependencies are installed with `pip install -r requirements.txt`
- **Permission errors**: Make sure the `.env` file has proper read permissions

### Example Output

```
🤖 Welcome to AI Tourist Agent!
Powered by multiple LLM providers for intelligent travel recommendations
============================================================

🔧 Available LLM Providers:
  • Openai: ✅ Ready
  • Anthropic: ✅ Ready  
  • Google: ❌ Not configured

🎯 Current provider: OpenAI

🚀 Tourist Agent initialized with OpenAI
Enter a city or country name to get AI-powered recommendations.
Type 'quit' to exit, 'switch' to change provider, 'advanced' for preferences.

🌍 Enter location: Tokyo

🔍 Getting AI recommendations for Tokyo...

🌍 AI Tourist Recommendations for Tokyo
🤖 Powered by: OpenAI
==================================================

1. Senso-ji Temple
   Type: Religious Site
   Rating: ⭐ 4.3/5.0
   Description: Ancient Buddhist temple in Asakusa

2. Tokyo Skytree  
   Type: Observation Deck
   Rating: ⭐ 4.2/5.0
   Description: Tallest tower in Japan with panoramic views
   
[... more recommendations ...]

==================================================
💡 Generated by TouristAgent using OpenAI
------------------------------------------------------------
```

This AI Tourist Agent demonstrates modern AI application development with clean architecture, multiple provider support, and user-friendly interaction patterns.