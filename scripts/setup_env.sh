#!/bin/bash
# Environment Setup Script for Linux/Mac

echo "============================================================"
echo "AgroAI Pro - Environment Setup"
echo "============================================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

# Run Python setup script
python3 scripts/setup_env.py
