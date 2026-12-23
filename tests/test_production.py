import json
from pathlib import Path
import pytest
from openstudio.production import generate_audio

class Response:
    def __init__(self, data=None, audio=None):
        self.data, self.audio = data, audio
        self.status_code = 200
    def raise_for_status(self): pass
    def json(self): return {"code": 200, "data": self.data}
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def iter_content(self, size): yield self.audio

class Client:
    def __init__(self, url="/v1/audio?path=demo.wav"):
        self.url = url
        self.calls = []
    def post(self, url, **kwargs):
        self.calls.append((url, kwargs["json"]))
        if url.endswith("/release_task"):
            return Response({"task_id": "test"})
        return Response([{"task_id": "test", "status": 1, "result": json.dumps([{"file": self.url}])}])
    def get(self, url, **kwargs): return Response(audio=b"test fixture")

PLAN = {"ready_for_generation": True, "generation_request": {"style": "pop", "lyrics": "test"}}

def test_one_generation_and_download(monkeypatch, tmp_path):
    monkeypatch.setenv("ACESTEP_URL", "http://localhost:8001")
    client = Client()
    result = generate_audio(PLAN, tmp_path / "song.wav", session=client)
    assert result["task_id"] == "test"
    assert client.calls[0][1]["batch_size"] == 1
    assert (tmp_path / "song.wav").read_bytes() == b"test fixture"

def test_rejects_external_audio_url(monkeypatch, tmp_path):
    monkeypatch.setenv("ACESTEP_URL", "http://localhost:8001")
    with pytest.raises(RuntimeError):
        generate_audio(PLAN, tmp_path / "song.wav", session=Client("https://example.com/audio"))

def test_rejected_plan(tmp_path):
    with pytest.raises(ValueError):
        generate_audio({"ready_for_generation": False}, tmp_path / "song.wav")
