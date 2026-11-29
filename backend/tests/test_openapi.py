from scripts.export_openapi import main


def test_openapi_snapshot_is_current(monkeypatch):
    """Fails if backend/openapi.json is stale. Fix with `poe openapi`."""
    monkeypatch.setattr("sys.argv", ["export_openapi", "--check"])
    assert main() == 0
