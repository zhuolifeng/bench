import importlib.util
from pathlib import Path


def test_generated_contract():
    generated = Path(__file__).resolve().parents[1] / "generated" / "user_pb.py"
    spec = importlib.util.spec_from_file_location("user_pb", generated)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.SCHEMA_VERSION == "1.2"
    assert module.NORMALIZATION_MODE == "normalized"
    assert module.FIELDS == ["id", "email"]
