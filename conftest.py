# -*- coding: utf-8 -*-
"""Root pytest configuration for CWD-independent temp directory handling."""


def pytest_configure(config):
    """Anchor pytest basetemp to repo root when not explicitly provided (T-20261114-932985855)."""
    if config.option.basetemp is None:
        config.option.basetemp = str(config.rootpath / ".pytest_temp")
