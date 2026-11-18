# Teaching dashboard 2027

Static dashboard: one tab per class (week rows, 3 lesson cards each) plus a Schedule tab.

- `index.html`: the dashboard
- `classes/<class>.json`: lesson data per class
- `physics/index.html`: standalone Year 11 Physics Unit 1 planner (week by week, by chapter, pracs, CFATs & SACs). Reads `classes/physics-11.json`.
- `tools/physics11/build_cambridge_unit1.py`: builds `classes/physics-11.json` from the Cambridge VCE Physics Units 1&2 resources (Nov 2026: the school uses Cambridge, not Pearson). The old Pearson scripts in `tools/` are kept for reference only; don't run them.

Tick-offs and notes currently save in the browser (localStorage).

## 12 General Maths
- `classes/general-maths-12.json`: Unit 3 lesson order (names only so far), built by `tools/gm12/build_plan.py` from the VCE Mathematics Study Design 2023–2027 and the Cambridge General Mathematics Units 3&4 curriculum grid and sample planner.
- `index.html` reads optional fields (`unitLabel`, `summary`, `weekLabel`, `termLabel`, `assessment.rulesTitle`) so classes can use term weeks and step-up weeks. Physics does not use them and renders as before.
