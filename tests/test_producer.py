from openstudio.producer import plan_song, REQUIRED

def test_agents_share_previous_results_and_review():
    seen = []
    def fake(role, task, state):
        assert list(state["stages"]) == seen
        seen.append(role)
        if role == "reviewer":
            return {"approved": True, "corrections": []}
        return {key: "test" for key in REQUIRED[role]}
    result = plan_song("Turkish pop song", fake)
    assert len(seen) == 6
    assert result["ready_for_generation"]
    assert result["generation_request"]["deliverables"] == ["vocal_mix", "matching_instrumental"]

def test_review_blocks_generation():
    def fake(role, task, state):
        if role == "reviewer":
            return {"approved": False, "corrections": ["revise melody"]}
        return {key: "test" for key in REQUIRED[role]}
    assert not plan_song("test", fake)["ready_for_generation"]
