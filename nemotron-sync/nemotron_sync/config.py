"""Configuration management for nemotron-sync."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


@dataclass
class SyncConfig:
    source: Path
    destination: Path
    dry_run: bool = False
    delete: bool = False
    state_file: Optional[Path] = None
    no_state: bool = False
    chunk_size: int = 1024 * 1024
    verify_checksums: bool = True
    preserve_timestamps: bool = True
    skip_hidden: bool = False
    skip_patterns: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "source": str(self.source),
            "destination": str(self.destination),
            "dry_run": self.dry_run,
            "delete": self.delete,
            "state_file": str(self.state_file) if self.state_file else None,
            "no_state": self.no_state,
            "chunk_size": self.chunk_size,
            "verify_checksums": self.verify_checksums,
            "preserve_timestamps": self.preserve_timestamps,
            "skip_hidden": self.skip_hidden,
            "skip_patterns": self.skip_patterns,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "SyncConfig":
        return cls(
            source=Path(data["source"]),
            destination=Path(data["destination"]),
            dry_run=data.get("dry_run", False),
            delete=data.get("delete", False),
            state_file=Path(data["state_file"]) if data.get("state_file") else None,
            no_state=data.get("no_state", False),
            chunk_size=data.get("chunk_size", 1024 * 1024),
            verify_checksums=data.get("verify_checksums", True),
            preserve_timestamps=data.get("preserve_timestamps", True),
            skip_hidden=data.get("skip_hidden", False),
            skip_patterns=data.get("skip_patterns", []),
        )

    def save(self, path: Path | str) -> None:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path | str) -> "SyncConfig":
        p = Path(path)
        data = json.loads(p.read_text(encoding="utf-8"))
        return cls.from_dict(data)


__all__ = ["SyncConfig"]
