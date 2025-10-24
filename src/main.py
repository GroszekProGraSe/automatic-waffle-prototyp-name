#!/usr/bin/env python3
"""
Główna aplikacja TUI do zarządzania urządzeniami USB.
"""
import subprocess
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal
from textual.widgets import Header, Footer, Static, Select, Button
from textual.binding import Binding
from rich.panel import Panel

class USBManagerApp(App):
    """Aplikacja TUI do zarz\u0105dzania USB."""
    
    BINDINGS = [
        Binding("q", "quit", "Wyj\u015bcie", show=True),
        Binding("r", "refresh_devices", "Od\u015bwie\u017c", show=True),
    ]
    
    def __init__(self):
        """Inicjalizacja aplikacji."""
        super().__init__()
        self.detector = USBDetector()
        self.operator = USBOperator()
        self.selected_device = None
    
    def compose(self) -> ComposeResult:
        """Stw\u00f3rz interfejs u\u017cytkownika."""
        yield Header()
        yield Container(
            Horizontal(
                Container(
                    Static("Wybierz urz\u0105dzenie USB:", id="device_label"),
                    Select(id="device_select"),
                    Button("Od\u015bwie\u017c", id="refresh_btn"),
                    id="left_panel"
                ),
                Container(
                    Static(id="device_info"),
                    Button("Formatuj", id="format_btn"),
                    Button("Partycjonuj", id="partition_btn"),
                    Button("Utw\u00f3rz bootowalny USB", id="bootable_btn"),
                    id="right_panel"
                ),
                id="main_container"
            )
        )
        yield Footer()
    
    def on_mount(self) -> None:
        """Wywo\u0142ane po zamontowaniu aplikacji."""
        self.refresh_devices()
    
    def refresh_devices(self) -> None:
        """Od\u015bwie\u017c list\u0119 urz\u0105dze\u0144 USB."""
        devices = self.detector.get_usb_devices()
        device_select = self.query_one("#device_select")
        device_select.clear_options()
        
        if devices:
            options = [(f"{dev.name} ({dev.size})", dev) for dev in devices]
            device_select.options = options
        else:
            self.show_message("Nie znaleziono urz\u0105dze\u0144 USB")
    
    def on_select_changed(self, event: Select.Changed) -> None:
        """Obs\u0142uga zmiany wybranego urz\u0105dzenia."""
        self.selected_device = event.value
        self.update_device_info()
    
    def update_device_info(self) -> None:
        """Aktualizuj informacje o wybranym urz\u0105dzeniu."""
        if not self.selected_device:
            return
        
        device: USBDevice = self.selected_device
        info = [
            f"Urz\u0105dzenie: {device.name}",
            f"\u015acie\u017cka: {device.path}",
            f"Rozmiar: {device.size}",
            "\nPartycje:"
        ]
        
        for part in device.partitions:
            info.append(f"  - {part.name} ({part.size})")
            if part.filesystem:
                info.append(f"    System plik\u00f3w: {part.filesystem}")
            if part.mountpoint:
                info.append(f"    Punkt montowania: {part.mountpoint}")
        
        device_info = self.query_one("#device_info")
        device_info.update(Panel("\n".join(info)))
    
    async def show_message(self, message: str) -> None:
        """Wy\u015bwietl komunikat dla u\u017cytkownika."""
        await self.query_one("#device_info").update(Panel(message))
    
    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Obs\u0142uga wci\u015bni\u0119cia przycisk\u00f3w."""
        if not self.selected_device:
            self.show_message("Wybierz urz\u0105dzenie USB!")
            return
        
        button_id = event.button.id
        device = self.selected_device
        
        if button_id == "refresh_btn":
            self.refresh_devices()
        
        elif button_id == "format_btn":
            # TODO: Dodaj okno dialogowe z wyborem systemu plik\u00f3w
            self.show_message("Funkcja formatowania zostanie dodana wkr\u00f3tce")
        
        elif button_id == "partition_btn":
            # TODO: Dodaj okno dialogowe z wyborem uk\u0142adu partycji
            self.show_message("Funkcja partycjonowania zostanie dodana wkr\u00f3tce")
        
        elif button_id == "bootable_btn":
            # TODO: Dodaj okno dialogowe z wyborem pliku ISO
            self.show_message("Funkcja tworzenia bootowalnego USB zostanie dodana wkr\u00f3tce")

class USBPartition:
    """Minimalny stub reprezentujący partycję USB używany przez UI."""
    def __init__(self, name: str = "", size: str = "", filesystem: str | None = None, mountpoint: str | None = None):
        self.name = name
        self.size = size
        self.filesystem = filesystem
        self.mountpoint = mountpoint

class USBDevice:
    """Minimalny stub reprezentujący urządzenie USB używany przez UI."""
    def __init__(self, name: str = "", path: str = "", size: str = "", partitions: list | None = None):
        self.name = name
        self.path = path
        self.size = size
        self.partitions = partitions or []

class USBDetector:
    """Prosty stub detektora USB zwracający pustą listę (do zastąpienia implementacją)."""
    def get_usb_devices(self) -> list:
        return []

class USBOperator:
    """Prosty stub operatora USB (do rozszerzenia)."""
    pass

if __name__ == "__main__":
    app = USBManagerApp()
    app.run()