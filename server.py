"""
MediNear — Smart Local Pharmacy Finder & Medicine Availability Platform
Unified Server: Serves both the Flask REST API (/api/...) and the static frontend UI.

Usage:
    python server.py [--port 8080] [--host 0.0.0.0]
"""

import os
import sys
import argparse

# Ensure utf-8 encoding on Windows standard streams
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

# Ensure current directory is on python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.app import create_app
from backend.models import init_db

def main():
    parser = argparse.ArgumentParser(description="Run MediNear full-stack application server.")
    parser.add_argument("--port", type=int, default=8080, help="Port to listen on (default: 8080)")
    parser.add_argument("--host", type=str, default="0.0.0.0", help="Host to bind to (default: 0.0.0.0)")
    parser.add_argument("--reseed", action="store_true", help="Force reseed database from seed_data.json")
    args = parser.parse_args()

    print("=" * 70)
    print(" [+] MediNear - Smart Local Pharmacy Finder & Medicine Availability")
    print("=" * 70)
    print(" [*] Initializing SQLite database...")
    init_db(force_reseed=args.reseed)
    print(" [✓] Database ready.")
    print(" [*] Starting Flask REST API & Web Application...")
    print(f" [★] Access Application at:  http://localhost:{args.port}/")
    print(f" [★] Health Check Endpoint: http://localhost:{args.port}/api/health")
    print(f" [★] API Bootstrap State:   http://localhost:{args.port}/api/bootstrap")
    print("-" * 70)
    print(" Authenticated Login Accounts:")
    print("  * Admin 1:  atish.rajput@medinear.health (ID: atish)  | Password: 123")
    print("  * Admin 2:  adarsh.rai@medinear.health  (ID: adarsh)  | Password: 123")
    print("  * Pharmacy: manager@apollopharmacy.com                | Password: 123")
    print("  * Customer: sarah.jenkins@example.com                 | Password: 123")
    print("=" * 70)

    app = create_app()
    app.run(host=args.host, port=args.port, debug=False)

if __name__ == "__main__":
    main()
