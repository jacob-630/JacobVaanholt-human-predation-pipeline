# Systematic Review: Human Predation on Vertebrates

## Protocol Version: V1.0
## Date: October 9, 2026

### 1. Scientific Question
How successful are humans at capturing wild vertebrate prey (fish, mammals, birds, reptiles) across different hunting methods and stages of the predation sequence?

### 2. Scope
- **Taxa:** All wild vertebrates (Ungulates, Fish, Birds, Reptiles, Amphibians).
- **Geography:** Global.
- **Timeframe:** 1980 – 2026.

### 3. AI Workflow Strategy
Claude (an AI model) labels most records in screening, using the written rules. A human reviewer sets the rules and decides unclear records. What was checked, and how: [ai_use_log.md](ai_use_log.md).

- **Search:** Automated API queries (Scopus/WoS).
- **Screening:** ASReview (Active Learning) for efficiency. Eligibility rules and flowchart: [screening_criteria.md](screening_criteria.md); full manual: [screening_manual.md](screening_manual.md).
- **Extraction:** AI-assisted (Claude replaces the first extractor) with two passes per paper (each a fresh session given one PDF and the fixed brief in `extraction_brief.md`), automatic checks, human verification of every number entering the main analysis, and validation against independent human extraction before the main run (see `extraction_manual.md`). Every human row records whether the gear was worked by the fisher or hunter, attended, or set and left, so that results can be checked with set gear (longlines, setlines) left out.

---
