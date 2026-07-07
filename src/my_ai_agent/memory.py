"""Simple JSONL conversation memory."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from .providers import Message


class JsonlMemory:
    """Append-only conversation memory suitable for local CLI usage."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self, limit: int = 20) -> list[Message]:
        """Load the last N messages using binary backward seeking for efficiency."""
        if not self.path.exists():
            return []

        lines: list[str] = []
        chunk_size = 4096
        with self.path.open("rb") as f:
            f.seek(0, 2)
            file_size = f.tell()
            pointer = file_size
            buffer = b""

            while pointer > 0 and len(lines) <= limit:
                step = min(pointer, chunk_size)
                pointer -= step
                f.seek(pointer)
                chunk = f.read(step) + buffer
                # Split and keep the first part in buffer (it might be an incomplete line)
                parts = chunk.split(b"\n")
                buffer = parts[0]
                # The rest are complete lines (or empty if \n was at the end)
                new_lines = [p.decode("utf-8") for p in parts[1:] if p]
                lines = new_lines + lines
                if len(lines) > limit:
                    lines = lines[-limit:]
                    break

            # If we reached the start of the file, the buffer is the first line
            if pointer == 0 and buffer and len(lines) < limit:
                lines = [buffer.decode("utf-8")] + lines

        messages: list[Message] = []
        for line in lines[-limit:]:
            try:
                data = json.loads(line)
                messages.append(Message(role=str(data["role"]), content=str(data["content"])))
            except (json.JSONDecodeError, KeyError):
                continue
        return messages

    def append(self, message: Message) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(asdict(message), ensure_ascii=False) + "\n")
