#!/usr/bin/env python3
"""
QUICK START GUIDE
Get Julie running in 5 minutes
"""

import os
import sys
from pathlib import Path


def print_header():
    print("""
    ╔══════════════════════════════════════════════╗
    ║   🤖 Julie - Personal AI Assistant           ║
    ║   Quick Start Guide                          ║
    ╚══════════════════════════════════════════════╝
    """)


def check_python_version():
    """Check if Python version is correct"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        print(f"   You have: Python {version.major}.{version.minor}")
        return False
    
    print(f"✅ Python version OK: {version.major}.{version.minor}")
    return True


def check_dependencies():
    """Check if dependencies are installed"""
    print("\n📦 Checking dependencies...")
    
    required = [
        "sounddevice",
        "scipy",
        "pyttsx3",
        "dotenv",
        "requests"
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package.replace("-", "_"))
            print(f"   ✅ {package}")
        except ImportError:
            print(f"   ❌ {package} (missing)")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing dependencies: {', '.join(missing)}")
        print("\n   Install with:")
        print("   pip install -r requirements.txt")
        return False
    
    return True


def show_quickstart():
    """Show quick start commands"""
    print("\n🚀 QUICK START COMMANDS\n")
    
    commands = [
        ("python main.py", "Run text interface (recommended for first time)"),
        ("python main.py --demo", "Run demo with example commands"),
        ("python main.py --stats", "Show memory statistics"),
        ("python main.py --voice", "Run with voice input (needs microphone)"),
        ("python main.py --quick \"search Python\"", "Run single command"),
    ]
    
    for i, (cmd, desc) in enumerate(commands, 1):
        print(f"{i}. {desc}")
        print(f"   $ {cmd}\n")


def show_example_commands():
    """Show example commands Julie understands"""
    print("\n💬 EXAMPLE COMMANDS JULIE UNDERSTANDS\n")
    
    examples = [
        "Julie open Chrome",
        "Julie search Python tutorials",
        "Julie remember my meeting at 5pm",
        "Julie what tasks do I have",
        "Julie list my contacts",
        "Julie read my notes.txt",
        "Julie summarize report.pdf",
        "Julie run my_script.py",
        "Julie remind me in 1 hour",
        "Julie shutdown the system",
    ]
    
    for i, cmd in enumerate(examples, 1):
        print(f"  • {cmd}")


def show_next_steps():
    """Show next steps"""
    print("\n\n📝 NEXT STEPS\n")
    
    steps = [
        "1. Make sure all dependencies are installed",
        "2. Run: python main.py",
        "3. Try out some commands",
        "4. Read README.md for full documentation",
        "5. Customize settings in config.ini",
        "6. Add your API keys in .env (optional)",
    ]
    
    for step in steps:
        print(f"   {step}")
    
    print("\n" + "="*50)
    print("Ready? Let's go! → python main.py")
    print("="*50 + "\n")


def main():
    """Main quick start flow"""
    print_header()
    
    # Check Python version
    if not check_python_version():
        print("\n❌ Please upgrade Python to 3.8 or newer")
        return False
    
    # Check dependencies
    deps_ok = check_dependencies()
    
    if deps_ok:
        print("\n✅ All dependencies installed!")
    
    # Show quick start
    show_quickstart()
    
    # Show example commands
    show_example_commands()
    
    # Show next steps
    show_next_steps()
    
    return True


if __name__ == "__main__":
    main()
