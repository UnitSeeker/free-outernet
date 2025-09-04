import pytest


@pytest.mark.unit
def test_sample_unit_test():
    assert 1 + 1 == 2, "Basic arithmetic should work"


@pytest.mark.unit
def test_with_fixture(mock_config):
    assert "debug" in mock_config
    assert mock_config["debug"] is False


@pytest.mark.unit
def test_with_temp_file(temp_file):
    content = temp_file.read_text()
    assert content == "test content"


@pytest.mark.unit
def test_string_operations():
    test_string = "hello world"
    assert test_string.upper() == "HELLO WORLD"
    assert test_string.split() == ["hello", "world"]


@pytest.mark.unit
def test_list_operations():
    test_list = [1, 2, 3, 4, 5]
    assert len(test_list) == 5
    assert sum(test_list) == 15
    assert test_list[0] == 1
    assert test_list[-1] == 5