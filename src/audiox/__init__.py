"""
AudioX - Universal CLI Audio Player

A cross-platform command-line audio player supporting multiple media sources.
"""

__version__ = "0.1.0"
__author__ = "AudioX Team"
__license__ = "MIT"

from .core.app import AudioXApp
from .core.config import Config

__all__ = ["AudioXApp", "Config"]