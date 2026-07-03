import json
from pathlib import Path
from my_ai_agent.memory import JsonlMemory
from my_ai_agent.providers import Message

def test_jsonl_memory_empty(tmp_path: Path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    assert memory.load() == []

def test_jsonl_memory_single_line(tmp_path: Path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    msg = Message("user", "hello")
    memory.append(msg)

    loaded = memory.load()
    assert len(loaded) == 1
    assert loaded[0] == msg

def test_jsonl_memory_limit(tmp_path: Path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    for i in range(50):
        memory.append(Message("user", f"msg {i}"))

    loaded = memory.load(limit=10)
    assert len(loaded) == 10
    assert loaded[0].content == "msg 40"
    assert loaded[-1].content == "msg 49"

def test_jsonl_memory_chunk_boundary(tmp_path: Path):
    # Test with messages that cross the 4096 byte boundary
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)

    # Each message is approx 100 bytes
    large_content = "x" * 100
    num_messages = 100 # Total ~10KB
    for i in range(num_messages):
        memory.append(Message("user", f"{i:03}_{large_content}"))

    loaded = memory.load(limit=100)
    assert len(loaded) == 100
    for i, msg in enumerate(loaded):
        assert msg.content.startswith(f"{i:03}_")

def test_jsonl_memory_trailing_newline(tmp_path: Path):
    path = tmp_path / "memory.jsonl"
    path.write_text('{"role": "user", "content": "hello"}\n\n', encoding="utf-8")
    memory = JsonlMemory(path)
    loaded = memory.load()
    assert len(loaded) == 1
    assert loaded[0].content == "hello"

def test_jsonl_memory_corrupt_json(tmp_path: Path):
    path = tmp_path / "memory.jsonl"
    path.write_text('{"role": "user", "content": "valid"}\n{invalid json}\n{"role": "user", "content": "also valid"}\n', encoding="utf-8")
    memory = JsonlMemory(path)
    loaded = memory.load()
    assert len(loaded) == 2
    assert loaded[0].content == "valid"
    assert loaded[1].content == "also valid"

def test_jsonl_memory_very_large_message(tmp_path: Path):
    path = tmp_path / "memory.jsonl"
    memory = JsonlMemory(path)
    # Message larger than chunk_size (4096)
    large_content = "y" * 10000
    msg = Message("user", large_content)
    memory.append(msg)

    loaded = memory.load()
    assert len(loaded) == 1
    assert loaded[0].content == large_content
