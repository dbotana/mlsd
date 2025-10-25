#!/bin/bash
# Quick Setup Script for Psychedelic LLM MVP

echo "=================================="
echo "Psychedelic LLM MVP - Quick Setup"
echo "=================================="
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 not found"
    echo "   Install Python 3.8+ first"
    exit 1
fi

echo "✓ Python 3 found"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -q anthropic

if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed"
else
    echo "❌ Error installing dependencies"
    exit 1
fi

# Check for API key
echo ""
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "⚠  ANTHROPIC_API_KEY not set"
    echo ""
    echo "To set your API key, run:"
    echo "  export ANTHROPIC_API_KEY='your-key-here'"
    echo ""
    echo "Get an API key at: https://console.anthropic.com/"
    echo ""
else
    echo "✓ ANTHROPIC_API_KEY found"
fi

# Make scripts executable
chmod +x psychedelic_llm_mvp.py quick_example.py analyze_results.py 2>/dev/null

echo ""
echo "=================================="
echo "Setup Complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Set API key (if not done):"
echo "   export ANTHROPIC_API_KEY='your-key-here'"
echo ""
echo "2. Run quick example:"
echo "   python quick_example.py"
echo ""
echo "3. Run full experiment:"
echo "   python psychedelic_llm_mvp.py"
echo ""
echo "4. Analyze results:"
echo "   python analyze_results.py"
echo ""
echo "See README.md for full documentation"
echo ""
