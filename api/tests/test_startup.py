"""Startup in a fresh process: the model must be loaded once, however requests arrive."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

# Staggered requests hit the model at different points of its load. That is
# what broke it; requests sent at exactly the same moment often succeeded.
SCRIPT = """
import json, sys, threading, time
import sentence_transformers
from fastapi.testclient import TestClient
from api.app import main
from api.app.dependencies import get_store_manager

warm = sys.argv[1] == "warm"
app = main.create_app(warm=warm)
statuses = []

def ask(client, index):
    time.sleep(index * 0.1)
    reply = client.post("/api/chat", json={"message": "Can I export captured leads?"})
    statuses.append(reply.status_code)

with TestClient(app, raise_server_exceptions=False) as client:
    loaded = get_store_manager.cache_info().currsize == 1
    threads = [threading.Thread(target=ask, args=(client, i)) for i in range(12)]
    for thread in threads: thread.start()
    for thread in threads: thread.join()

print(json.dumps({"loaded_before_requests": loaded, "statuses": statuses}))
"""


@pytest.mark.parametrize("mode", ["warm", "cold"])
def test_requests_during_model_load_all_succeed(indexed_runtime, mode):
    settings = indexed_runtime[0]
    result = subprocess.run(
        [sys.executable, "-c", SCRIPT, mode],
        cwd=ROOT,
        env={
            **os.environ,
            "CHROMA_PATH": str(settings.chroma_path),
            "KNOWLEDGE_PATH": str(settings.knowledge_path),
            "RAG_RESPONSE_MODE": "retrieval",
        },
        capture_output=True,
        text=True,
        timeout=240,
    )
    assert result.returncode == 0, result.stderr[-2000:]
    report = json.loads(result.stdout.strip().splitlines()[-1])
    assert report["loaded_before_requests"] is (mode == "warm")
    assert report["statuses"] == [200] * 12, result.stderr[-2000:]
