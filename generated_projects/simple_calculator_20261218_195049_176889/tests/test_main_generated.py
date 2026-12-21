
import importlib.util
from pathlib import Path
import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_FILE = PROJECT_ROOT / 'main.py'

spec = importlib.util.spec_from_file_location(
    "target_module",
    SOURCE_FILE
)

target = importlib.util.module_from_spec(spec)
spec.loader.exec_module(target)



def test_divide_normal():
    assert target.divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        target.divide(10, 0)


