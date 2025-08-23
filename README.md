# Audiox - Universal CLI Audio Player

🎵 A universal command-line audio player that supports multiple media sources with advanced playback controls.

## Features

- 🎵 **Universal Media Support**: YouTube, Bilibili, SoundCloud, local files, and more
- ⏯️  **Advanced Controls**: Play/pause, seek, volume control, timer stop
- 📋 **Playlist Support**: Create, manage, and play custom playlists
- 🔧 **Cross-platform**: Works on Linux, macOS, Windows, Android (Termux)
- 🚀 **Auto Setup**: Automatically installs required dependencies
- 🔌 **Plugin Architecture**: Easily extensible with new media sources

## Quick Start

```bash
# Install and setup
./setup.sh

# Play a YouTube video (audio only)
audiox play "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Search and play from Bilibili
audiox search bilibili "music"

# Interactive mode
audiox interactive

# Create and play playlist
audiox playlist create "my-music"
audiox playlist add "my-music" "url1" "url2"
audiox playlist play "my-music"
```

## Installation

### Quick Install
```bash
git clone https://github.com/username/audiox.git
cd audiox
./setup.sh
```

### Manual Install
```bash
# Install dependencies
pip install -r requirements.txt

# Install system dependencies (varies by OS)
# See docs/installation.md for details
```

## Usage

### Basic Playback
```bash
# Play URL
audiox play <url>

# Play with controls
audiox play <url> --interactive

# Background play
audiox play <url> --background

# Timer stop (stop after 30 minutes)
audiox play <url> --timer 30m
```

### Search and Discovery
```bash
# Search YouTube
audiox search youtube "artist song"

# Search Bilibili
audiox search bilibili "music"

# Search local files
audiox search local "*.mp3"
```

### Playlist Management
```bash
# Create playlist
audiox playlist create "name"

# Add tracks
audiox playlist add "name" <url1> <url2>

# Play playlist
audiox playlist play "name"

# List playlists
audiox playlist list
```

### Process Management
```bash
# List playing audio
audiox ps

# Stop all
audiox kill --all

# Stop specific
audiox kill <pid>
```

## Configuration

Configuration file: `~/.config/audiox/config.yaml`

```yaml
player:
  backend: mpv  # mpv, vlc, ffplay
  default_quality: bestaudio
  volume: 80

sources:
  youtube:
    enabled: true
    cookies_file: ~/.config/audiox/youtube_cookies.txt
  bilibili:
    enabled: true
  local:
    enabled: true
    directories:
      - ~/Music
      - ~/Downloads

playlist:
  directory: ~/.config/audiox/playlists
  format: m3u8
```

## Architecture

- **Core**: Main application logic
- **Sources**: Plugin system for different media sources
- **Player**: Abstraction layer for different audio backends
- **Controls**: Playback control interface
- **Playlist**: Playlist management system
- **Utils**: Cross-platform utilities

## Contributing

Contributions welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE) for details.
