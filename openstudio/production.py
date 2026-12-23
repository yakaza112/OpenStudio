"""Generate one song, split its stems, then export two matching versions."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

import requests
from openstudio.producer import plan_song, configured_llm
from openstudio.song_pair import export_pair

def generate_audio(plan, target, duration=120, language="tr", session=None, sleep=time.sleep):
    if not plan.get("ready_for_generation"):
        raise ValueError("Song plan has not passed review.")
    base = os.getenv("ACESTEP_URL", "").rstrip("/")
    if not base or urlsplit(base).scheme not in ("http", "https"):
        raise RuntimeError("Set ACESTEP_URL to your trusted ACE-Step server.")
    client = session or requests.Session()
    headers = {}
    if os.getenv("ACESTEP_API_KEY"):
        headers["Authorization"] = "Bearer " + os.environ["ACESTEP_API_KEY"]
    def post(path, body):
        res = client.post(base + path, json=body, headers=headers, timeout=60, allow_redirects=False)
        res.raise_for_status()
        obj = res.json()
        if obj.get("code") != 200:
            raise RuntimeError("ACE-Step API returned an error.")
        return obj["data"]
    req = plan["generation_request"]
    if not req["lyrics"].strip():
        raise ValueError("Lyrics are required for a vocal song.")
    submitted = post("/release_task", {"prompt": req["style"], "lyrics": req["lyrics"],
        "audio_duration": duration, "vocal_language": language, "audio_format": "wav",
        "batch_size": 1, "task_type": "text2music", "use_format": False})
    task_id = submitted["task_id"]
    for _ in range(180):
        rows = post("/query_result", {"task_id_list": [task_id]})
        row = next((r for r in rows if r["task_id"] == task_id), None)
        if row and row["status"] == 2:
            raise RuntimeError("ACE-Step generation failed.")
        if row and row["status"] == 1:
            result = row["result"]
            if isinstance(result, str):
                result = json.loads(result)
            path = result[0]["file"]
            url = urlsplit(path)
            if url.scheme or url.netloc or url.path != "/v1/audio":
                raise RuntimeError("Unexpected audio download URL.")
            with client.get(base + path, headers=headers, stream=True, timeout=120, allow_redirects=False) as res:
                res.raise_for_status()
                if res.status_code != 200:
                    raise RuntimeError("Audio download failed.")
                with Path(target).open("xb") as f:
                    total = 0
                    for block in res.iter_content(1024 * 1024):
                        total += len(block)
                        if total > 150 * 1024 * 1024:
                            raise ValueError("Audio exceeds size limit.")
                        f.write(block)
            return {"provider": "ACE-Step", "task_id": task_id}
        sleep(5)
    raise TimeoutError("Generation did not finish within the polling limit.")

def separate(source, output):
    source, output = Path(source), Path(output)
    python = os.getenv("OPENSTUDIO_DEMUCS_PYTHON", sys.executable)
    subprocess.run([python, "-m", "demucs", "-n", "htdemucs", "--two-stems", "vocals",
                    "-o", str(output), str(source)], check=True, timeout=1800)
    root = output / "htdemucs" / source.stem
    return root / "no_vocals.wav", root / "vocals.wav"

def produce(brief, directory, duration=120, language="tr", progress=lambda _: None):
    if not 15 <= duration <= 360:
        raise ValueError("Duration must be 15–360 seconds.")
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=False)
    progress("planning")
    plan = plan_song(brief, configured_llm)
    (directory / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    if not plan["ready_for_generation"]:
        raise RuntimeError("Plan rejected by reviewer; see plan.json.")
    progress("generating")
    metadata = generate_audio(plan, directory / "source.wav", duration, language)
    progress("separating")
    backing, vocals = separate(directory / "source.wav", directory / "stems")
    progress("mastering")
    report = export_pair(backing, vocals, directory / "exports")
    report.update(metadata)
    report["quality_note"] = "Instrumental derived by source separation; residual vocals and artifacts possible. Human listening required."
    (directory / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    progress("done")
    return report
