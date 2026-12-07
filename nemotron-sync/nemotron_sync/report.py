"""Human-readable and JSON change reports for synchronization runs."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


@dataclass
class ChangeReport:
    source: str
    destination: str
    dry_run: bool
    copied: list[str] = field(default_factory=list)
    skipped: list[str] = field(default_factory=list)
    deleted: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def add_copied(self, relpath: str) -> None:
        self.copied.append(relpath)

    def add_skipped(self, relpath: str) -> None:
        self.skipped.append(relpath)

    def add_deleted(self, relpath: str) -> None:
        self.deleted.append(relpath)

    def add_error(self, relpath: str) -> None:
        self.errors.append(relpath)

    def summary(self) -> dict:
        return {
            "source": self.source,
            "destination": self.destination,
            "dry_run": self.dry_run,
            "copied_count": len(self.copied),
            "skipped_count": len(self.skipped),
            "deleted_count": len(self.deleted),
            "errors_count": len(self.errors),
            "copied": self.copied,
            "skipped": self.skipped,
            "deleted": self.deleted,
            "errors": self.errors,
        }

    def to_json(self) -> str:
        return json.dumps(self.summary(), indent=2, ensure_ascii=False)

    def to_text(self) -> str:
        lines = [
            f"Sync report: {self.source} -> {self.destination}",
            f"Dry run: {self.dry_run}",
            f"Copied: {len(self.copied)}",
            f"Skipped: {len(self.skipped)}",
            f"Deleted: {len(self.deleted)}",
            f"Errors: {len(self.errors)}",
            "",
        ]
        if self.copied:
            lines.append("Copied files:")
            for item in self.copied:
                lines.append(f"  + {item}")
        if self.skipped:
            lines.append("Skipped (unchanged):")
            for item in self.skipped:
                lines.append(f"  = {item}")
        if self.deleted:
            lines.append("Deleted from destination:")
            for item in self.deleted:
                lines.append(f"  - {item}")
        if self.errors:
            lines.append("Errors:")
            for item in self.errors:
                lines.append(f"  ! {item}")
        return "\n".join(lines)

    def save_json(self, path: Path | str) -> None:
        Path(path).write_text(self.to_json(), encoding="utf-8")

    def save_text(self, path: Path | str) -> None:
        Path(path).write_text(self.to_text(), encoding="utf-8")


__all__ = ["ChangeReport"]
