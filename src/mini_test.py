#!/usr/bin/env python3
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static

class TestApp(App):
    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("🚀 Działa! Naciśnij 'q' aby wyjść", id="test")
        yield Footer()

if __name__ == "__main__":
    app = TestApp()
    app.run()