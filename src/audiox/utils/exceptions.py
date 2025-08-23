"""
Custom exceptions for AudioX
"""

class AudioXError(Exception):\n    \"\"\"Base exception for AudioX\"\"\"\n    pass\n\nclass ConfigError(AudioXError):\n    \"\"\"Configuration related errors\"\"\"\n    pass\n\nclass PlayerError(AudioXError):\n    \"\"\"Audio player related errors\"\"\"\n    pass\n\nclass PlaylistError(AudioXError):\n    \"\"\"Playlist related errors\"\"\"\n    pass\n\nclass SourceError(AudioXError):\n    \"\"\"Media source related errors\"\"\"\n    pass\n\nclass NetworkError(AudioXError):\n    \"\"\"Network/connectivity related errors\"\"\"\n    pass\n\nclass DependencyError(AudioXError):\n    \"\"\"Missing dependency errors\"\"\"\n    pass