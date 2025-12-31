#!/bin/bash
# Phase B Installation Script
# Installs system dependencies and Python packages for voice input

set -e  # Exit on error

echo "=================================="
echo "Phase B Installation - Voice Input"
echo "=================================="
echo ""

# Detect OS
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Detected: Linux"

    # Check for apt (Debian/Ubuntu)
    if command -v apt-get &> /dev/null; then
        echo "Installing system dependencies via apt..."
        sudo apt-get update
        sudo apt-get install -y portaudio19-dev ffmpeg python3-dev

    # Check for pacman (Arch)
    elif command -v pacman &> /dev/null; then
        echo "Installing system dependencies via pacman..."
        sudo pacman -S --noconfirm portaudio ffmpeg

    # Check for dnf (Fedora)
    elif command -v dnf &> /dev/null; then
        echo "Installing system dependencies via dnf..."
        sudo dnf install -y portaudio-devel ffmpeg python3-devel

    else
        echo "Warning: Unsupported package manager. Please install manually:"
        echo "  - portaudio (development files)"
        echo "  - ffmpeg"
        echo "  - python3 development files"
    fi

elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Detected: macOS"

    # Check for Homebrew
    if command -v brew &> /dev/null; then
        echo "Installing system dependencies via Homebrew..."
        brew install portaudio ffmpeg
    else
        echo "Error: Homebrew not found. Please install from https://brew.sh"
        exit 1
    fi

else
    echo "Warning: Unsupported OS ($OSTYPE)"
    echo "Please install manually:"
    echo "  - portaudio"
    echo "  - ffmpeg"
fi

echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "Creating audio directory..."
mkdir -p data/audio

echo ""
echo "Testing microphone access..."
python -c "import pyaudio; pa = pyaudio.PyAudio(); print(f'✓ Audio devices detected: {pa.get_device_count()}'); pa.terminate()" || {
    echo "✗ Microphone test failed. Please check your audio setup."
    exit 1
}

echo ""
echo "=================================="
echo "✓ Phase B Installation Complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Run: python main.py"
echo "2. Select [1] Start New Interview"
echo "3. Choose [V] for voice input when prompted"
echo ""
echo "Note: First voice input will download Whisper 'base' model (~140MB)"
echo ""
echo "For troubleshooting, see: PHASE_B_SETUP.md"
