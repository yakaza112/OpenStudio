"""Basic tests for OpenStudio"""

import pytest
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


class TestMusicTheory:
    """Test music theory utilities"""
    
    def test_note_to_midi(self):
        from lib.theory import MusicTheory
        
        assert MusicTheory.note_to_midi("C4") == 60
        assert MusicTheory.note_to_midi("A4") == 69
        assert MusicTheory.note_to_midi("C5") == 72
    
    def test_midi_to_note(self):
        from lib.theory import MusicTheory
        
        assert MusicTheory.midi_to_note(60) == "C4"
        assert MusicTheory.midi_to_note(69) == "A4"
        assert MusicTheory.midi_to_note(72) == "C5"
    
    def test_get_scale(self):
        from lib.theory import MusicTheory
        
        c_major = MusicTheory.get_scale("C", "major")
        assert c_major.notes == ["C", "D", "E", "F", "G", "A", "B"]
        
        a_minor = MusicTheory.get_scale("A", "minor")
        assert a_minor.notes == ["A", "B", "C", "D", "E", "F", "G"]
    
    def test_get_chord(self):
        from lib.theory import MusicTheory
        
        c_major = MusicTheory.get_chord("C", "major")
        assert c_major.notes == ["C", "E", "G"]
        
        a_minor = MusicTheory.get_chord("A", "minor")
        assert a_minor.notes == ["A", "C", "E"]
    
    def test_get_chords_in_scale(self):
        from lib.theory import MusicTheory
        
        chords = MusicTheory.get_chords_in_scale("C", "major")
        assert len(chords) == 7
        assert chords[0].root == "C"
        assert chords[0].quality == "major"


class TestBudget:
    """Test budget management"""
    
    def test_budget_manager(self):
        from lib.budget import BudgetManager
        
        bm = BudgetManager(total_budget=10.0)
        assert bm.remaining == 10.0
        assert not bm.is_over_budget
        
        bm.spend(5.0, "test", "action")
        assert bm.remaining == 5.0
        
        bm.spend(6.0, "test", "action")
        assert bm.is_over_budget
    
    def test_budget_reserve(self):
        from lib.budget import BudgetManager
        
        bm = BudgetManager(total_budget=10.0)
        assert bm.reserve(3.0)
        assert bm.remaining == 7.0
        
        assert not bm.reserve(8.0)  # Can't reserve more than available


class TestCheckpoint:
    """Test checkpoint system"""
    
    def test_checkpoint_create(self, tmp_path):
        from lib.checkpoint import CheckpointManager
        
        cm = CheckpointManager(str(tmp_path))
        cp = cm.create("test-pipeline", "test-stage")
        
        assert cp.pipeline == "test-pipeline"
        assert cp.stage == "test-stage"
        assert cp.status == "running"
    
    def test_checkpoint_complete(self, tmp_path):
        from lib.checkpoint import CheckpointManager
        
        cm = CheckpointManager(str(tmp_path))
        cm.create("test-pipeline", "test-stage")
        cm.complete()
        
        assert cm.current_checkpoint.status == "complete"


class TestTools:
    """Test tool registry"""
    
    def test_tool_discovery(self):
        from tools.registry import registry
        
        registry.discover()
        tools = registry.list_tools()
        
        # Should find at least some tools
        assert len(tools) > 0
    
    def test_tool_capabilities(self):
        from tools.registry import registry
        
        registry.discover()
        capabilities = registry.list_capabilities()
        
        # Should have core capabilities
        assert "music_generation" in capabilities or "audio_analysis" in capabilities


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
