@echo off
echo === IoT Lab Environment Setup - ENEB341 ===
echo Setting up Python environment for MQTT and data visualization...
echo.

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    python3 --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo ❌ Python not found! Please install Python 3.8+ first.
        echo Visit: https://www.python.org/downloads/
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=python3
        set PIP_CMD=pip3
        echo ✅ Python3 found
    )
) else (
    set PYTHON_CMD=python
    set PIP_CMD=pip
    echo ✅ Python found
)

echo.

REM Upgrade pip
echo Upgrading pip to latest version...
%PIP_CMD% install --upgrade pip
echo.

REM Install required packages
echo Installing required Python packages...
if exist requirements.txt (
    echo Found requirements.txt file, installing packages...
    %PIP_CMD% install -r requirements.txt
) else (
    echo No requirements.txt found, installing packages individually...
    %PIP_CMD% install paho-mqtt pandas plotly streamlit numpy matplotlib seaborn
)

echo.

REM Verify installations
echo Verifying package installations...

%PYTHON_CMD% -c "
import sys

def check_package(package_name):
    try:
        module = __import__(package_name)
        version = getattr(module, '__version__', 'unknown')
        print(f'✅ {package_name} (version: {version})')
        return True
    except ImportError:
        print(f'❌ {package_name} - installation failed')
        return False

failed = 0
packages = ['paho.mqtt.client', 'pandas', 'plotly', 'streamlit', 'numpy']

for pkg in packages:
    if not check_package(pkg):
        failed += 1

print()
if failed == 0:
    print('🎉 All packages installed successfully!')
    print()
    print('📋 Next Steps:')
    print('1. Update MQTT broker credentials in the Python scripts')
    print('2. If using Arduino: Install Arduino IDE and required libraries')
    print('3. Run the lab exercises according to the instructions')
    print()
    print('🚀 To start the Streamlit visualization:')
    print('   streamlit run mqtt_subscriber_visualization.py')
    print()
    print('🚀 To run the Python MQTT publisher simulation:')
    print('   python mqtt_publisher_simulation.py')
else:
    print(f'⚠️ Setup completed with {failed} failed package(s)')
    print()
    print('🔧 Troubleshooting tips:')
    print('- Try running: pip install --user [package_name]')
    print('- Check if you are using the correct Python environment')
    print('- Consider using a virtual environment:')
    print('  python -m venv iot_lab_env')
    print('  iot_lab_env\\Scripts\\activate')

print()
print('📚 For help and documentation, refer to:')
print('- Lab Exercise Document: IoT_Lab_Exercise_Document.md')
print('- TA Notes: TA_Notes_and_Evaluation_Guide.md')
print('- Implementation Plan: Implementation_Plan_and_Setup.md')

print()
print('=== Setup Complete ===')
"

echo.
pause
