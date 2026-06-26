# =============================================================================
# history.py - Search History Manager
# =============================================================================

import os
from config import HISTORY_FILE, MAX_HISTORY_ENTRIES


class HistoryManager:
    """Manages persistent search history stored in a plain text file."""

    def __init__(self, filepath: str = HISTORY_FILE):
        self.filepath = filepath

    def add(self, city_label: str) -> None:
        """Append a new city to the history file."""
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"{city_label} | {timestamp}"
        existing = self._read_all()
        existing.append(entry)
        self._write_all(existing[-MAX_HISTORY_ENTRIES:])

    def get_recent(self, n: int) -> list:
        """Return the N most recently searched city labels."""
        all_entries = self._read_all()
        recent = all_entries[-n:][::-1]
        return [e.split(" | ")[0] if " | " in e else e for e in recent]

    def clear(self) -> None:
        """Clear all search history."""
        self._write_all([])

    def _read_all(self) -> list:
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                return [line.strip() for line in f if line.strip()]
        except OSError:
            return []

    def _write_all(self, entries: list) -> None:
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                f.write("\n".join(entries) + ("\n" if entries else ""))
        except OSError as e:
            print(f"  ⚠   Could not save history: {e}")