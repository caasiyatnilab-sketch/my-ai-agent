"""Simple JSONL conversation memory."""

from __future__ import annotations

import json
from pathlib import Path

from .providers import Message


class JsonlMemory:
    """Append-only conversation memory suitable for local CLI usage."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self, limit: int = 20) -> list[Message]:
        """Load the last N messages using backward seeking for performance."""
        if not self.path.exists():
            return []

        # Fast backward seeking to avoid reading the entire file into memory.
        # This provides O(limit) performance regardless of file size.
        messages: list[Message] = []
        chunk_size = 4096
        with self.path.open("rb") as f:
            f.seek(0, 2)
            pointer = f.tell()
            buffer = b""
            while pointer > 0 and buffer.count(b"\n") <= limit:
                step = min(pointer, chunk_size)
                pointer -= step
                f.seek(pointer)
                buffer = f.read(step) + buffer

        # Process the last `limit` lines from our tail buffer.
        for line in buffer.splitlines()[-limit:]:
            if not line:
                continue
            try:
                data = json.loads(line)
                messages.append(Message(role=str(data["role"]), content=str(data["content"])))
            except (json.JSONDecodeError, KeyError):
                continue
        return messages

    def append(self, message: Message) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as stream:
            # Using __dict__ instead of asdict() is significantly faster for simple dataclasses.
            stream.write(json.dumps(message.__dict__, ensure_ascii=False) + "\n")
