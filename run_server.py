#!/usr/bin/env python3
"""
Run Julie Web Server
Easy startup script for the web interface
"""

import sys
import os
from pathlib import Path

print("""
╔════════════════════════════════════════════════════════════╗
║     🤖 Julie - Personal AI Assistant Web Server           ║
║                                                            ║
║     Starting up...                                        ║
╚════════════════════════════════════════════════════════════╝
""")

# Check if FastAPI is installed
try:
    import fastapi
    import uvicorn
except ImportError:
    print("❌ Missing dependencies!")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

print("✅ Dependencies checked\n")

# Start server
print("🚀 Starting web server...\n")
print("━" * 60)
print("📱 Open your browser and go to:")
print("")
print("   🌐 http://localhost:8000")
print("")
print("━" * 60)
print("\nServer running. Press Ctrl+C to stop.\n")

# Change to project directory
os.chdir(Path(__file__).parent)

# Import server
from server import app

# Run with uvicorn
uvicorn.run(
    app,
    host="0.0.0.0",
    port=8000,
    log_level="info",
    reload=False
)
