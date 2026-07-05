"""Simple JSONL conversation memory."""

from __future__ import annotations

from dataclasses import asdict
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

        file_size = self.path.stat().st_size
        if file_size == 0:
            return []

        lines: list[str] = []
        chunk_size = 4096
        with self.path.open("rb") as f:
            f.seek(0, 2)
            pos = f.tell()
            buffer = b""

            while pos > 0 and len(lines) < limit:
                read_size = min(pos, chunk_size)
                pos -= read_size
                f.seek(pos)
                chunk = f.read(read_size)
                buffer = chunk + buffer

                parts = buffer.split(b"\n")
                # If we're not at the start, the first part may be incomplete.
                if pos > 0:
                    lines_in_chunk = parts[1:]
                    buffer = parts[0]
                else:
                    lines_in_chunk = parts
                    buffer = b""

                for line in reversed(lines_in_chunk):
                    if line.strip():
                        lines.append(line.decode("utf-8"))
                        if len(lines) >= limit:
                            break

        messages: list[Message] = []
        for line in reversed(lines):
            try:
                data = json.loads(line)
                messages.append(Message(role=str(data["role"]), content=str(data["content"])))
            except (json.JSONDecodeError, KeyError):
                continue
        return messages

    def append(self, message: Message) -> None:
        """Append a message to the JSONL file efficiently."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as stream:
            # Using __dict__ is faster than asdict() for simple Message objects.
            stream.write(json.dumps(message.__dict__, ensure_ascii=False) + "\n")
