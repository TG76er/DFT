from __future__ import annotations
import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from ui.main_window import create_main_window

def main():
    # Choose a library folder (where DB + cache live)
    library_dir = Path.home() / "AssetLabelerLibrary"
    library_dir.mkdir(parents=True, exist_ok=True)

    app = QApplication(sys.argv)
    win = create_main_window(library_dir=library_dir)
    win.resize(1200, 800)
    win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
