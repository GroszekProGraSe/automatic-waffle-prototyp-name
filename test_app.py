#!/usr/bin/env python3
"""
Prosty test TUI na Raspberry Pi
"""
import subprocess
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static
from textual.binding import Binding
from rich.panel import Panel

class USBManagerApp(App):
    """Aplikacja TUI do zarządzania USB."""
    
    BINDINGS = [
        Binding("q", "quit", "Wyjście", show=True),
    ]
    
    def compose(self) -> ComposeResult:
        """Stwórz prosty interfejs testowy."""
        yield Header()
        yield Static("Test aplikacji TUI na Raspberry Pi")
        
        # Pokaż informacje o systemie
        try:
            result = subprocess.run(["lsblk", "-J"], capture_output=True, text=True)
            if result.returncode == 0:
                yield Static(Panel(result.stdout))
            else:
                yield Static("Błąd podczas wykrywania urządzeń")
        except Exception as e:
            yield Static(f"Błąd: {e}")
        
        yield Footer()

if __name__ == "__main__":
    app = USBManagerApp()
    app.run()