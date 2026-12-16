import pytest


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "req(id): requirement or business rule the test verifies")
