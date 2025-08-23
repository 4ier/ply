"""
Cross-platform utilities and system detection
"""

import os
import sys
import platform
import shutil
from typing import Dict, Any, List, Optional
from pathlib import Path

def get_platform_info() -> Dict[str, Any]:
    """Get comprehensive platform information"""
    info = {
        'system': platform.system(),
        'release': platform.release(),
        'version': platform.version(),
        'machine': platform.machine(),
        'processor': platform.processor(),
        'architecture': platform.architecture()[0],
        'python_version': sys.version,
        'is_android': _is_android(),
        'is_termux': _is_termux(),
        'is_wsl': _is_wsl(),
        'is_macos': platform.system() == 'Darwin',
        'is_windows': platform.system() == 'Windows',
        'is_linux': platform.system() == 'Linux',
    }
    
    return info

def _is_android() -> bool:
    """Check if running on Android"""
    return (
        hasattr(sys, 'getandroidapilevel') or
        os.path.exists('/system/bin/app_process') or
        os.path.exists('/system/bin/app_process32') or
        os.path.exists('/system/bin/app_process64') or
        'ANDROID_ROOT' in os.environ
    )

def _is_termux() -> bool:
    """Check if running in Termux"""
    return (
        'PREFIX' in os.environ and
        'com.termux' in os.environ.get('PREFIX', '')
    )

def _is_wsl() -> bool:
    """Check if running in Windows Subsystem for Linux"""
    try:
        with open('/proc/version', 'r') as f:
            return 'microsoft' in f.read().lower()
    except:
        return False

def get_package_managers() -> List[str]:
    """Get available package managers on the system"""
    managers = []
    
    # Check common package managers
    package_managers = {
        'apt': ['apt', 'apt-get'],
        'yum': ['yum', 'dnf'],
        'pacman': ['pacman'],
        'zypper': ['zypper'],
        'brew': ['brew'],
        'pkg': ['pkg'],  # Termux
        'winget': ['winget'],  # Windows
        'choco': ['choco'],  # Chocolatey
    }
    
    for manager, commands in package_managers.items():
        for cmd in commands:
            if shutil.which(cmd):
                managers.append(manager)
                break
    
    return managers

