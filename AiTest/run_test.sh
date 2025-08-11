#!/bin/bash
set -e

# Check if a problem directory was provided
if [ -z "$1" ]; then
  echo "Usage: $0 <problem-directory>"
  exit 1
fi

PROBLEM_DIR="$1"

# Check if problem directory exists
if [ ! -d "$PROBLEM_DIR" ]; then
  echo "Error: Problem directory '$PROBLEM_DIR' does not exist."
  exit 1
fi

# Create venv if missing
if [ ! -d "venv" ]; then
  python -m venv venv
fi

# Activate venv (handle Git Bash on Windows and Unix)
if [ -f "venv/bin/activate" ]; then
  source venv/bin/activate
else
  source venv/Scripts/activate
fi

# Install deps
pip install -r requirements.txt

# Run agent
python agent.py "$PROBLEM_DIR" 