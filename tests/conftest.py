import sys
from pathlib import Path

import pytest

# Make project root importable
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import helpers
import main

@pytest.fixture
def urls_file(tmp_path, monkeypatch):
  """Point helpers.FILE at a fresh temp file for each test"""
  path = tmp_path / "short_urls.json"
  monkeypatch.setattr(helpers, "FILE", str(path))
  return path

@pytest.fixture
def client(urls_file):
  """TestClient with an isolated file"""
  from fastapi.testclient import TestClient
  return TestClient(main.app)
