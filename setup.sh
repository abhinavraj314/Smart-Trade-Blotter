#!/bin/bash
set -e

echo "Creating virtual environment in backend/venv..."
python3 -m venv backend/venv

echo "Activating virtual environment and upgrading pip..."
source backend/venv/bin/activate
pip install --upgrade pip

echo "Installing dependencies from backend/requirements.txt..."
pip install -r backend/requirements.txt

echo "Setup completed successfully."
