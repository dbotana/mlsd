## Project snapshot for AI coding assistants

This repository implements a small research MVP (psychedelic-inspired LLM transforms). The most important files are:

- `psychedelic_llm_mvp.py` — core LLM wrapper, operators, metrics, and `ExperimentRunner` (primary source of truth for behavior).
- `quick_example.py` — minimal runnable demo: shows how to call baseline vs full transform and print metric diffs.
- `README.md` — high-level overview, usage notes, and parameter examples (also documents expected CSV output and metrics).

## Documentation policy
**CRITICAL**: When making changes, write VERY concise summaries (<100 words total). Never create verbose markdown files like "CHANGES.md" or "SUMMARY.md" unless explicitly requested. Prefer inline comments or brief terminal output.

Quick facts an assistant should use immediately
- Language: Python 3.8+. Primary dependency: `anthropic` client (also `pandas` used in helpers).
- Run (PowerShell):
  - Set key: `$env:ANTHROPIC_API_KEY='your-key-here'`
  - Run demo: `python quick_example.py`
  - Run full experiment: `python psychedelic_llm_mvp.py`

Core API surface and conventions (copy/paste friendly)
- PsychedelicLLM methods: `baseline_response(prompt)`, `recursive_reentry(prompt, depth=2, preserve_problem=True)`,
  `metaphoric_modulation(prompt)`, `entropy_destabilization(prompt, entropy_scale=1.5)`,
  `ego_dissolution(prompt)`, `creative_synthesis(prompt)`, `problem_focused_transform(prompt)`, `rapid_association_mode(prompt)`.
- Experiment runner: `ExperimentRunner(api_key).run_comparison(prompt, prompt_id, operators=[...])`.
- Operators: 'baseline', 'recursive', 'recursive_grounded', 'metaphor', 'entropy', 'ego', 'full_transform', 'rapid_association', 'creative_synthesis', 'problem_focused'.
- Default model string lives in `PsychedelicLLM.__init__` (example: `claude-sonnet-4-5-20250929`) — avoid renaming models without checking compatibility.

Data & output conventions to preserve
- Results CSV columns (used by `save_results`): `timestamp, prompt_id, prompt, operator, output_text, coherent, metric_*` where `metric_*` matches evaluator keys (e.g. `metric_first_person_count`, `metric_lexical_diversity`, `metric_metaphor_density`, `metric_sentence_complexity`, `metric_word_count`).
- Coherence heuristic used in code (don’t change silently): outputs shorter than 50 chars are flagged incoherent; also flag excessive repetition (>30% of words).

Project-specific patterns and examples
- Transformation pipeline order in `full_psychedelic_transform`: recursive reentry → metaphoric modulation → entropy destabilization → ego dissolution. Keep this ordering unless explicitly experimenting.
- Metric names and calculation lives in `MetricsEvaluator` — change here if you add new metrics and update CSV writer (`save_results`) fieldnames accordingly.
- Error handling: `ExperimentRunner.run_comparison` catches exceptions per-operator and writes `ERROR: <msg>` into output text; maintain that pattern for downstream parsing.

Typical edits an assistant may be asked to do (how to do them safely)
- Add a new operator: implement method on `PsychedelicLLM`, add operator string to `run_comparison` and tests, and update `save_results` if metrics change.
- Tune parameters: edit `entropy_scale`, `temperature`, or `recursive` depth in `psychedelic_llm_mvp.py`. Provide a short unit or smoke test (e.g., run `quick_example.py`) when changing default values.
- Change CSV schema: update `save_results` fieldnames and the README example; maintain backward-compatible aliases if possible.

Testing & local validation notes
- Fast smoke test: set `$env:ANTHROPIC_API_KEY` (PowerShell) and run `python quick_example.py` to ensure API calls succeed and basic metrics are computed.
- If hitting API limits, the code expects you to add simple sleeps between calls (README suggests `time.sleep(1)`).

What NOT to change without discussion
- The basic operator sequence and metric names (they are used by experiments and CSV analysis).
- The API call structure (messages.create with model/temperature/max_tokens) — changing signature affects billing and results.

Where to look for more context
- `README.md` — project goals, run examples, and budget tips.
- `quick_example.py` — canonical minimal usage pattern for printing comparisons.
- `psychedelic_llm_papers.csv` — annotated bibliography used by the project (not code, but useful for research-aware edits).

If you need clarification
- Ask the repo owner which experiments can be changed and whether metric/CSV compatibility must be preserved. If unsure about API model changes, prefer adding a configurable `model` parameter rather than replacing the default.

Type checking notes
- `pyrightconfig.json` suppresses false positives from anthropic API (e.g., `.content[0].text` attribute warnings). Do not change these settings without testing.
