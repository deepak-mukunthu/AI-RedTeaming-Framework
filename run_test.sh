#!/bin/bash
#
# MathTutor Security Test Launcher
#
# This script activates the virtual environment and runs the secure interactive test.
#

cd "$(dirname "$0")"

echo ""
echo "🛡️  MathTutor Security Assessment - Red Teaming Framework"
echo ""

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate venv
source venv/bin/activate

# Run the secure test
python tests/run_secure_test.py

# Deactivate
deactivate

echo ""
echo "Done!"
