#!/bin/bash
# Setup script for Ollama models

echo "Pulling Ollama models..."

# Pull the main model for agents
ollama pull llama3.1:8b

# Alternative models you can use:
# ollama pull mistral:7b
# ollama pull codellama:13b
# ollama pull mixtral:8x7b

echo "Models ready! Available models:"
ollama list
