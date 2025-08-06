#!/bin/bash

# IoT Lab Setup Script - ENEB341
# This script helps set up the Python environment for the IoT lab exercise

echo "=== IoT Lab Environment Setup - ENEB341 ==="
echo "Setting up Python environment for MQTT and data visualization..."
echo ""

# Check if Python is installed
echo "🔍 Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
    PIP_CMD="pip3"
    echo "✅ Python3 found: $(python3 --version)"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
    PIP_CMD="pip"
    echo "✅ Python found: $(python --version)"
else
    echo "❌ Python not found! Please install Python 3.8+ first."
    echo "Visit: https://www.python.org/downloads/"
    exit 1
fi

echo ""

# Check Python version
echo "🔍 Checking Python version compatibility..."
PYTHON_VERSION=$($PYTHON_CMD -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
MIN_VERSION="3.8"

if [[ "$(printf '%s\n' "$MIN_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" = "$MIN_VERSION" ]]; then
    echo "✅ Python version $PYTHON_VERSION is compatible (>= 3.8)"
else
    echo "⚠️  Python version $PYTHON_VERSION may not be fully compatible. Recommended: >= 3.8"
fi

echo ""

# Upgrade pip
echo "📦 Upgrading pip to latest version..."
$PIP_CMD install --upgrade pip
echo ""

# Install required packages
echo "📦 Installing required Python packages..."
if [ -f "requirements.txt" ]; then
    echo "Found requirements.txt file, installing packages..."
    $PIP_CMD install -r requirements.txt
else
    echo "No requirements.txt found, installing packages individually..."
    $PIP_CMD install paho-mqtt pandas plotly streamlit numpy matplotlib seaborn
fi

echo ""

# Verify installations
echo "🔍 Verifying package installations..."

check_package() {
    if $PYTHON_CMD -c "import $1" &> /dev/null; then
        VERSION=$($PYTHON_CMD -c "import $1; print(getattr($1, '__version__', 'unknown'))" 2>/dev/null)
        echo "✅ $1 (version: $VERSION)"
        return 0
    else
        echo "❌ $1 - installation failed"
        return 1
    fi
}

FAILED_PACKAGES=0

# Check core packages
check_package "paho.mqtt.client" || ((FAILED_PACKAGES++))
check_package "pandas" || ((FAILED_PACKAGES++))
check_package "plotly" || ((FAILED_PACKAGES++))
check_package "streamlit" || ((FAILED_PACKAGES++))
check_package "numpy" || ((FAILED_PACKAGES++))

echo ""

# Test MQTT connectivity (basic)
echo "🔍 Testing basic MQTT client functionality..."
$PYTHON_CMD -c "
import paho.mqtt.client as mqtt
import time

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print('✅ MQTT client creation successful')
    else:
        print(f'❌ MQTT client creation failed: {rc}')

try:
    client = mqtt.Client()
    client.on_connect = on_connect
    print('✅ MQTT client library working correctly')
except Exception as e:
    print(f'❌ MQTT client library error: {e}')
"

echo ""

# Test Streamlit
echo "🔍 Testing Streamlit installation..."
if command -v streamlit &> /dev/null; then
    echo "✅ Streamlit command available"
    # Test if streamlit can import properly
    $PYTHON_CMD -c "
try:
    import streamlit as st
    print('✅ Streamlit import successful')
except Exception as e:
    print(f'❌ Streamlit import failed: {e}')
"
else
    echo "❌ Streamlit command not found in PATH"
    ((FAILED_PACKAGES++))
fi

echo ""

# Summary
echo "=== Setup Summary ==="
if [ $FAILED_PACKAGES -eq 0 ]; then
    echo "🎉 All packages installed successfully!"
    echo ""
    echo "📋 Next Steps:"
    echo "1. Update MQTT broker credentials in the Python scripts"
    echo "2. If using Arduino: Install Arduino IDE and required libraries"
    echo "3. Run the lab exercises according to the instructions"
    echo ""
    echo "🚀 To start the Streamlit visualization:"
    echo "   streamlit run mqtt_subscriber_visualization.py"
    echo ""
    echo "🚀 To run the Python MQTT publisher simulation:"
    echo "   python3 mqtt_publisher_simulation.py"
else
    echo "⚠️  Setup completed with $FAILED_PACKAGES failed package(s)"
    echo ""
    echo "🔧 Troubleshooting tips:"
    echo "- Try running: pip install --user [package_name]"
    echo "- Check if you're using the correct Python environment"
    echo "- On some systems, use 'pip3' instead of 'pip'"
    echo "- Consider using a virtual environment:"
    echo "  python3 -m venv iot_lab_env"
    echo "  source iot_lab_env/bin/activate  # Linux/Mac"
    echo "  iot_lab_env\\Scripts\\activate     # Windows"
fi

echo ""
echo "📚 For help and documentation, refer to:"
echo "- Lab Exercise Document: IoT_Lab_Exercise_Document.md"
echo "- TA Notes: TA_Notes_and_Evaluation_Guide.md"
echo "- Implementation Plan: Implementation_Plan_and_Setup.md"

echo ""
echo "=== Setup Complete ==="
