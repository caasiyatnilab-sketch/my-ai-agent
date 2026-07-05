import json
from pathlib import Path
import pytest
from my_ai_agent.memory import JsonlMemory
from my_ai_agent.providers import Message

def test_jsonl_memory_load_empty(tmp_path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    assert memory.load() == []

def test_jsonl_memory_append_load(tmp_path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    msg1 = Message(role="user", content="hello")
    msg2 = Message(role="assistant", content="hi there")

    memory.append(msg1)
    memory.append(msg2)

    loaded = memory.load()
    assert len(loaded) == 2
    assert loaded[0] == msg1
    assert loaded[1] == msg2

def test_jsonl_memory_load_limit(tmp_path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    for i in range(10):
        memory.append(Message(role="user", content=f"msg {i}"))

    loaded = memory.load(limit=3)
    assert len(loaded) == 3
    assert loaded[0].content == "msg 7"
    assert loaded[1].content == "msg 8"
    assert loaded[2].content == "msg 9"

def test_jsonl_memory_load_large_file(tmp_path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    # Use larger chunks to cross block boundaries
    for i in range(100):
        memory.append(Message(role="user", content="x" * 100 + f" msg {i}"))

    loaded = memory.load(limit=5)
    assert len(loaded) == 5
    assert loaded[-1].content.endswith("msg 99")
    assert loaded[0].content.endswith("msg 95")

def test_jsonl_memory_corrupted_line(tmp_path):
    path = tmp_path / "memory.jsonl"
    path.write_text('{"role": "user", "content": "good"}\n{invalid}\n{"role": "user", "content": "also good"}', encoding="utf-8")

    memory = JsonlMemory(path)
    loaded = memory.load()
    assert len(loaded) == 2
    assert loaded[0].content == "good"
    assert loaded[1].content == "also good"

def test_jsonl_memory_trailing_newline(tmp_path):
    path = tmp_path / "memory.jsonl"
    path.write_text('{"role": "user", "content": "one"}\n\n', encoding="utf-8")

    memory = JsonlMemory(path)
    loaded = memory.load()
    assert len(loaded) == 1
    assert loaded[0].content == "one"
