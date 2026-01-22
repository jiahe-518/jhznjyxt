#!/usr/bin/env python3
"""Installation script for Intelligent Validation System"""
import sys
import subprocess
import os

def run_command(cmd, description):
    """Run a command and print status"""
    print(f"{description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"   {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"   ERROR: {description} failed")
        print(f"   {e.stderr}")
        return False

def main():
    print("="*50)
    print("Intelligent Validation System - Installation")
    print("="*50)
    print()
    
    # Check Python version
    print("Checking Python version...")
    if sys.version_info < (3, 8):
        print("ERROR: Python 3.8 or higher is required")
        sys.exit(1)
    print(f"Python version: {sys.version}")
    print()
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        print("
Failed to install dependencies")
        print("Please install manually: pip install -r requirements.txt")
        sys.exit(1)
    
    print()
    print("="*50)
    print("Installation completed successfully!")
    print("="*50)
    print()
    print("To run the application:")
    print("  python main.py")
    print()
    print("To build an executable:")
    print("  Windows: cd build && build.bat")
    print("  Linux/Mac: cd build && ./build.sh")
    print()

if __name__ == '__main__':
    main()
