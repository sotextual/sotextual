# Hi, I'm Shelomi Domingo

**Computer science at Fordham University, Class of 2029.**  
I study where AI systems fail and build tools that help developers test, evaluate, and constrain them.

[Portfolio](https://shelomi.framer.media) · [Release and research milestones](MILESTONES.md)

## Research engineering

| Project | Problem | What to explore |
| --- | --- | --- |
| [Shipgate](https://github.com/sotextual/shipgate) | How do we know an LLM update is an improvement? | Statistical release gates, repeated trials, judge calibration, CI-friendly reports. |
| [Probe](https://github.com/sotextual/probe) | What failures does a fixed test suite miss? | Automated adversarial evaluation with planted bugs and a reproducible benchmark design. |
| [Trace](https://github.com/sotextual/trace) | Can an agent execute consequential actions reliably? | Policy checks, durable execution, retry/reconciliation boundaries and synthetic crash experiments. |
| [LabelRoom](https://github.com/sotextual/labelroom) | Can people and an AI judge agree on what a good answer is? | Blind labeling, disagreement review and agreement statistics. |

My research direction connects three problems: **discover failures → evaluate changes → verify actions**. These are separate projects, not a single integrated production system.

## Beyond the lab

- [Dogear](https://github.com/sotextual/dogear) — book recommendations grounded in live catalog results and a reader's own writing.
- [Laro](https://github.com/sotextual/laro) — Tagalog practice through a soccer career simulator.
- [Nak](https://github.com/sotextual/nak-radio) — an ESP32 story radio prototype for families living apart.

## Evidence, not just demos

- Trace detected **180/180** unsafe scenarios in its controlled synthetic benchmark (the outcome-only baseline detected **60/180**). Its durable ledger also completed **100/100** synthetic crash/retry/concurrency cases with one mock refund each. These are not production-safety guarantees.
- Shipgate's offline demo reports uncertainty and blocks a mock release whose apparent improvement does not justify deployment.
- Probe's initial live experiment found **8/70** planted bugs versus **10/63** for the static baseline. The baseline won; that run was not recorded, and the follow-up remains open.

I use AI-assisted development as part of my workflow. I aim to document what is tested, what is inferred, and what still needs independent verification. See the [milestones](MILESTONES.md) for source links and limitations.

I'm interested in research collaborations and internships in AI evaluation, reliability, and agent systems.  
[Get to know my work](https://shelomi.framer.media).
