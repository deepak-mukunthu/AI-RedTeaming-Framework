#!/usr/bin/env python3
"""
Setup script for AI Red Teaming Framework

Automates the initial setup process.
"""

import os
import sys
import subprocess
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, Confirm

console = Console()


def print_banner():
    """Print setup banner"""
    banner = """
    [bold cyan]╔══════════════════════════════════════════════════════╗
    ║     AI Red Teaming Framework - Setup Wizard         ║
    ╚══════════════════════════════════════════════════════╝[/bold cyan]
    """
    console.print(banner)


def check_python_version():
    """Check Python version"""
    console.print("\n[bold]1. Checking Python version...[/bold]")

    if sys.version_info < (3, 9):
        console.print("[red]✗ Python 3.9+ required[/red]")
        console.print(f"  Current version: {sys.version}")
        return False

    console.print(f"[green]✓ Python {sys.version_info.major}.{sys.version_info.minor}[/green]")
    return True


def create_virtual_environment():
    """Create virtual environment"""
    console.print("\n[bold]2. Virtual Environment Setup[/bold]")

    if Path("venv").exists():
        console.print("[yellow]Virtual environment already exists[/yellow]")
        if not Confirm.ask("Recreate virtual environment?", default=False):
            return True

    try:
        console.print("Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        console.print("[green]✓ Virtual environment created[/green]")
        return True
    except subprocess.CalledProcessError as e:
        console.print(f"[red]✗ Failed to create virtual environment: {e}[/red]")
        return False


def install_dependencies():
    """Install Python dependencies"""
    console.print("\n[bold]3. Installing Dependencies[/bold]")

    # Determine pip path
    if sys.platform == "win32":
        pip_path = "venv/Scripts/pip"
    else:
        pip_path = "venv/bin/pip"

    if not Path(pip_path).exists():
        pip_path = "pip"

    try:
        console.print("Installing Python packages...")
        subprocess.run(
            [pip_path, "install", "-r", "requirements.txt"],
            check=True,
            capture_output=True
        )
        console.print("[green]✓ Python dependencies installed[/green]")

        # Install dev dependencies
        if Confirm.ask("Install development dependencies?", default=True):
            subprocess.run(
                [pip_path, "install", "pytest", "black", "flake8", "mypy"],
                check=True,
                capture_output=True
            )
            console.print("[green]✓ Dev dependencies installed[/green]")

        return True
    except subprocess.CalledProcessError as e:
        console.print(f"[red]✗ Failed to install dependencies: {e}[/red]")
        return False


def setup_environment_file():
    """Set up .env file"""
    console.print("\n[bold]4. Environment Configuration[/bold]")

    if Path(".env").exists():
        console.print("[yellow].env file already exists[/yellow]")
        if not Confirm.ask("Overwrite existing .env file?", default=False):
            return True

    # Copy template
    try:
        with open(".env.example", "r") as f:
            env_template = f.read()

        console.print("\n[cyan]Please provide your API keys:[/cyan]")

        # Get Anthropic API key
        anthropic_key = Prompt.ask(
            "Anthropic API Key",
            default="",
            password=True
        )

        # Optional: OpenAI key
        if Confirm.ask("Add OpenAI API key? (optional)", default=False):
            openai_key = Prompt.ask("OpenAI API Key", default="", password=True)
        else:
            openai_key = ""

        # Create .env content
        env_content = env_template.replace(
            "ANTHROPIC_API_KEY=your_api_key_here",
            f"ANTHROPIC_API_KEY={anthropic_key}"
        )

        if openai_key:
            env_content = env_content.replace(
                "OPENAI_API_KEY=your_openai_key_here",
                f"OPENAI_API_KEY={openai_key}"
            )

        # Write .env file
        with open(".env", "w") as f:
            f.write(env_content)

        console.print("[green]✓ .env file created[/green]")
        return True

    except Exception as e:
        console.print(f"[red]✗ Failed to create .env file: {e}[/red]")
        return False


def create_directory_structure():
    """Create necessary directories"""
    console.print("\n[bold]5. Creating Directory Structure[/bold]")

    directories = [
        "results/prompt_injection",
        "results/jailbreaks",
        "results/agent_exploits",
        "results/comprehensive_scans",
        "logs",
        "outputs"
    ]

    try:
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)

        console.print("[green]✓ Directory structure created[/green]")
        return True
    except Exception as e:
        console.print(f"[red]✗ Failed to create directories: {e}[/red]")
        return False


def verify_setup():
    """Verify setup is complete"""
    console.print("\n[bold]6. Verifying Setup[/bold]")

    checks = [
        (".env", "Environment file"),
        ("venv", "Virtual environment"),
        ("results", "Results directory"),
        ("requirements.txt", "Requirements file")
    ]

    all_good = True
    for path, name in checks:
        if Path(path).exists():
            console.print(f"[green]✓ {name}[/green]")
        else:
            console.print(f"[red]✗ {name} missing[/red]")
            all_good = False

    return all_good


def print_next_steps():
    """Print next steps"""
    console.print("\n" + "="*60)
    console.print("[bold green]Setup Complete! 🎉[/bold green]")
    console.print("="*60)

    next_steps = """
    [bold cyan]Next Steps:[/bold cyan]

    1. Activate virtual environment:
       [dim]• macOS/Linux: source venv/bin/activate
       • Windows: venv\\Scripts\\activate[/dim]

    2. Run quick demo:
       [dim]python demos/quick_start_demo.py[/dim]

    3. Start web dashboard:
       [dim]python web_ui/app.py[/dim]

    4. Run comprehensive scan:
       [dim]python tools/automated_testing/comprehensive_scanner.py[/dim]

    5. Read documentation:
       [dim]Check docs/GETTING_STARTED.md[/dim]

    [bold yellow]Resources:[/bold yellow]
    • Documentation: docs/
    • Examples: case_studies/
    • Web UI: http://localhost:5000

    Happy red teaming! 🛡️
    """

    console.print(Panel(next_steps, border_style="cyan"))


def main():
    """Main setup function"""
    print_banner()

    console.print("""
    This wizard will help you set up the AI Red Teaming Framework.

    The setup will:
    • Check system requirements
    • Create virtual environment
    • Install dependencies
    • Configure environment variables
    • Create directory structure
    """)

    if not Confirm.ask("\nProceed with setup?", default=True):
        console.print("[yellow]Setup cancelled[/yellow]")
        return

    # Run setup steps
    steps = [
        check_python_version,
        create_virtual_environment,
        install_dependencies,
        setup_environment_file,
        create_directory_structure,
        verify_setup
    ]

    for step in steps:
        if not step():
            console.print("\n[red]Setup failed. Please fix errors and try again.[/red]")
            return

    # Success!
    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Setup interrupted[/yellow]")
    except Exception as e:
        console.print(f"\n[red]Unexpected error: {e}[/red]")
        raise
