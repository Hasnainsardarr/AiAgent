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

# Build Docker image (requires Docker Desktop running)
echo "Building Docker image..."
docker build -t ai-agent-test .

# Run the agent in Docker
echo "Running agent for problem: $PROBLEM_DIR"
docker run --rm \
  ai-agent-test \
  python agent.py "$PROBLEM_DIR" 