"""
MediNear Test Runner
Executes backend API unit/integration tests and headless browser E2E tests.

Usage:
    python run_tests.py
"""

import sys
import subprocess
import os

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

def main():
    print("=" * 70)
    print(" [*] Running MediNear Automated Test Suite")
    print("=" * 70)

    pytest_cmd = [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"]
    result = subprocess.run(pytest_cmd, cwd=os.path.dirname(os.path.abspath(__file__)))

    print("=" * 70)
    if result.returncode == 0:
        print(" [✓] ALL TESTS PASSED! Backend & Frontend E2E are healthy and verified.")
    else:
        print(" [!] Some tests failed. Please review the output above.")
    print("=" * 70)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()
