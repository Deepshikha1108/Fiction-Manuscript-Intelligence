# LLM usage plan (free Gemini key)

Status: plan, not yet implemented. All limits below come from a table you pasted, not from Google's pages. Treat them as **unverified** until step 0 is done.

## Model pools (each model has its own daily quota)

| Pool | Model ID | Limits (unverified) | Used for |
|---|---|---|---|
| Bulk | `gemma-4-31b-it`, fallback `gemma-4-26b-a4b-it` | ~30 RPM / 14,400 RPD | Per-scene extraction (Phase 3), anything run in a loop |
| Helper | `gemini-3.5-flash-lite` (tested, works) | ~15 RPM / 500 RPD | Audit answers (25 per book), alias adjudication, Q&A, Explainer |
| Reviewer | `gemini-3.8-flash` | ~5 RPM / 20 RPD | Hand-triggered checks: rubric calibration, spot-check of audit answers. Never in a loop |
| Reserve | `gemini-4-hydrogen` | tightest cap | Only the hardest audit questions (AG-02, AG-03) on a final run, if its quota allows |
| Backup | `gemini-3.1-flash-lite` (tested, works) | unknown | Fallback when Helper is out of quota |

## Budget for one full novel (about 300 scenes, my estimate)
- Phase 3 extraction: ~300 Gemma calls = about 2% of the daily Gemma quota; about 10 minutes at 30 RPM.
- Phase 4 alias adjudication: batch unclear pairs, ~5-10 Helper calls.
- Phase 6 audit: 20 diagnostic + 5 extraction = 25 Helper calls (5% of the daily quota).
- So a whole book costs far less than a day's quota. The real risks are tokens per minute (not in your table) and repeated reruns, not request counts.

## Rules for efficiency (all live in `src/manuscript/llm/`)
1. **Cache everything.** Key = hash(scene text + prompt version + model ID). Changing the model or prompt invalidates only what changed. Disk cache in the git-ignored `.cache/`.
2. **Tests never call the API.** Tests use recorded fake responses. CI has no key. This saves quota and keeps tests deterministic.
3. **Develop on a slice** (3-5 chapters). Full-book runs only at milestones, behind an explicit `--full` flag.
4. **Router, not hard-coded models.** A config table maps task -> model + fallback list (e.g. `scene_extract: [gemma-4-31b-it, gemma-4-26b-a4b-it, gemini-3.5-flash-lite]`). Changing a model is a config edit.
5. **Rate limiter per model:** requests-per-minute token bucket plus a daily counter saved to disk. On 429/503: wait with jittered backoff, then fall to the next model in the list. Failed scenes are re-queued, never skipped (matches the design doc).
6. **Spend tokens carefully.**
   - Send each audit question only the metrics and scene-table columns its template lists, not the whole 10-20k-token summary. This is a deliberate change from the design doc's "whole summary in one prompt"; compare both on 5 questions before committing.
   - Compact JSON, terse prompts, `max_tokens` caps, `temperature 0`.
   - Batch small items (alias pairs) into one call. Do not batch scenes.
7. **Quota visibility:** log model, tokens, latency, cache hit per call (IDs and counts only, never text). A `manuscript quota` command prints used / limit per model for today.
8. **Reserve the scarce models.** Reviewer and Reserve models are only called from hand-run commands such as `manuscript review`, never from pipelines.
9. **Pick the bulk model by evidence.** On the 20-scene gold set, run Gemma and Flash-Lite (about 40 calls) and compare accuracy per field. Use Gemma only if it is close enough.
10. **Stability tests cost double.** Run them on a slice, with the cache switched off for that test only.
11. **Privacy switch.** Free-tier prompts may be used by Google. Add a setting (`LLM_PROFILE=public_domain | private_local`); the wrapper refuses to send non-sample text to Gemini when the profile is `private_local`, which uses Ollama.
12. **Pin per report.** Store the model ID and prompt version in each audit report. Switching models changes verdicts, so a diff across model changes is flagged.

## Step 0: verify before building (needs about 30 calls)
- Read the real limits for your project in Google AI Studio (requests, tokens per minute, daily).
- Probe each model: does it answer, does it support a system message and JSON output? (Gemma models on the Gemini API may not support a system message or schema mode; if not, the wrapper puts instructions in the user message and validates JSON itself.)
- Earlier probe: `gemini-3.8-flash`, `gemini-4-hydrogen` and `gemma-4-26b-a4b-it` returned 503 once. Re-test; it may have been overload.
- Record results in `docs/phase-3.md`.

## Open risks
- Gemma may be weaker at strict structured output; the gold set will show.
- Token-per-minute caps could throttle Gemma before request caps do.
- Free quotas can change without notice (they did for other providers this year); the router makes a swap a config change.
