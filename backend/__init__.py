"""
Backend package for Parallel Sentiment Analysis Dashboard.

This package contains:
- main.py: FastAPI application (entrypoint)
- sentiment_worker.py: Worker functions for sentiment analysis
- simulator.py: Script to simulate real-time input stream
"""

from .sentiment_worker import analyze_text, init_worker

__all__ = ["analyze_text", "init_worker"]
