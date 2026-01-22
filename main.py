#!/usr/bin/env python3
import sys
import os
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

try:
    from src.gui.main_window import main
except ImportError as e:
    print(f"Import error: {e}")
    print("Please install dependencies: pip install -r requirements.txt")
    sys.exit(1)

def check_dependencies():
    required = [('PyQt5', 'pip install PyQt5'), ('pytesseract', 'pip install pytesseract')]
    missing = []
    for pkg, cmd in required:
        try:
            __import__(pkg)
        except ImportError:
            missing.append((pkg, cmd))
    if missing:
        print("Missing dependencies:")
        for pkg, cmd in missing:
            print(f"  {pkg} (run: {cmd})")
        response = input("Continue? (y/n): ")
        if response.lower() != 'y':
            sys.exit(1)

def main_entry():
    try:
        check_dependencies()
        print("Starting Intelligent Validation System...")
        main()
    except KeyboardInterrupt:
        print("Exiting...")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main_entry()
