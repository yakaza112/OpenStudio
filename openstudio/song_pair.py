"""Export a vocal mix and its matching instrumental from aligned audio stems."""
import argparse
import json
import subprocess
from pathlib import Path

RATE = 44100

def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout

def duration(path):
    raw = run("ffprobe", "-v", "error", "-select_streams", "a:0",
              "-show_entries", "format=duration", "-of", "json", str(path))
    return float(json.loads(raw)["format"]["duration"])

def export_pair(backing, vocal, output, vocal_db=0.0):
    backing, vocal, output = map(Path, (backing, vocal, output))
    if not backing.is_file() or not vocal.is_file():
        raise ValueError("Both aligned audio stems are required.")
    if backing.resolve() == vocal.resolve():
        raise ValueError("Backing and vocal must be separate stems.")
    length = duration(backing)
    if length <= 0 or abs(length - duration(vocal)) > 0.25:
        raise ValueError("Stems must share the same timeline and duration.")
    output.mkdir(parents=True, exist_ok=True)
    files = [output / n for n in ("instrumental.wav", "vocal_mix.wav", "instrumental.mp3", "vocal_mix.mp3", "production.json")]
    if any(p.exists() for p in files):
        raise FileExistsError("Choose an unused output directory.")
    base = f"aresample={RATE},aformat=channel_layouts=stereo,apad,atrim=duration={length:.6f}"
    master = "loudnorm=I=-14:TP=-1.5:LRA=11"
    def ff(*args):
        run("ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-n", *args)
    ff("-i", str(backing), "-af", f"{base},{master}", "-ar", str(RATE), "-c:a", "pcm_s24le", str(files[0]))
    ff("-i", str(backing), "-i", str(vocal), "-filter_complex",
       f"[0:a]{base}[b];[1:a]{base},volume={float(vocal_db)}dB[v];[b][v]amix=inputs=2:duration=first:normalize=0,{master}[m]",
       "-map", "[m]", "-ar", str(RATE), "-c:a", "pcm_s24le", str(files[1]))
    for src, dst in zip(files[:2], files[2:4]):
        ff("-i", str(src), "-c:a", "libmp3lame", "-b:a", "320k", str(dst))
    report = {"backing": backing.name, "vocal": vocal.name, "duration_seconds": length,
              "vocal_gain_db": float(vocal_db), "target_lufs": -14, "sample_rate": RATE,
              "outputs": [p.name for p in files[:4]],
              "notes": "Same backing input; separate mastering may change loudness. Alignment must be checked by ear."}
    files[4].write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--backing", required=True)
    p.add_argument("--vocal", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--vocal-db", type=float, default=0)
    a = p.parse_args()
    print(json.dumps(export_pair(a.backing, a.vocal, a.output, a.vocal_db), indent=2))

if __name__ == "__main__":
    main()
