#!/usr/bin/env python3
"""
AudioX CLI Interface
"""

import click
import sys
from typing import Optional, List
from rich.console import Console
from rich.panel import Panel

from .core.app import AudioXApp
from .core.config import Config
from .utils.setup import setup_dependencies
from .utils.exceptions import AudioXError

console = Console()

@click.group(invoke_without_command=True)
@click.option('--version', is_flag=True, help='Show version information')
@click.option('--setup', is_flag=True, help='Setup dependencies automatically')
@click.pass_context
def cli(ctx, version, setup):
    """AudioX - Universal CLI Audio Player"""
    
    if version:
        from . import __version__
        click.echo(f"AudioX {__version__}")
        return
    
    if setup:
        setup_dependencies()
        return
        
    if ctx.invoked_subcommand is None:
        # Show welcome message
        console.print(Panel.fit(
            "[bold cyan]AudioX[/bold cyan] - Universal CLI Audio Player\n\n"
            "Use [bold]audiox --help[/bold] for usage information\n"
            "Use [bold]audiox interactive[/bold] for interactive mode",
            title="Welcome"
        ))

@cli.command()
@click.argument('url')
@click.option('--interactive', '-i', is_flag=True, help='Interactive playback controls')
@click.option('--background', '-b', is_flag=True, help='Play in background')
@click.option('--timer', '-t', help='Timer stop (e.g., 30m, 1h)')
@click.option('--quality', '-q', help='Audio quality preference')
def play(url: str, interactive: bool, background: bool, timer: Optional[str], quality: Optional[str]):
    """Play audio from URL or file"""
    try:
        app = AudioXApp()
        
        options = {
            'interactive': interactive,
            'background': background,
            'timer': timer,
            'quality': quality
        }
        
        app.play(url, **options)
        
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        console.print("[yellow]Interrupted by user[/yellow]")

@cli.command()
@click.argument('source')  # youtube, bilibili, local
@click.argument('query')
@click.option('--count', '-c', default=10, help='Number of results')
@click.option('--play-index', '-p', type=int, help='Auto-play result by index')
def search(source: str, query: str, count: int, play_index: Optional[int]):
    """Search for audio from different sources"""
    try:
        app = AudioXApp()
        results = app.search(source, query, count)
        
        if play_index is not None and 0 <= play_index < len(results):
            app.play(results[play_index]['url'])
        else:
            app.display_search_results(results)
            
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)

@cli.group()
def playlist():
    """Playlist management commands"""
    pass

@playlist.command('create')
@click.argument('name')
def create_playlist(name: str):
    """Create a new playlist"""
    try:
        app = AudioXApp()
        app.playlist_manager.create(name)
        console.print(f"[green]Created playlist:[/green] {name}")
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")

@playlist.command('add')
@click.argument('name')
@click.argument('urls', nargs=-1, required=True)
def add_to_playlist(name: str, urls: List[str]):
    """Add URLs to playlist"""
    try:
        app = AudioXApp()
        app.playlist_manager.add_tracks(name, list(urls))
        console.print(f"[green]Added {len(urls)} tracks to playlist:[/green] {name}")
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")

@playlist.command('play')
@click.argument('name')
@click.option('--shuffle', '-s', is_flag=True, help='Shuffle playlist')
@click.option('--repeat', '-r', is_flag=True, help='Repeat playlist')
def play_playlist(name: str, shuffle: bool, repeat: bool):
    """Play a playlist"""
    try:
        app = AudioXApp()
        options = {'shuffle': shuffle, 'repeat': repeat}
        app.playlist_manager.play(name, **options)
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")

@playlist.command('list')
def list_playlists():
    """List all playlists"""
    try:
        app = AudioXApp()
        playlists = app.playlist_manager.list_playlists()
        
        if not playlists:
            console.print("[yellow]No playlists found[/yellow]")
            return
            
        console.print("[bold]Available Playlists:[/bold]")
        for name, info in playlists.items():
            console.print(f"  • {name} ({info['count']} tracks)")
            
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")

@cli.command()
def ps():
    """List currently playing audio processes"""
    try:
        app = AudioXApp()
        processes = app.list_processes()
        
        if not processes:
            console.print("[yellow]No audio processes running[/yellow]")
            return
            
        console.print("[bold]Running Audio Processes:[/bold]")
        for proc in processes:
            status = "[green]Playing[/green]" if proc['status'] == 'playing' else "[yellow]Paused[/yellow]"
            console.print(f"  PID {proc['pid']:>6} | {status} | {proc['title'][:50]}")
            
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")

@cli.command()
@click.option('--all', is_flag=True, help='Kill all audio processes')
@click.argument('pid', required=False, type=int)
def kill(all: bool, pid: Optional[int]):
    """Stop audio processes"""
    try:
        app = AudioXApp()
        
        if all:
            count = app.kill_all_processes()
            console.print(f"[green]Stopped {count} processes[/green]")
        elif pid:
            app.kill_process(pid)
            console.print(f"[green]Stopped process {pid}[/green]")
        else:
            console.print("[red]Please specify --all or provide a PID[/red]")
            
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")

@cli.command()
def interactive():
    """Enter interactive mode"""
    try:
        app = AudioXApp()
        app.interactive_mode()
    except AudioXError as e:
        console.print(f"[red]Error:[/red] {e}")
    except KeyboardInterrupt:
        console.print("[yellow]Goodbye![/yellow]")

@cli.command()
def config():
    """Show configuration"""
    try:
        config = Config()
        console.print(config.display())
    except Exception as e:
        console.print(f"[red]Error reading config:[/red] {e}")

def main():
    """Main entry point"""
    try:
        cli()
    except Exception as e:
        console.print(f"[red]Fatal error:[/red] {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()