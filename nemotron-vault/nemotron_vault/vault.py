"""High-level vault API."""

from __future__ import annotations

from pathlib import Path

from .store import VaultStore


class Vault:
    def __init__(self, path: Path | str, password: str) -> None:
        self.store = VaultStore(path, password)

    def set_secret(self, name: str, value: str) -> None:
        self.store.set(name, value)

    def get_secret(self, name: str) -> str | None:
        return self.store.get(name)

    def remove_secret(self, name: str) -> bool:
        return self.store.delete(name)

    def list_secrets(self) -> list[str]:
        return self.store.list()

    def close(self) -> None:
        self.store.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()


__all__ = ["Vault"]
