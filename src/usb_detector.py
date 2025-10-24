#!/usr/bin/env python3
"""
Modu\u0142 do wykrywania i analizy urz\u0105dze\u0144 USB.
"""
import json
import subprocess
from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class USBDevice:
    """Reprezentacja urz\u0105dzenia USB."""
    name: str
    path: str
    size: str
    type: str
    mountpoint: Optional[str]
    partitions: List['USBPartition']

@dataclass
class USBPartition:
    """Reprezentacja partycji na urz\u0105dzeniu USB."""
    name: str
    size: str
    type: str
    filesystem: Optional[str]
    mountpoint: Optional[str]

class USBDetector:
    """Klasa do wykrywania i analizy urz\u0105dze\u0144 USB."""
    
    def __init__(self):
        """Inicjalizacja detektora USB."""
        self.devices: List[USBDevice] = []
    
    def get_usb_devices(self) -> List[USBDevice]:
        """Wykryj wszystkie pod\u0142\u0105czone urz\u0105dzenia USB."""
        try:
            # Uruchom lsblk w formacie JSON
            cmd = ["lsblk", "-J", "-o", "NAME,PATH,SIZE,TYPE,MOUNTPOINT,FSTYPE"]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            data = json.loads(result.stdout)
            
            # Parsuj wynik
            self.devices = []
            for device in data.get("blockdevices", []):
                if self._is_usb_device(device):
                    usb_device = self._parse_device(device)
                    self.devices.append(usb_device)
            
            return self.devices
        
        except subprocess.CalledProcessError as e:
            print(f"B\u0142\u0105d podczas wykonywania lsblk: {e}")
            return []
        except json.JSONDecodeError as e:
            print(f"B\u0142\u0105d podczas parsowania JSON: {e}")
            return []
    
    def _is_usb_device(self, device: Dict) -> bool:
        """Sprawd\u017a czy urz\u0105dzenie jest USB."""
        # Sprawd\u017a \u015bcie\u017ck\u0119 w /sys/block, czy urz\u0105dzenie jest USB
        name = device.get("name", "")
        try:
            cmd = ["readlink", "-f", f"/sys/block/{name}"]
            result = subprocess.run(cmd, capture_output=True, text=True)
            return "usb" in result.stdout.lower()
        except:
            return False
    
    def _parse_device(self, device: Dict) -> USBDevice:
        """Parsuj informacje o urz\u0105dzeniu z danych JSON."""
        partitions = []
        for child in device.get("children", []):
            partition = USBPartition(
                name=child.get("name", ""),
                size=child.get("size", ""),
                type=child.get("type", ""),
                filesystem=child.get("fstype"),
                mountpoint=child.get("mountpoint")
            )
            partitions.append(partition)
        
        return USBDevice(
            name=device.get("name", ""),
            path=device.get("path", ""),
            size=device.get("size", ""),
            type=device.get("type", ""),
            mountpoint=device.get("mountpoint"),
            partitions=partitions
        )

if __name__ == "__main__":
    # Test modu\u0142u
    detector = USBDetector()
    devices = detector.get_usb_devices()
    for device in devices:
        print(f"\nZnaleziono urz\u0105dzenie: {device.name} ({device.size})")
        for partition in device.partitions:
            print(f"  Partycja: {partition.name} {partition.size} "
                  f"{partition.filesystem or 'bez systemu plik\u00f3w'}")