"""Pytest configuration and shared fixtures."""
import pytest


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "skipif: skip test if condition is true"
    )
