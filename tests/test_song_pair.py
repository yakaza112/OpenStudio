import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from openstudio.song_pair import export_pair, duration

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
class SongPairTest(unittest.TestCase):
    def test_same_backing_two_exports(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for name, freq in (("backing", 220), ("vocal", 440)):
                subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                                f"sine=frequency={freq}:duration=4", str(root / f"{name}.wav")], check=True)
            out = root / "result"
            result = export_pair(root / "backing.wav", root / "vocal.wav", out)
            for name in result["outputs"]:
                self.assertTrue((out / name).is_file())
            self.assertAlmostEqual(duration(out / "instrumental.wav"), 4, places=2)
            self.assertAlmostEqual(duration(out / "vocal_mix.wav"), 4, places=2)
            self.assertNotEqual((out / "instrumental.wav").read_bytes(), (out / "vocal_mix.wav").read_bytes())
            with self.assertRaises(FileExistsError):
                export_pair(root / "backing.wav", root / "vocal.wav", out)

if __name__ == "__main__":
    unittest.main()
