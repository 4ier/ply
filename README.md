# Ply - Universal CLI Audio Player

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
ply play "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Search and play from Bilibili
ply search bilibili "music"

# Interactive mode
ply interactive

# Create and play playlist
ply playlist create "my-music"
ply playlist add "my-music" "url1" "url2"
ply playlist play "my-music"
```

## Installation

### Quick Install
```bash
git clone https://github.com/4ier/ply.git
cd ply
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
ply play <url>

# Play with controls
ply play <url> --interactive

# Background play
ply play <url> --background

# Timer stop (stop after 30 minutes)
ply play <url> --timer 30m
```

### Search and Discovery
```bash
# Search YouTube
ply search youtube "artist song"

# Search Bilibili
ply search bilibili "music"

# Search local files
ply search local "*.mp3"
```

### Playlist Management
```bash
# Create playlist
ply playlist create "name"

# Add tracks
ply playlist add "name" <url1> <url2>

# Play playlist
ply playlist play "name"

# List playlists
ply playlist list
```

### Process Management
```bash
# List playing audio
ply ps

# Stop all
ply kill --all

# Stop specific
ply kill <pid>
```

## Configuration

Configuration file: `~/.config/ply/config.yaml`

```yaml
player:
  backend: mpv  # mpv, vlc, ffplay
  default_quality: bestaudio
  volume: 80

sources:
  youtube:
    enabled: true
    cookies_file: ~/.config/ply/youtube_cookies.txt
  bilibili:
    enabled: true
  local:
    enabled: true
    directories:
      - ~/Music
      - ~/Downloads

playlist:
  directory: ~/.config/ply/playlists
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
