#!/bin/bash
# Setup script for Social Media Agent

echo "=========================================="
echo "Social Media Agent - Setup Script"
echo "=========================================="
echo ""

# Check Python version
echo "Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d ' ' -f 2 | cut -d '.' -f 1,2)
echo "Python version: $PYTHON_VERSION"

# Check pip
echo "Checking pip..."
if ! command -v pip3 &> /dev/null; then
    echo "Installing pip..."
    python3 -m ensurepip --upgrade
fi

# Create virtual environment (optional but recommended)
echo ""
read -p "Create virtual environment? (recommended) [y/N] " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Virtual environment created and activated"
fi

# Install dependencies
echo ""
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

# Check FFmpeg
echo ""
echo "Checking FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    echo "Warning: FFmpeg is not installed"
    echo "FFmpeg is required for video processing"
    echo ""
    echo "Install FFmpeg:"
    echo "  Ubuntu/Debian: sudo apt-get install ffmpeg"
    echo "  macOS: brew install ffmpeg"
    echo "  Windows: Download from ffmpeg.org"
else
    echo "FFmpeg is installed: $(ffmpeg -version | head -n 1)"
fi

# Create directories
echo ""
echo "Creating directories..."
mkdir -p output assets logs config

# Setup .env file
echo ""
if [ ! -f "config/.env" ]; then
    echo "Creating .env file from template..."
    cp config/.env.example config/.env
    echo "Please edit config/.env with your credentials"
else
    echo ".env file already exists"
fi

# Make agent.py executable
chmod +x agent.py

# Final instructions
echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Edit config/.env with your credentials"
echo "2. Set up platform API credentials:"
echo "   - YouTube: Download credentials from Google Cloud Console"
echo "   - Instagram: Add username/password to .env"
echo "   - TikTok: Add username/password to .env"
echo ""
echo "3. Check configuration:"
echo "   python3 agent.py --config-status"
echo ""
echo "4. Run the agent:"
echo "   python3 agent.py --mode once"
echo ""
echo "For more information, see README.md"
echo ""
