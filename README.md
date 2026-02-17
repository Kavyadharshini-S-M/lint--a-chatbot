# Daily Decision Companion

A lightweight, local AI chatbot designed to help you make everyday decisions through reasoning and trade-off analysis.

## Prerequisites

1. **Ollama**: You must have [Ollama](https://ollama.com/) installed and running on your specific system.
2. **Python**: Python 3.8 or higher.

## Setup

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Pull the Base Model**:
   ```bash
   ollama pull gemma3:1b
   ```

## Running the Companion

Simply run the main script. It will automatically attempt to create the custom `decision-companion` model from the `Modelfile` on the first run.

```bash
python main.py
```

## Customization

You can adjust the bot's behavior by editing the `Modelfile`:
- **System Prompt**: Change how the bot acts.
- **Parameters**: Adjust `temperature` for more creative or more deterministic responses.
