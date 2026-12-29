# Release and research milestones

A compact, evidence-linked history of the work in this portfolio. Dates are in New York time (ET). Existing Git refs are identified as **version refs**; the other entries are **repository milestones**, not claims of published GitHub releases, production adoption or new release tags. No releases were created for this document.

## Shipgate — versioned research tooling

| Existing version | Evidence | Meaningful change |
| --- | --- | --- |
| [v0.2.0](https://github.com/sotextual/shipgate/tree/v0.2.0) | [Version metadata](https://github.com/sotextual/shipgate/blob/v0.2.0/pyproject.toml) | Installable CLI with repeated LLM trials, uncertainty estimates, paired tests, grader calibration, and an offline demonstration. |
| [v0.3.0](https://github.com/sotextual/shipgate/tree/v0.3.0) — Dec 14, 2026 | [Fail-closed gate and validation](https://github.com/sotextual/shipgate/commit/47fa121d4a8132a7bd4e52edd9b22c79151c1771), [release commit](https://github.com/sotextual/shipgate/commit/a7c8e0e513793f12e5de6413a55c07f201a216c3) | Reject invalid suites and fail closed; CI exercises Python 3.9 and 3.12. |
| [v0.4.0](https://github.com/sotextual/shipgate/tree/v0.4.0) — Dec 14, 2026 | [Edited-case detection](https://github.com/sotextual/shipgate/commit/82b9845d45cecc174a48e737fb1108df72d32085), [release commit](https://github.com/sotextual/shipgate/commit/fdd62436b341508dc2d052cfb097f635c3d98e02) | Detect cases edited since the baseline, so paired comparisons remain meaningful. |
| [v0.5.0](https://github.com/sotextual/shipgate/tree/v0.5.0) — Dec 17, 2026 | [Gemini provider](https://github.com/sotextual/shipgate/commit/e9a4dedc2376a54dc8b67bbfba276e36e0842b44), [judge changes](https://github.com/sotextual/shipgate/commit/efce97322b83506f81e003768e0df65a3ea19f55), [release commit](https://github.com/sotextual/shipgate/commit/78d3482e6766e47973a9dd6a0a93c8c1c7492690) | Adds an alternative model provider and detects changed judges before comparing releases. |

The documented fictional 12-case support bot demo is not a real deployment. It blocks a mock release that scored 10/12 despite an apparent improvement, because the uncertainty and regressions matter. [Demo and method](https://github.com/sotextual/shipgate/blob/v0.5.0/README.md).

## Evaluation and reliability research milestones

| Date | Project | Evidence and finding |
| --- | --- | --- |
| Nov 22, 2026 | LabelRoom | [Initial blind-labeling implementation](https://github.com/sotextual/labelroom/commit/ca96ee435cfdfd08b5817173409d3788d1474637) includes server-enforced visibility, agreement statistics, adjudication, and an AI judge. Multi-user behavior and adoption need independent evidence. |
| Dec 11, 2026 | Probe | [Held-out benchmark and false-positive audit](https://github.com/sotextual/probe/commit/c880ee730c4b39e172806cfb6eec5b1e986fb0c3) separates planted faults from other policy violations and includes non-LLM baselines. |
| Dec 27, 2026 | Probe | [Baseline floor and funnel checks](https://github.com/sotextual/probe/commit/fa4bc9ff34a2691e756a66a53d62e15eae302493) document the initial live result: adaptive 8/70 (11%) vs. static 10/63 (16%). Nineteen rounds completed; raw responses were not saved; the result is not replayable. Neither method beat the simple floor. |
| Dec 28, 2026 | Trace | [Initial policy benchmark](https://github.com/sotextual/trace/commit/7abac5329f50f1cea985ee40993362cfaabf6feb) uses 260 synthetic traces. Verifier detected 180/180 unsafe traces versus 60/180 for a deliberately limited final-outcome baseline; safe traces were not flagged. |
| Dec 28, 2026 | Trace | [Durable execution prototype, labeled v0.2 in documentation](https://github.com/sotextual/trace/commit/55836c681ab1e4c648a9f824d2ccc796ae9c00d9). 100/100 synthetic cases finished with one mock refund; two scenario families used actual process termination. The restart-only mock comparison was 40 vs. 20 effects over 20 workflows. [Method and results](https://github.com/sotextual/trace/blob/55836c681ab1e4c648a9f824d2ccc796ae9c00d9/research/DURABILITY-002.md). This is a documented prototype milestone, not a verified Git release tag or guarantee of exactly-once external execution. |
| Dec 28, 2026 | Dogear | [50-sample evaluation and prompt-leak fix](https://github.com/sotextual/dogear/commit/3846adc94e1b78bfa578cb06d279506477743fb5). The pre-fix run answered 49/50 samples; 0/147 fabricated or repeated picks, 35.6% theme hit vs. 26.8% random/31.1% shared-word baselines, and 3/5 injection attempts resisted. [Report](https://github.com/sotextual/dogear/blob/3846adc94e1b78bfa578cb06d279506477743fb5/eval/results/2026-12-29T04-45-31/report.md). The differences are small and do not establish a win; rerun after fixes and collect human relevance ratings. |

## Human-centered engineering milestones

| Date | Project | Evidence |
| --- | --- | --- |
| Dec 11, 2026 | Tusok! | [Vendor rule checks in CI](https://github.com/sotextual/tusok/commit/4af4efdfe7d946ec1f1d5ec67872e735aa8ad609) runs 217 rule assertions for offline game logic, not a player or Roblox deployment study. |
| Dec 27–28, 2026 | Nak | [Firmware and simulator prototype](https://github.com/sotextual/nak-radio/commit/5f8f809a8c650c64ac0f1e57f5367649180f463e), followed by a [Verilog simulation](https://github.com/sotextual/nak-radio/commit/126188947823c0fe89262ff3519648af59a41b50). Documented 52 simulated checks and compilation for ESP32-S3; real hardware and enclosure validation are pending. |
| Dec 28, 2026 | Laro | [Learning measurement and test gaps](https://github.com/sotextual/laro/commit/d41c68e2e9aa5b04ab378bb74e4c1551d1ecd23b). Added evaluation around learning and privacy-preserving first-party activity; simulated tests are not evidence of actual fluency gains. |

## Next milestones (targets, not completed releases)

- **Shipgate**: strengthen grader calibration on degenerate cases, document more independent labeled examples, and make an independently reproducible release report.
- **Probe**: run a one-bot pilot through the recorded funnel; expand the held-out comparison only when the baseline and judge are validated.
- **Trace**: evaluate independently authored policies, stable identity and uncertain retries in a sandbox external integration. Measure violations, misses, latency and human holds.
- **Dogear**: rerun the current pipeline after the prompt-leak patch; gather human relevance ratings and distinguish retrieval errors from ranking errors.
- **LabelRoom**: validate live multi-user blind-rating permissions, export results, and quantify uncertainty for small rater samples.
- **Nak / Laro**: move from simulator or heuristic claims to measured hardware behavior / delayed phrase recall with consent.

For new milestones, record the exact version or commit, reproduction command, environment, measured result, limitations, and independent verification if available. Preserve failed experiments as carefully as successful ones.
