# G.U.I.D.E. State: Module 4

**Current stage:** Finish  
**Stages completed:** Requirements, Execution Plan, Code Generation Plan, Code and Test Run

## Module scope
Implement `decide_claim()` in `claim_rules.py` - a pure Python function that applies three Finance rules to decide whether a claim is approved, refused, or needs manager review. No AI, no files, no database - everything is passed as arguments.

## Implementation summary
- Implemented `decide_claim()` with helper function `_normalize_vendor()`
- Three rules: FIN-001 (meal limit by grade), FIN-003 (30-day deadline), FIN-008 (duplicate detection)
- All 11 Module 4 tests pass
- Pure function with no external dependencies

## Next step
Commit the changes.
