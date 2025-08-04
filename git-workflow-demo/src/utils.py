"""
Utility functions for Git workflow demonstration
"""

def format_commit_message(message: str, issue_id: str = None) -> str:
    """Format a commit message with optional issue ID."""
    if issue_id:
        return f"[#{issue_id}] {message}"
    return message

def get_file_status(filename: str) -> str:
    """Get the status of a file in the repository."""
    return f"Checking status for: {filename}"

def divide(a: int, b: int) -> float:
    """Divide two numbers with zero division check."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
