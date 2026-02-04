#!/usr/bin/env python3
"""
greet.py - A simple greeting script

This script prompts the user for their name and displays a personalized greeting.

Usage:
    python greet.py
    
Example:
    $ python greet.py
    What is your name? Alice
    Hello, Alice! Welcome!
"""

import sys


def get_name() -> str:
    """
    Prompt the user for their name.
    
    Returns:
        str: The user's name (stripped of leading/trailing whitespace)
        
    Raises:
        EOFError: If input stream is closed (e.g., piped empty input)
        KeyboardInterrupt: If user presses Ctrl+C
    """
    try:
        name = input("What is your name? ")
        return name.strip()
    except EOFError:
        raise EOFError("No input provided")
    except KeyboardInterrupt:
        raise KeyboardInterrupt("Input cancelled by user")


def create_greeting(name: str) -> str:
    """
    Create a personalized greeting message.
    
    Args:
        name: The name to include in the greeting
        
    Returns:
        str: A greeting message
    """
    if not name:
        return "Hello, stranger! Welcome!"
    return f"Hello, {name}! Welcome!"


def main() -> int:
    """
    Main entry point for the greeting script.
    
    Returns:
        int: Exit code (0 for success, 1 for error)
    """
    try:
        name = get_name()
        greeting = create_greeting(name)
        print(greeting)
        return 0
    except EOFError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nGoodbye!", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
