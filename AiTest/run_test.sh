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

# Check if we have the ANTHROPIC_API_KEY environment variable
if [ -z "$ANTHROPIC_API_KEY" ]; then
  # Check if we have a .env file
  if [ -f ".env" ]; then
    echo "Loading ANTHROPIC_API_KEY from .env file..."
    export $(grep -v '^#' .env | xargs)
  else
    echo "Error: ANTHROPIC_API_KEY environment variable not set and no .env file found."
    echo "Please set ANTHROPIC_API_KEY in your environment or create a .env file."
    exit 1
  fi
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
  echo "Creating virtual environment..."
  python -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install anthropic

# Run the agent
echo "Running agent for problem: $PROBLEM_DIR"
python agent.py "$PROBLEM_DIR" 