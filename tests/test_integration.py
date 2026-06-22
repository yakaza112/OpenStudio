"""Integration tests for OpenStudio tools"""

import os
import sys
import pytest
import tempfile

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


class TestMusicTheoryIntegration:
    """Test music theory with tools"""
    
    def test_chord_generator(self):
        from tools.theory.chord_generator import ChordGeneratorTool
        
        tool = ChordGeneratorTool()
        result = tool.execute(key="C", scale="major", num_chords=4)
        
        assert result.success
        assert len(result.data["chords"]) == 4
        assert result.data["key"] == "C"
        assert result.data["scale"] == "major"
    
    def test_melody_generator(self):
        from tools.theory.chord_generator import MelodyGeneratorTool
        
        tool = MelodyGeneratorTool()
        result = tool.execute(key="C", scale="major", length=8)
        
        assert result.success
        assert len(result.data["midi_notes"]) == 8
        assert all(isinstance(n, int) for n in result.data["midi_notes"])
    
    def test_scale_finder(self):
        from tools.theory.chord_generator import ScaleFinderTool
        
        tool = ScaleFinderTool()
        result = tool.execute(notes=["C", "E", "G"])
        
        assert result.success
        assert len(result.data["compatible_scales"]) > 0
        
        # C major should be in the results
        scale_names = [s["scale"] for s in result.data["compatible_scales"]]
        assert "major" in scale_names


class TestAudioAnalysisIntegration:
    """Test audio analysis tools"""
    
    def test_audio_analyzer_creates_test_audio(self, tmp_path):
        """Create test audio and analyze it"""
        import subprocess
        
        # Create simple test tone
        test_file = str(tmp_path / "test.wav")
        cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi",
            "-i", "sine=frequency=440:duration=2",
            test_file
        ]
        subprocess.run(cmd, capture_output=True)
        
        # Analyze
        from tools.analyzers.audio_analyzer import AudioAnalyzerTool
        tool = AudioAnalyzerTool()
        result = tool.execute(test_file, analysis_type="full")
        
        assert result.success
        assert result.data["duration"] > 0
        assert result.data["sample_rate"] == 44100


class TestMixerIntegration:
    """Test mixing tools"""
    
    def test_mixer_creates_mix(self, tmp_path):
        """Create test audio files and mix them"""
        import subprocess
        
        # Create test audio files
        files = []
        for i, freq in enumerate([440, 554, 659]):
            filepath = str(tmp_path / f"track_{i}.wav")
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"sine=frequency={freq}:duration=2",
                filepath
            ]
            subprocess.run(cmd, capture_output=True)
            files.append(filepath)
        
        # Mix
        from tools.processors.mixer import MixerTool
        tool = MixerTool()
        result = tool.execute(
            tracks=[{"path": f, "volume": 1.0} for f in files],
            output_path=str(tmp_path / "mix.wav")
        )
        
        assert result.success
        assert os.path.exists(result.data["path"])


class TestMasteringIntegration:
    """Test mastering tools"""
    
    def test_mastering_chain(self, tmp_path):
        """Create test audio and master it"""
        import subprocess
        
        # Create test audio
        test_file = str(tmp_path / "test.wav")
        cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi",
            "-i", "sine=frequency=440:duration=2",
            test_file
        ]
        subprocess.run(cmd, capture_output=True)
        
        # Master
        from tools.processors.mixer import MasteringTool
        tool = MasteringTool()
        result = tool.execute(
            input_path=test_file,
            output_path=str(tmp_path / "mastered.wav"),
            target_lufs=-14.0
        )
        
        assert result.success
        assert os.path.exists(result.data["path"])


class TestStemSeparationIntegration:
    """Test stem separation (if demucs available)"""
    
    def test_demucs_available(self):
        """Check if demucs is available"""
        from tools.processors.demucs import DemucsTool
        
        tool = DemucsTool()
        assert tool.provider == "demucs"
        assert "stem_separation" in tool.capabilities


