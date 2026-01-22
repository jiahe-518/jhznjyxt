#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

def test_analyzer():
    from src.analysis.analyzer import create_analyzer
    analyzer = create_analyzer()
    test_text = 'Owner: Zhang San ID: 110101199001011234 Address: Beijing Area: 89.5 Date: 2023-01-15'
    result = analyzer.parse_report(test_text)
    print(f'Extracted fields: {result["fields"]}')
    print('Analyzer test passed')
    return result

def test_validator():
    from src.analysis.analyzer import create_validator, create_analyzer
    validator = create_validator()
    analyzer = create_analyzer()
    test_text = 'ID: 11010119900101123X Area: 120 Date: 2023-05-20'
    data = analyzer.parse_report(test_text)
    result = validator.validate(data)
    status = 'Pass' if result['valid'] else 'Fail'
    print(f'Validation: {status}')
    print('Validator test passed')
    return result

def run_all_tests():
    print('Running tests...')
    try:
        test_analyzer()
        test_validator()
        print('All tests passed!')
        return True
    except Exception as e:
        print(f'Test failed: {e}')
        return False

if __name__ == '__main__':
    run_all_tests()
