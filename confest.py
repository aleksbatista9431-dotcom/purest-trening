import pytest

@pytest.fixture


def numbers():
    return (10, 5)

def test_add_with(numbers):
    assert add(*numbers) == 15
