#!/bin/bash
# Setup environment script

set -e

echo "Setting up Supply Chain MLOps environment..."

# Create Python virtual environment
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate || . venv/Scripts/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create necessary directories
echo "Creating necessary directories..."
mkdir -p logs data/raw data/processed data/features
mkdir -p models/registry
mkdir -p configs

# Setup git hooks
echo "Setting up git hooks..."
pre-commit install

# Initialize DVC
echo "Initializing DVC..."
dvc init --no-scm 2>/dev/null || true

echo "Environment setup complete!"
echo "To activate the environment, run: source venv/bin/activate"
