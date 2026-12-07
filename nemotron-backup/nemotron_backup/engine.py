"""Backup and restore logic over ChunkStore."""

from __future__ import annotations

import os
from pathlib import Path

from .store import ChunkStore, iter_chunks


def _sha_block(block: bytes) -> str:
    import hashlib

    return hashlib.sha256(block).hexdigest()


def backup(source: Path | str, repo: Path | str, snapshot_name: str) -> dict:
    """Create an incremental deduplicated snapshot of *source* into *repo*."""
    source = Path(source)
    store = ChunkStore(repo)
    try:
        if not source.is_dir():
            raise NotADirectoryError(f"source is not a directory: {source}")
        snap_id = store.record_snapshot(snapshot_name, str(source))
        stats = {"files": 0, "chunks_new": 0, "chunks_total": 0, "bytes": 0}
        for dirpath, _dirs, filenames in os.walk(source):
            for name in filenames:
                fpath = Path(dirpath) / name
                if not fpath.is_file() or fpath.is_symlink():
                    continue
                relpath = fpath.relative_to(source).as_posix()
                chunk_shas: list[str] = []
                total = 0
                for block in iter_chunks(fpath):
                    existing = store.has(_sha_block(block))
                    sha, was_new = store.put(block)
                    if was_new:
                        stats["chunks_new"] += 1
                    stats["chunks_total"] += 1
                    chunk_shas.append(sha)
                    total += len(block)
                stats["files"] += 1
                stats["bytes"] += total
                store.record_file(snap_id, relpath, total, chunk_shas)
        store.update_snapshot_stats(snap_id, stats["files"], stats["bytes"])
        return stats
    finally:
        store.close()


def restore(snapshot_name: str, repo: Path | str, dest: Path | str) -> dict:
    """Restore *snapshot_name* from *repo* into *dest*."""
    repo = Path(repo)
    dest = Path(dest)
    store = ChunkStore(repo)
    try:
        snap = store.get_snapshot(snapshot_name)
        if snap is None:
            raise KeyError(f"snapshot not found: {snapshot_name}")
        dest.mkdir(parents=True, exist_ok=True)
        stats = {"files": 0, "bytes": 0}
        for finfo in snap["files"]:
            out_path = dest / finfo["relpath"]
            out_path.parent.mkdir(parents=True, exist_ok=True)
            with open(out_path, "wb") as handle:
                for sha in finfo["chunk_shas"]:
                    handle.write(store.get(sha))
            stats["files"] += 1
            stats["bytes"] += finfo["size"]
        return stats
    finally:
        store.close()


def verify(repo: Path | str) -> dict:
    """Verify every recorded chunk exists and matches its SHA-256."""
    repo = Path(repo)
    store = ChunkStore(repo)
    try:
        rows = store.conn.execute("SELECT sha256, size FROM chunks").fetchall()
        ok = 0
        bad = 0
        missing = 0
        import hashlib

        for sha, size in rows:
            p = store._chunk_path(sha)
            if not p.exists():
                missing += 1
                continue
            import zlib

            try:
                data = zlib.decompress(p.read_bytes())
                if len(data) != size or hashlib.sha256(data).hexdigest() != sha:
                    bad += 1
                else:
                    ok += 1
            except zlib.error:
                bad += 1
        return {"ok": ok, "bad": bad, "missing": missing, "total": len(rows)}
    finally:
        store.close()


__all__ = ["backup", "restore", "verify"]
