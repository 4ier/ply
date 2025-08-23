"""
Configuration management for AudioX
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict
from rich.console import Console
from rich.table import Table

from ..utils.platform import get_platform_info

@dataclass
class PlayerConfig:
    backend: str = "mpv"
    default_quality: str = "bestaudio"
    volume: int = 80
    timeout: int = 30

@dataclass
class SourceConfig:
    enabled: bool = True
    cookies_file: Optional[str] = None
    extra_options: Dict[str, Any] = None

@dataclass
class PlaylistConfig:
    directory: Optional[str] = None
    format: str = "m3u8"
    auto_save: bool = True

class Config:
    """Configuration manager"""
    
    def __init__(self):
        self.config_dir = self._get_config_dir()
        self.config_file = self.config_dir / "config.yaml"
        self._ensure_config_dir()
        self._config = self._load_config()
    
    def _get_config_dir(self) -> Path:
        """Get configuration directory based on platform"""
        platform_info = get_platform_info()
        
        if platform_info['system'] == 'Darwin':  # macOS
            return Path.home() / "Library" / "Application Support" / "audiox"
        elif platform_info['system'] == 'Windows':
            return Path(os.getenv('APPDATA', Path.home())) / "audiox"
        else:  # Linux, Android
            return Path(os.getenv('XDG_CONFIG_HOME', Path.home() / '.config')) / "audiox"
    
    def _ensure_config_dir(self):
        """Ensure configuration directory exists"""
        self.config_dir.mkdir(parents=True, exist_ok=True)
        (self.config_dir / "playlists").mkdir(exist_ok=True)
        (self.config_dir / "logs").mkdir(exist_ok=True)
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file"""
        if not self.config_file.exists():
            return self._create_default_config()
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f) or {}
            return self._merge_with_defaults(config)
        except Exception as e:
            Console().print(f"[yellow]Warning: Could not load config: {e}[/yellow]")
            return self._create_default_config()
    
    def _create_default_config(self) -> Dict[str, Any]:
        """Create default configuration"""
        config = {
            'player': asdict(PlayerConfig()),
            'sources': {
                'youtube': asdict(SourceConfig()),
                'bilibili': asdict(SourceConfig()),
                'local': asdict(SourceConfig(extra_options={'directories': ['~/Music', '~/Downloads']})),
                'soundcloud': asdict(SourceConfig(enabled=False)),
            },
            'playlist': asdict(PlaylistConfig(directory=str(self.config_dir / "playlists"))),
            'ui': {
                'color_scheme': 'auto',
                'progress_bar': True,
                'notifications': True,
            },
            'network': {
                'timeout': 30,
                'retries': 3,
                'user_agent': 'AudioX/0.1.0',
            }
        }\n        \n        # Save default config\n        self.save_config(config)\n        return config\n    \n    def _merge_with_defaults(self, user_config: Dict[str, Any]) -> Dict[str, Any]:\n        \"\"\"Merge user configuration with defaults\"\"\"\n        default = self._create_default_config()\n        \n        def deep_merge(base: Dict, override: Dict) -> Dict:\n            result = base.copy()\n            for key, value in override.items():\n                if key in result and isinstance(result[key], dict) and isinstance(value, dict):\n                    result[key] = deep_merge(result[key], value)\n                else:\n                    result[key] = value\n            return result\n        \n        return deep_merge(default, user_config)\n    \n    def save_config(self, config: Optional[Dict[str, Any]] = None):\n        \"\"\"Save configuration to file\"\"\"\n        config = config or self._config\n        \n        try:\n            with open(self.config_file, 'w', encoding='utf-8') as f:\n                yaml.dump(config, f, default_flow_style=False, sort_keys=False)\n        except Exception as e:\n            Console().print(f\"[red]Error saving config: {e}[/red]\")\n    \n    def get(self, key: str, default=None) -> Any:\n        \"\"\"Get configuration value using dot notation\"\"\"\n        keys = key.split('.')\n        value = self._config\n        \n        for k in keys:\n            if isinstance(value, dict) and k in value:\n                value = value[k]\n            else:\n                return default\n        \n        return value\n    \n    def set(self, key: str, value: Any):\n        \"\"\"Set configuration value using dot notation\"\"\"\n        keys = key.split('.')\n        config = self._config\n        \n        for k in keys[:-1]:\n            if k not in config:\n                config[k] = {}\n            config = config[k]\n        \n        config[keys[-1]] = value\n        self.save_config()\n    \n    def display(self) -> str:\n        \"\"\"Display configuration in a formatted table\"\"\"\n        console = Console()\n        \n        def create_table(title: str, data: Dict[str, Any]) -> Table:\n            table = Table(title=title)\n            table.add_column(\"Setting\", style=\"cyan\")\n            table.add_column(\"Value\", style=\"green\")\n            \n            for key, value in data.items():\n                if isinstance(value, dict):\n                    value_str = \"\\n\".join([f\"{k}: {v}\" for k, v in value.items()])\n                else:\n                    value_str = str(value)\n                table.add_row(key, value_str)\n            \n            return table\n        \n        with console.capture() as capture:\n            console.print(create_table(\"Player Configuration\", self._config.get('player', {})))\n            console.print(create_table(\"Sources Configuration\", self._config.get('sources', {})))\n            console.print(create_table(\"Playlist Configuration\", self._config.get('playlist', {})))\n        \n        return capture.get()\n    \n    @property\n    def player(self) -> PlayerConfig:\n        \"\"\"Get player configuration\"\"\"\n        return PlayerConfig(**self._config.get('player', {}))\n    \n    @property\n    def sources(self) -> Dict[str, SourceConfig]:\n        \"\"\"Get sources configuration\"\"\"\n        sources = {}\n        for name, config in self._config.get('sources', {}).items():\n            sources[name] = SourceConfig(**config)\n        return sources\n    \n    @property\n    def playlist(self) -> PlaylistConfig:\n        \"\"\"Get playlist configuration\"\"\"\n        return PlaylistConfig(**self._config.get('playlist', {}))\n    \n    @property\n    def config_dir_path(self) -> Path:\n        \"\"\"Get configuration directory path\"\"\"\n        return self.config_dir"