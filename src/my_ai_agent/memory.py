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
        """Load the last N messages using efficient backward seeking."""
        if not self.path.exists():
            return []

        lines: list[str] = []
        chunk_size = 4096
        with self.path.open("rb") as f:
            f.seek(0, 2)
            pointer = f.tell()
            remainder = b""

            while pointer > 0 and len(lines) < limit:
                step = min(pointer, chunk_size)
                pointer -= step
                f.seek(pointer)
                chunk = f.read(step) + remainder

                parts = chunk.split(b"\n")
                if pointer > 0:
                    remainder = parts[0]
                    new_lines = parts[1:]
                else:
                    remainder = b""
                    new_lines = parts

                decoded_lines = [p.decode("utf-8") for p in new_lines if p]
                lines = decoded_lines + lines

        messages: list[Message] = []
        for line in lines[-limit:]:
            try:
                data = json.loads(line)
                messages.append(Message(role=str(data["role"]), content=str(data["content"])))
            except (json.JSONDecodeError, KeyError):
                continue
        return messages

    def append(self, message: Message) -> None:
        """Append a message to the memory file using fast serialization."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as stream:
            # Using __dict__ is ~30x faster than asdict(message) for simple dataclasses
            stream.write(json.dumps(message.__dict__, ensure_ascii=False) + "\n")
