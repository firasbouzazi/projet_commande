#!/bin/bash
# Setup script for Federated RAG System

echo "Setting up Federated RAG System..."

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Install package in editable mode
echo "Installing package..."
pip install -e .

# Create necessary directories
echo "Creating directories..."
mkdir -p data/sample_schemas data/example_queries data/vector_index data/demo_results logs

# Copy env file 
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
fi

echo ""
echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Install Ollama: brew install ollama"
echo "3. Pull a model: ollama pull llama3.1:8b"
echo "4. Start services: docker-compose up -d"
echo "5. Run the UI: streamlit run src/ui/streamlit_app.py"
