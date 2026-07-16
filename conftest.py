import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))

_SHARED_MODULE_NAMES = ("app_vulnerable", "app_secure")


def pytest_collectstart(collector):
    if isinstance(collector, pytest.Module):
        for name in _SHARED_MODULE_NAMES:
            sys.modules.pop(name, None)
