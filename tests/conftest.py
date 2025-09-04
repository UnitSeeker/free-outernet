import os
import tempfile
from pathlib import Path
from typing import Generator
import pytest


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    with tempfile.TemporaryDirectory() as tmp_dir:
        yield Path(tmp_dir)


@pytest.fixture
def temp_file(temp_dir: Path) -> Generator[Path, None, None]:
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.write_text("test content")
    yield temp_file_path


@pytest.fixture
def sample_data_file(temp_dir: Path) -> Generator[Path, None, None]:
    data_file = temp_dir / "sample_data.bin"
    data_file.write_bytes(b"sample binary data")
    yield data_file


@pytest.fixture
def mock_config() -> dict:
    return {
        "debug": False,
        "timeout": 30,
        "max_retries": 3,
        "buffer_size": 1024
    }


@pytest.fixture
def sample_kiss_data() -> bytes:
    return b"\xc0\x00hello world\xc0"


@pytest.fixture
def capture_stdout(monkeypatch):
    import io
    import sys
    captured_output = io.StringIO()
    monkeypatch.setattr(sys, 'stdout', captured_output)
    return captured_output


@pytest.fixture
def mock_file_system(tmp_path):
    test_files = {
        "input.txt": "test input data",
        "config.json": '{"setting": "value"}',
        "data.bin": b"\x00\x01\x02\x03"
    }
    
    for filename, content in test_files.items():
        file_path = tmp_path / filename
        if isinstance(content, bytes):
            file_path.write_bytes(content)
        else:
            file_path.write_text(content)
    
    return tmp_path


@pytest.fixture(autouse=True)
def clean_environment():
    original_env = os.environ.copy()
    yield
    os.environ.clear()
    os.environ.update(original_env)


@pytest.fixture
def mock_network_response():
    return {
        "status": 200,
        "data": {"message": "success"},
        "headers": {"content-type": "application/json"}
    }