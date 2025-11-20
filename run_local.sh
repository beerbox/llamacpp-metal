#!/bin/bash

# Convenience script for running the application locally with GPU acceleration

set -e

echo "🚀 Starting FastAPI application with GPU acceleration..."
echo ""

# Check if model exists
MODEL_PATH="models/openai_gpt-oss-20b-Q4_0.gguf"
if [ ! -f "$MODEL_PATH" ]; then
    echo "❌ Model not found at $MODEL_PATH"
    echo "   Please run: python download_model.py"
    exit 1
fi

# Check if llama-cpp-python is installed
python -c "from llama_cpp import Llama" 2>/dev/null || {
    echo "❌ llama-cpp-python not found"
    echo "   Please run: ./setup_metal.sh"
    exit 1
}

echo "✅ Model found"
echo "✅ llama-cpp-python installed"
echo ""
echo "📊 Monitor GPU usage in Activity Monitor > Window > GPU History"
echo ""

# Run the application
python main.py
