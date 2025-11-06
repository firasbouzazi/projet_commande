#!/bin/bash
# Run Federated RAG System

set -e

echo "🚀 Starting Federated RAG System..."

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Run ./setup.sh first"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Set PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Check if Ollama is running
if ! curl -s http://127.0.0.1:11434/api/tags > /dev/null 2>&1; then
    echo "⚠️  Warning: Ollama doesn't seem to be running"
    echo "   Start it with: ollama serve"
    echo ""
fi

# Check if databases are running
if ! docker-compose ps | grep -q "Up"; then
    echo "⚠️  Warning: Databases don't seem to be running"
    echo "   Start them with: docker-compose up -d"
    echo ""
fi

# Run Streamlit
echo "✅ Starting Streamlit UI..."
echo "   Open http://localhost:8501 in your browser"
echo ""
streamlit run src/ui/streamlit_app.py
