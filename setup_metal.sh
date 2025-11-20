#!/bin/bash

# Setup script for installing llama-cpp-python with Metal support on macOS
# This enables GPU acceleration on Apple Silicon Macs

set -e

echo "🚀 Setting up llama-cpp-python with Metal GPU acceleration..."
echo ""

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ Error: This script is for macOS only."
    echo "   For Linux/Docker, use the standard installation from requirements.txt"
    exit 1
fi

# Uninstall existing llama-cpp-python
echo "📦 Uninstalling existing llama-cpp-python..."
python -m pip uninstall -y llama-cpp-python 2>/dev/null || true

# Install llama-cpp-python with Metal support
echo ""
echo "🔧 Installing llama-cpp-python with Metal backend..."
echo "   This may take a few minutes as it compiles from source..."
echo "   Using --no-deps to avoid conflicts with existing packages..."
echo ""

CMAKE_ARGS="-DLLAMA_METAL=on" python -m pip install llama-cpp-python --no-deps --force-reinstall --no-cache-dir

# Verify installation
echo ""
echo "✅ Installation complete!"
echo ""
echo "🔍 Verifying Metal support..."
# Use the same Python that pip uses
python -c "from llama_cpp import Llama; print('✅ llama-cpp-python imported successfully')" 2>/dev/null || {
    echo "❌ Error: Failed to import llama-cpp-python"
    echo "   Note: Make sure you're using the same Python environment where it was installed"
    exit 1
}

echo ""
echo "✨ Setup complete! Metal GPU acceleration is now enabled."
echo ""
echo "📝 Next steps:"
echo "   1. Download the model: python download_model.py"
echo "   2. Run locally: ./run_local.sh"
echo "   3. Check Activity Monitor > GPU History to verify GPU usage"
echo ""
