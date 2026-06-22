# Checkpoint Protocol

## Purpose
Manage state persistence and human approval points.

## Checkpoint Structure

```json
{
  "pipeline": "beat-factory",
  "project": "lofi-study-beat",
  "stage": "compose",
  "status": "completed|in_progress|awaiting_human|failed",
  "timestamp": "2026-06-22T12:00:00Z",
  "artifacts": {
    "composition": {
      "key": "Am",
      "bpm": 85,
      "chords": ["Am7", "Dm7", "Em7", "Am7"],
      "structure": ["intro", "main", "outro"]
    }
  },
  "decisions": [
    {
      "stage": "compose",
      "choice": "key",
      "selected": "Am",
      "alternatives": ["Cm", "Dm"],
      "reasoning": "Minor key fits lo-fi mood"
    }
  ],
  "cost_so_far": 0.10,
  "artifacts_paths": ["output/composition.json"]
}
```

## When to Checkpoint

### Auto-Checkpoint (No Approval)
- Technical stages (mix, master, deliver)
- Low-cost operations
- Non-creative decisions

### Human Approval Required
- Creative stages (research, compose, arrange)
- High-cost operations (>$0.50)
- Major creative decisions

### Pipeline Manifest Settings
```yaml
stages:
  - id: compose
    human_approval_default: true  # Requires approval
  - id: mix
    human_approval_default: false  # Auto-proceed
```

## Approval Presentation

### Format
```
STAGE COMPLETE: [Stage Name]

Summary:
- [Key decision 1]
- [Key decision 2]

Cost: $[amount]
Total spent: $[total]

Options:
1. Approve and continue
2. Request revision
3. Abort

What would you like to do?
```

### Decision Logging
Every decision must be logged with:
- What was chosen
- Alternatives considered
- Reasoning
- Confidence level

## State Recovery

### Resume from Checkpoint
```python
from lib.checkpoint import CheckpointManager

cm = CheckpointManager(project_dir)
checkpoint = cm.load("compose")

if checkpoint.status == "completed":
    # Continue to next stage
elif checkpoint.status == "awaiting_human":
    # Present for approval
elif checkpoint.status == "failed":
    # Handle failure
```

### Checkpoint Validation
- All required fields present
- Artifacts exist at paths
- Status is valid
- Timestamp is recent

## Budget Integration

### Before Each Stage
```python
from lib.budget import BudgetManager

bm = BudgetManager(total_budget=5.00)
estimated_cost = estimate_stage_cost(stage)

if not bm.can_afford(estimated_cost):
    # Ask user for more budget or reduce scope
```

### After Each Stage
```python
bm.spend(actual_cost, tool_name, action)
checkpoint.cost_so_far = bm.spent
```
