# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses semantic versioning.

## [0.2.0] - 2026-12-04

### Changed
- Output now matches the Match 4 grader: `/app/output/<find-id>_output.json` holds exactly
  `{"answer": str, "source_urls": [str]}`. `source_urls` is always a list and is empty when there
  is no answer. Citations, the single source URL and confidence stay available in the CLI, the
  Studio and bench reports, but are no longer written to the graded file.

### Fixed
- `--find-id` was treated as an unknown flag, so every answer went to `query_output.json` and the
  grader found nothing. It is now the primary id flag, along with `--find_id`, any other `--…-id`
  flag, and the `FIND_ID` / `QUERY_ID` environment variables. `--query-id` still works.
- `--find "<question>"` is read as the question (or as a task file when it names one).

## [0.1.0] - 2026-11-08

### Added
- Agent loop: crawl, clean, rank (BM25 with exact-term, phrase and heading boosts), model decides
  `answer` / `follow` / `none` for at most three steps, grounding check, minimal citations.
- Live web fetcher on the standard library: same-site crawl ranked by link text and URL overlap
  with the question, robots.txt, gzip, size and time caps, parallel fetches.
- Saved-site mode (`--corpus` / `--index`): HTML, HTM, TXT, MD and JSON parsed per file without
  ever stopping on a bad file; persisted JSON index.
- Deterministic extractors used as the fallback answer: prices, dates, versions, emails, phones,
  URLs, counts, percentages, durations, years, names, `label: value` lines, table cells by row and
  column label, and plan-table constraints ("cheapest plan that includes SSO").
- Backends: `transformers` (Qwen3-VL-8B-Instruct on the GPU), `openai` (any compatible endpoint,
  with a client-side rate limit), `rules` and a `stub` for tests.
- Container contract: `app.py` thin client with argument aliases, batch input, placeholder and
  atomic writes, watchdog; supervisor + resident server over a unix socket.
- `bench` command with offline and HTTP transports and an `app.py` subprocess mode.
- Wayfinder Studio: live trace view and run-report view.
- Fixture website (fictional sensor company) with 19 tasks including multi-hop and unanswerable.
