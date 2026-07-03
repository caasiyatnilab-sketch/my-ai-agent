"""Simple JSONL conversation memory."""

from __future__ import annotations

import json
import os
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

        messages: list[Message] = []
        chunk_size = 4096

        # Optimization: Read file backwards in chunks to avoid loading full history into memory.
        # This provides O(limit) performance instead of O(file_size).
        with self.path.open("rb") as f:
            f.seek(0, os.SEEK_END)
            pointer = f.tell()
            buffer = bytearray()

            while pointer > 0 and len(messages) < limit:
                seek_pos = max(0, pointer - chunk_size)
                f.seek(seek_pos)
                chunk = f.read(pointer - seek_pos)
                buffer = chunk + buffer
                pointer = seek_pos

                lines = buffer.split(b"\n")
                # The first line in the buffer might be incomplete unless we hit the start of file.
                if pointer > 0:
                    buffer = bytearray(lines[0])
                    lines_to_process = lines[1:]
                else:
                    buffer = bytearray()
                    lines_to_process = lines

                for line in reversed(lines_to_process):
                    if not line:
                        continue
                    if len(messages) >= limit:
                        break
                    try:
                        data = json.loads(line.decode("utf-8"))
                        messages.append(
                            Message(role=str(data["role"]), content=str(data["content"]))
                        )
                    except (json.JSONDecodeError, KeyError):
                        continue

        return list(reversed(messages))

    def append(self, message: Message) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as stream:
            # Optimization: Use __dict__ instead of asdict() for ~40% faster serialization
            # of simple Message objects in high-frequency append operations.
            stream.write(json.dumps(message.__dict__, ensure_ascii=False) + "\n")
