# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Setup and Installation
```bash
# Full setup with dependencies
./setup.sh

# Development installation
pip install -e .
pip install -r requirements.txt

# Install with dev dependencies
pip install -e ".[dev]"
```

### Testing and Quality
```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=src/audiox

# Run single test
pytest tests/test_playlist.py::test_playlist_creation

# Linting and formatting
flake8 src/
black src/
mypy src/
```

### Running AudioX
```bash
# Run from source (development)
python -m audiox.cli --help

# Run after installation
audiox --help

# Setup dependencies automatically
audiox --setup
```

## Architecture Overview

AudioX is a plugin-based universal CLI audio player with a layered architecture:

### Core Components

**Application Layer (`src/audiox/core/`)**
- `app.py` - Main AudioXApp class that orchestrates all components
- `config.py` - Configuration management with platform-specific paths and YAML handling
- Entry point through `cli.py` using Click for command parsing

**Plugin System (`src/audiox/sources/`)**
- Designed for extensible media source support (YouTube, Bilibili, local files, etc.)
- Each source should implement a common MediaSource interface
- Configuration-driven source enabling/disabling

**Player Abstraction (`src/audiox/player/`)**
- Abstraction layer for different audio backends (MPV, VLC, FFPlay)
- `PlayerController` in `controls/player_control.py` handles IPC communication via Unix sockets
- Supports real-time control (play/pause, volume, seek) and state monitoring

**Advanced Controls (`src/audiox/controls/`)**
- `player_control.py` - IPC-based player control with threading for real-time updates
- `timer.py` - Sleep timer with flexible duration parsing, fade-out, and presets
- Interactive control modes with keyboard input handling

**Playlist System (`src/audiox/playlist/`)**
- `manager.py` - Comprehensive playlist management with JSON and M3U support
- Track metadata handling, playlist statistics, import/export functionality
- Playlist-level operations (shuffle, repeat, search)

### Cross-Platform Support (`src/audiox/utils/`)

**Platform Detection (`platform.py`)**
- Comprehensive platform detection (Linux, macOS, Windows, Android/Termux)
- Package manager detection and appropriate installation commands
- Audio backend availability checking

**Dependency Management (`setup.py`)**
- Automatic dependency installation across platforms
- Integration with system package managers (apt, yum, brew, pkg)
- Python package installation with pip

## Key Design Patterns

**Configuration System**
- YAML-based configuration with platform-specific default locations
- Hierarchical config merging (defaults + user overrides)
- Runtime configuration validation and type safety

**IPC Communication**
- Unix socket-based communication between CLI and player processes
- JSON command protocol for player control
- Asynchronous state monitoring with threading

**Plugin Architecture**
- Source plugins register through configuration
- Common interfaces for media source operations
- Runtime source discovery and initialization

**State Management**
- Centralized state in AudioXApp instance
- Component-specific state objects (PlaybackState, TimerConfig, PlaylistInfo)
- Event-driven updates through callback systems

## Configuration Files

**Main Config**: `~/.config/audiox/config.yaml` (Linux) or platform equivalent
- Player backend selection and settings
- Source-specific configuration (cookies, directories, etc.)
- UI preferences and default behaviors

**Playlist Storage**: `~/.config/audiox/playlists/`
- JSON format with metadata and track information
- M3U import/export support

## Extension Points

**Adding Media Sources**
1. Create new file in `src/audiox/sources/`
2. Implement MediaSource interface with search/resolve methods
3. Add configuration schema to Config class
4. Register in source discovery system

**Adding Player Backends**
1. Create new file in `src/audiox/player/`
2. Implement AudioBackend interface
3. Add platform detection logic in `utils/platform.py`
4. Update installation commands and dependencies

**Timer Actions**
- Custom timer actions can be added by extending the timer execution system
- Support for fade-out, stop, pause, and custom callback actions