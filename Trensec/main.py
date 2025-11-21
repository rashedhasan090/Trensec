import click
from rich.console import Console
from rich.panel import Panel
from Trensec.core.scanner import Scanner

console = Console()

@click.command()
@click.option('--target', '-t', help='Target URL to scan', required=True)
def cli(target):
    """
    Trensec: AI-Powered CVE Scanner
    """
    print_banner()
    scanner = Scanner(target)
    scanner.run()

def print_banner():
    banner = """
  _______                               
 |__   __|                              
    | | _ __  ___  _ __   ___  ___  ___ 
    | || '__|/ _ \| '_ \ / __|/ _ \/ __|
    | || |  |  __/| | | |\__ \  __/ (__ 
    |_||_|   \___||_| |_||___/\___|\___|
                                        
    """
    console.print(Panel(banner, title="[bold cyan]Trensec[/bold cyan]", subtitle="AI-Powered Vulnerability Scanner", border_style="cyan"))

if __name__ == '__main__':
    cli()
