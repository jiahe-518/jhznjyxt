#!/bin/bash

# Build script for Linux/Mac - Intelligent Validation System
echo "======================================="
echo "Building Intelligent Validation System"
echo "======================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    exit 1
fi

echo ""
echo "Step 1: Installing dependencies..."
cd ..
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

# Go back to build directory
cd build

echo ""
echo "Step 2: Building executable..."
pyinstaller intel_validation.spec --clean
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to build executable"
    exit 1
fi

echo ""
echo "======================================="
echo "Build completed successfully!"
echo "======================================="
echo ""
echo "Output file: dist/IntelligentValidationSystem"
echo ""

cp ../README.md dist/
cp ../LICENSE dist/ 2>/dev/null || true
echo "All files ready in dist/ folder"
