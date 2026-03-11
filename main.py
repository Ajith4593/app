#!/usr/bin/env python3
"""
Julie - Personal AI Assistant
Main entry point for the application

Usage:
    python main.py              # Run text interface
    python main.py --voice      # Run voice interface
    python main.py --demo       # Run demo mode
    python main.py --help       # Show help
"""

import sys
import argparse
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from core.assistant import Julie, demo_voice_assistant, demo_text_assistant, demo_quick_commands


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Julie - Your Personal AI Assistant"
    )
    
    parser.add_argument(
        "--voice",
        action="store_true",
        help="Run with voice input (requires microphone)"
    )
    
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run demo mode with example commands"
    )
    
    parser.add_argument(
        "--quick",
        type=str,
        help="Run a single quick command"
    )
    
    parser.add_argument(
        "--llm",
        action="store_true",
        help="Use OpenAI LLM for intent parsing (requires OPENAI_API_KEY)"
    )
    
    parser.add_argument(
        "--elevenlabs",
        action="store_true",
        help="Use ElevenLabs for text-to-speech (requires ELEVENLABS_API_KEY)"
    )
    
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show memory statistics"
    )
    
    parser.add_argument(
        "--help-commands",
        action="store_true",
        help="Show available commands"
    )
    
    args = parser.parse_args()
    
    # Initialize Julie
    julie = Julie(use_llm=args.llm, use_elevenlabs=args.elevenlabs)
    
    try:
        # Show help
        if args.help_commands:
            julie.print_help()
            return
        
        # Show statistics
        if args.stats:
            julie.get_statistics()
            return
        
        # Run single command
        if args.quick:
            print(f"📝 Command: {args.quick}\n")
            julie.quick_command(args.quick)
            return
        
        # Run demo
        if args.demo:
            print("🎬 Running demo mode...\n")
            demo_quick_commands()
            return
        
        # Run voice interface
        if args.voice:
            print("🎤 Running voice interface...")
            julie.interactive_loop()
            return
        
        # Default: Run text interface
        print("💬 Running text interface...")
        julie.text_interface()
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        julie.cleanup()


if __name__ == "__main__":
    main()
