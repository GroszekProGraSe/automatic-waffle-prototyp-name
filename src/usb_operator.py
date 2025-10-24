#!/usr/bin/env python3
"""
Modu\u0142 do operacji na urz\u0105dzeniach USB (formatowanie, partycjonowanie).
"""
import json
import subprocess
from dataclasses import dataclass
from typing import List, Optional, Dict
from pathlib import Path
import subprocess
from pathlib import Path

class USBOperator:
    """Klasa do wykonywania operacji na urz\u0105dzeniach USB."""
    
    def __init__(self, config_path: str = "config.json"):
        """Inicjalizacja z konfiguracj\u0105."""
        self.config = self._load_config(config_path)
    
    def _load_config(self, config_path: str) -> Dict:
        """Wczytaj konfiguracj\u0119 z pliku JSON."""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"B\u0142\u0105d podczas \u0142adowania konfiguracji: {e}")
            return {}
    
    def format_partition(self, device_path: str, filesystem: str) -> bool:
        """Formatuj partycj\u0119 wybranym systemem plik\u00f3w."""
        try:
            format_config = self.config.get("default_formats", {}).get(filesystem)
            if not format_config:
                print(f"Nieobs\u0142ugiwany system plik\u00f3w: {filesystem}")
                return False
            
            cmd = format_config["command"].split() + [device_path]
            subprocess.run(cmd, check=True)
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"B\u0142\u0105d podczas formatowania: {e}")
            return False
    
    def create_partition_table(self, device_path: str, layout: str = "single") -> bool:
        """Utwórz nową tablicę partycji używając fdisk."""
        try:
            layout_config = self.config.get("partition_layouts", {}).get(layout)
            if not layout_config:
                print(f"Nieznany układ partycji: {layout}")
                return False

            # Utwórz nową tablicę partycji GPT
            cmd = ["fdisk", device_path]
            p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            if layout == "single":
                # Komendy fdisk: g (nowa tablica GPT), n (nowa partycja), w (zapisz)
                p.communicate("g\nn\n\n\n\nw\n")
            else:
                # Dla wielu partycji
                commands = ["g"]  # Nowa tablica GPT
                start_sector = 2048  # Standardowy początek
                
                for i, part_config in enumerate(layout_config.get("partitions", []), 1):
                    size = part_config["size"]
                    commands.extend(["n", str(i), str(start_sector)])
                    
                    if size.lower() == "max":
                        commands.append("")  # Użyj reszty dysku
                    else:
                        # Oblicz rozmiar w sektorach (512 bajtów)
                        size_bytes = self._parse_size(size, 0)
                        sectors = size_bytes // 512
                        commands.append(str(start_sector + sectors))
                    
                    if part_config.get("bootable"):
                        commands.extend(["t", str(i), "1"])  # Typ EFI System
                    
                    start_sector += sectors + 2048  # Odstęp między partycjami
                
                commands.append("w")  # Zapisz zmiany
                p.communicate("\n".join(commands) + "\n")
            
            return True
            
        except Exception as e:
            print(f"Błąd podczas tworzenia partycji: {e}")
            return False
        """Utw\u00f3rz now\u0105 tablic\u0119 partycji."""
        try:
            # Otw\u00f3rz urz\u0105dzenie
            device = parted.getDevice(device_path)
            disk = parted.freshDisk(device, "gpt")
            
            layout_config = self.config.get("partition_layouts", {}).get(layout)
            if not layout_config:
                print(f"Nieznany uk\u0142ad partycji: {layout}")
                return False
            
            if layout == "single":
                # Utw\u00f3rz jedn\u0105 partycj\u0119 na ca\u0142e urz\u0105dzenie
                geometry = parted.Geometry(device=device, start=1, length=device.length - 1)
                partition = parted.Partition(disk=disk,
                                          type=parted.PARTITION_NORMAL,
                                          geometry=geometry)
                disk.addPartition(partition=partition,
                                constraint=device.optimalAlignedConstraint)
            else:
                # Utw\u00f3rz partycje wed\u0142ug konfiguracji
                start = 1
                for part_config in layout_config.get("partitions", []):
                    size_bytes = self._parse_size(part_config["size"], device.length)
                    geometry = parted.Geometry(device=device,
                                            start=start,
                                            length=size_bytes // device.sectorSize)
                    partition = parted.Partition(disk=disk,
                                              type=parted.PARTITION_NORMAL,
                                              geometry=geometry)
                    if part_config.get("bootable"):
                        partition.setFlag(parted.PARTITION_BOOT)
                    disk.addPartition(partition=partition,
                                    constraint=device.optimalAlignedConstraint)
                    start += geometry.length
            
            # Zapisz zmiany
            disk.commit()
            return True
            
        except Exception as e:
            print(f"B\u0142\u0105d podczas tworzenia partycji: {e}")
            return False
    
    def _parse_size(self, size_str: str, total_sectors: int) -> int:
        """Parsuj rozmiar partycji z formatu tekstowego na bajty."""
        if size_str.lower() == "max":
            return total_sectors
        
        units = {
            "K": 1024,
            "M": 1024**2,
            "G": 1024**3,
            "T": 1024**4
        }
        
        size = size_str[:-1]
        unit = size_str[-1].upper()
        
        try:
            return int(float(size) * units[unit])
        except:
            return 0
    
    def create_bootable_usb(self, device_path: str, iso_path: str) -> bool:
        """Utw\u00f3rz bootowalny pendrive z obrazu ISO."""
        try:
            cmd = ["dd", f"if={iso_path}", f"of={device_path}", "bs=4M", "status=progress"]
            subprocess.run(cmd, check=True)
            return True
        except subprocess.CalledProcessError as e:
            print(f"B\u0142\u0105d podczas tworzenia bootowalnego USB: {e}")
            return False
            
    def mount_device(self, device_path: str, mount_point: Optional[str] = None) -> str:
        """Zamontuj urz\u0105dzenie w podanym punkcie montowania."""
        try:
            if not mount_point:
                # Generuj tymczasowy punkt montowania
                mount_point = Path("/tmp/usb_mount")
                mount_point.mkdir(exist_ok=True)
            
            cmd = ["mount", device_path, str(mount_point)]
            subprocess.run(cmd, check=True)
            return str(mount_point)
            
        except subprocess.CalledProcessError as e:
            print(f"B\u0142\u0105d podczas montowania: {e}")
            return ""

    def unmount_device(self, device_path: str) -> bool:
        """Odmontuj urz\u0105dzenie."""
        try:
            cmd = ["umount", device_path]
            subprocess.run(cmd, check=True)
            return True
        except subprocess.CalledProcessError as e:
            print(f"B\u0142\u0105d podczas odmontowywania: {e}")
            return False