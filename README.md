# USB Manager - Interaktywny skrypt TUI

Aplikacja terminalowa (TUI) do zarz\u0105dzania urz\u0105dzeniami USB, umo\u017cliwiaj\u0105ca:

- Wykrywanie pod\u0142\u0105czonych urz\u0105dze\u0144 USB
- Formatowanie partycji
- Tworzenie i zarz\u0105dzanie partycjami
- Tworzenie bootowalnych pendrive'\u00f3w

## Wymagania systemowe

- Python 3.8+
- Zale\u017cno\u015bci systemowe:

  ```bash
  sudo apt install python3-pip python3-parted
  ```

## Instalacja
1. Klonowanie repozytorium:

   ```bash
   git clone https://github.com/TWOJ_USERNAME/usb-manager-tui.git
   cd usb-manager-tui
   ```
2. Instalacja zale\u017cno\u015bci Pythona:

   ```bash
   pip install -r requirements.txt
   ```
   pip install -r requirements.txt
   ```
1. Uruchom aplikacj\u0119:

   ```bash
   sudo python3 src/main.py
   ```

   > Uwaga: Wymagane uprawnienia roota do operacji na urz\u0105dzeniach
   sudo python3 src/main.py
   ```
   > Uwaga: Wymagane uprawnienia roota do operacji na urz\u0105dzeniach

2. Skr\u00f3ty klawiszowe:

   - `q` - wyj\u015bcie
   - `r` - od\u015bwie\u017cenie listy urz\u0105dze\u0144

## Konfiguracja
Ustawienia dost\u0119pne w pliku `config.json`:

- Domy\u015blne systemy plik\u00f3w
- Uk\u0142ady partycji
- \u015acie\u017cki do obraz\u00f3w ISO
- Ustawienia bezpiecze\u0144stwa
- Ustawienia bezpiecze\u0144stwa

## Bezpiecze\u0144stwo

- Aplikacja wymaga uprawnie\u0144 roota do operacji na urz\u0105dzeniach
- Przed ka\u017cd\u0105 operacj\u0105 formatowania wymagane jest potwierdzenie
- Automatyczne kopie zapasowe tablicy partycji
- Zabezpieczenia przed przypadkowym nadpisaniem systemowych dysk\u00f3w

## Licencja

MIT License