class TestFormatConverterIntegration:
    """Test format conversion"""
    
    def test_wav_to_mp3(self, tmp_path):
        """Convert WAV to MP3"""
        import subprocess
        
        # Create WAV
        wav_file = str(tmp_path / "test.wav")
        cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi",
            "-i", "sine=frequency=440:duration=1",
            wav_file
        ]
        subprocess.run(cmd, capture_output=True)
        
        # Convert
        from tools.delivery.format_converter import FormatConverterTool
        tool = FormatConverterTool()
        result = tool.execute(
            input_path=wav_file,
            output_path=str(tmp_path / "test.mp3"),
            format="mp3",
            bitrate="320k"
        )
        
        assert result.success
        assert os.path.exists(result.data["output"])


class TestBudgetIntegration:
    """Test budget with tool usage"""
    
    def test_budget_tracking(self):
        from lib.budget import BudgetManager
        from tools.theory.chord_generator import ChordGeneratorTool
        
        bm = BudgetManager(total_budget=1.00)
        tool = ChordGeneratorTool()
        
        # Execute tool (free)
        result = tool.execute(key="C")
        
        # Track cost
        bm.spend(tool.cost_per_call, tool.provider, "chord_generation")
        
        assert result.success
        assert bm.spent == 0.0
        assert bm.remaining == 1.00


class TestCheckpointIntegration:
    """Test checkpoint with pipeline"""
    
    def test_checkpoint_flow(self, tmp_path):
        from lib.checkpoint import CheckpointManager
        
        cm = CheckpointManager(str(tmp_path))
        
        # Create checkpoint
        cp = cm.create("beat-factory", "research")
        assert cp.status == "running"
        
        # Update with data
        cm.update(
            decisions=[{"key": "Am", "bpm": 85}],
            cost=0.0,
            artifacts=["research.md"]
        )
        
        # Complete
        cm.complete()
        assert cm.current_checkpoint.status == "complete"
        
        # Load and verify
        loaded = cm.load("research")
        assert loaded is not None
        assert loaded.status == "complete"


class TestToolRegistryIntegration:
    """Test tool registry discovery"""
    
    def test_full_discovery(self):
        from tools.registry import registry
        
        registry.discover()
        
        tools = registry.list_tools()
        capabilities = registry.list_capabilities()
        
        # Should find multiple tools
        assert len(tools) >= 10
        assert len(capabilities) >= 20
        
        # Should have key capabilities
        assert "music_generation" in capabilities
        assert "audio_analysis" in capabilities
        assert "audio_mixing" in capabilities
    
    def test_tool_selection(self):
        from tools.registry import registry
        
        registry.discover()
        
        # Select music generation tool
        tool = registry.select("music_generation", {
            "task": "lo-fi beat",
            "budget": 0.0
        })
        
        assert tool is not None
        assert "music_generation" in tool.capabilities


class TestEndToEndIntegration:
    """Test complete workflow"""
    
    def test_beat_factory_workflow(self, tmp_path):
        """Test complete beat factory workflow"""
        from lib.checkpoint import CheckpointManager
        from lib.budget import BudgetManager
        from tools.registry import registry
        
        registry.discover()
        
        # Initialize
        cm = CheckpointManager(str(tmp_path))
        bm = BudgetManager(total_budget=1.00)
        
        # Stage 1: Research
        cp = cm.create("beat-factory", "research")
        cm.update(
            decisions=[{"genre": "lofi", "bpm": 85, "key": "Am"}],
            artifacts=["research.md"]
        )
        cm.complete()
        
        # Stage 2: Compose
        cp = cm.create("beat-factory", "compose")
        
        from tools.theory.chord_generator import ChordGeneratorTool
        chord_tool = ChordGeneratorTool()
        chords = chord_tool.execute(key="Am", progression="i-iv-v-i")
        
        cm.update(
            decisions=[{"chords": chords.data["chords"]}],
            artifacts=["composition.md"]
        )
        cm.complete()
        
        # Verify
        assert len(cm.list_checkpoints()) == 2
        assert bm.spent == 0.0
        
        # Get total cost
        total_cost = cm.get_total_cost()
        assert total_cost == 0.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