def get_audio_backends() -> List[Dict[str, Any]]:
    """Detect available audio backends"""
    backends = []
    
    # Common audio players/backends
    players = {
        'mpv': {
            'command': 'mpv',
            'features': ['streaming', 'local', 'controls', 'formats'],
            'priority': 1,
        },
        'vlc': {
            'command': 'cvlc',
            'features': ['streaming', 'local', 'formats'],
            'priority': 2,
        },
        'ffplay': {
            'command': 'ffplay',
            'features': ['streaming', 'local', 'basic'],
            'priority': 3,
        },
        'mplayer': {
            'command': 'mplayer',
            'features': ['streaming', 'local'],
            'priority': 4,
        },
    }
    
    for name, info in players.items():
        if shutil.which(info['command']):\n            backends.append({\n                'name': name,\n                'available': True,\n                **info\n            })\n        else:\n            backends.append({\n                'name': name,\n                'available': False,\n                **info\n            })\n    \n    # Sort by priority (available first, then by priority number)\n    backends.sort(key=lambda x: (not x['available'], x['priority']))\n    return backends\n\ndef get_install_commands() -> Dict[str, Dict[str, str]]:\n    \"\"\"Get installation commands for different platforms\"\"\"\n    platform_info = get_platform_info()\n    \n    commands = {\n        'dependencies': {},\n        'python_packages': {}\n    }\n    \n    if platform_info['is_termux']:\n        commands['dependencies'] = {\n            'mpv': 'pkg install mpv -y',\n            'yt-dlp': 'pkg install yt-dlp -y',\n            'ffmpeg': 'pkg install ffmpeg -y',\n        }\n    elif platform_info['is_linux']:\n        # Try to detect specific distribution\n        if shutil.which('apt'):\n            commands['dependencies'] = {\n                'mpv': 'sudo apt update && sudo apt install mpv -y',\n                'yt-dlp': 'sudo apt install yt-dlp -y',\n                'ffmpeg': 'sudo apt install ffmpeg -y',\n            }\n        elif shutil.which('yum') or shutil.which('dnf'):\n            pkg_mgr = 'dnf' if shutil.which('dnf') else 'yum'\n            commands['dependencies'] = {\n                'mpv': f'sudo {pkg_mgr} install mpv -y',\n                'yt-dlp': f'sudo {pkg_mgr} install yt-dlp -y',\n                'ffmpeg': f'sudo {pkg_mgr} install ffmpeg -y',\n            }\n        elif shutil.which('pacman'):\n            commands['dependencies'] = {\n                'mpv': 'sudo pacman -S mpv --noconfirm',\n                'yt-dlp': 'sudo pacman -S yt-dlp --noconfirm',\n                'ffmpeg': 'sudo pacman -S ffmpeg --noconfirm',\n            }\n    elif platform_info['is_macos']:\n        if shutil.which('brew'):\n            commands['dependencies'] = {\n                'mpv': 'brew install mpv',\n                'yt-dlp': 'brew install yt-dlp',\n                'ffmpeg': 'brew install ffmpeg',\n            }\n        else:\n            commands['dependencies'] = {\n                'homebrew': '/bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"',\n                'mpv': 'brew install mpv',\n                'yt-dlp': 'brew install yt-dlp',\n            }\n    elif platform_info['is_windows']:\n        if shutil.which('winget'):\n            commands['dependencies'] = {\n                'mpv': 'winget install mpv',\n                'yt-dlp': 'winget install yt-dlp.yt-dlp',\n            }\n        elif shutil.which('choco'):\n            commands['dependencies'] = {\n                'mpv': 'choco install mpv -y',\n                'yt-dlp': 'choco install yt-dlp -y',\n            }\n    \n    # Python packages (platform independent)\n    commands['python_packages'] = {\n        'yt-dlp': 'pip install yt-dlp',\n        'mutagen': 'pip install mutagen',\n        'requests': 'pip install requests',\n    }\n    \n    return commands\n\ndef get_config_paths() -> Dict[str, Path]:\n    \"\"\"Get platform-specific configuration paths\"\"\"\n    platform_info = get_platform_info()\n    \n    if platform_info['is_windows']:\n        base = Path(os.getenv('APPDATA', Path.home()))\n    elif platform_info['is_macos']:\n        base = Path.home() / 'Library' / 'Application Support'\n    else:  # Linux, Android, etc.\n        base = Path(os.getenv('XDG_CONFIG_HOME', Path.home() / '.config'))\n    \n    return {\n        'config': base / 'audiox',\n        'cache': base / 'audiox' / 'cache',\n        'logs': base / 'audiox' / 'logs',\n        'playlists': base / 'audiox' / 'playlists',\n    }\n\ndef get_temp_dir() -> Path:\n    \"\"\"Get platform-appropriate temporary directory\"\"\"\n    import tempfile\n    return Path(tempfile.gettempdir()) / 'audiox'\n\ndef ensure_executable_permissions(file_path: Path):\n    \"\"\"Ensure file has executable permissions (Unix-like systems)\"\"\"\n    if not get_platform_info()['is_windows']:\n        try:\n            file_path.chmod(file_path.stat().st_mode | 0o755)\n        except Exception:\n            pass  # Ignore permission errors\n\ndef get_shell_command() -> str:\n    \"\"\"Get appropriate shell command for the platform\"\"\"\n    platform_info = get_platform_info()\n    \n    if platform_info['is_windows']:\n        return 'cmd.exe'\n    else:\n        # Try to detect shell\n        shell = os.environ.get('SHELL', '/bin/sh')\n        return shell if shutil.which(shell) else '/bin/sh'"