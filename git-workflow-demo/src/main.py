#!/usr/bin/env python3
"""
Main application file for Git workflow demonstration
"""

def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to Git workflow demo."

def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers."""
    return a + b

if __name__ == "__main__":
    print(greet("Developer"))
    print(f"Sum of 5 and 3: {calculate_sum(5, 3)}")
