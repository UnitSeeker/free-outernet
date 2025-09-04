import pytest
from pathlib import Path


@pytest.mark.integration
def test_file_operations(temp_dir):
    test_file = temp_dir / "integration_test.txt"
    test_data = "integration test data"
    
    test_file.write_text(test_data)
    assert test_file.exists()
    
    read_data = test_file.read_text()
    assert read_data == test_data


@pytest.mark.integration
def test_multiple_files(mock_file_system):
    input_file = mock_file_system / "input.txt"
    config_file = mock_file_system / "config.json"
    data_file = mock_file_system / "data.bin"
    
    assert input_file.exists()
    assert config_file.exists()
    assert data_file.exists()
    
    assert input_file.read_text() == "test input data"
    assert data_file.read_bytes() == b"\x00\x01\x02\x03"


@pytest.mark.integration
@pytest.mark.slow
def test_slow_integration():
    import time
    start_time = time.time()
    
    time.sleep(0.1)
    
    end_time = time.time()
    assert end_time - start_time >= 0.1