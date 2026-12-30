<a href="https://shelomi.framer.media">
<picture>
  <source media="(max-width: 600px)" srcset="assets/header-phone.svg">
  <img src="assets/header.svg" width="100%" alt="Jana Shelomi Domingo, CS at Fordham, class of ’29. A crossword where the project names cross: Shipgate, Probe, Trace, dogear, Laro, Nak and Tusok.">
</picture>
</a>

<p align="center">
  <a href="https://shelomi.framer.media"><img src="assets/words/portfolio.svg" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/shelomidomingo"><img src="assets/words/linkedin.svg" alt="LinkedIn"></a>
  <a href="mailto:janashelomi@gmail.com"><img src="assets/words/email.svg" alt="Email"></a>
</p>

## hey there, I'm Jana Shelomi Domingo

I grew up in Manila, spent my summers in Singapore, and now live in New York, where the sirens wake me like the end of the world.

I study computer science at Fordham University. I like finding out where AI gets things wrong, then building tools that catch it. I also make games.

I'm interested in internships and research collaborations in AI evaluation, reliability and agent systems.

## what I build with

<picture>
  <source media="(max-width: 600px)" srcset="assets/icons-phone.svg">
  <img src="assets/icons.svg" width="100%" alt="TypeScript, JavaScript, Python, C++, React, Next.js, Node.js, Tailwind, Cloudflare, Vercel, PostgreSQL, SQLite, Drizzle, Zod, Vitest, GitHub Actions, Git, Claude, Gemini, scikit-learn, ESP32, Arduino, Roblox Studio, Framer">
</picture>

## what I've done

<picture>
  <source media="(max-width: 600px)" srcset="assets/proof-phone.svg">
  <img src="assets/proof.svg" width="100%" alt="1,020 AI conversations tested with Trace. 0 of 147 book picks made up by dogear. 109 automated tests on Laro. 2,000+ people at the TEDx events I ran.">
</picture>

- **AI Fellow, Handshake** (June to August 2026): ran six AI evaluation and red-teaming projects, and wrote 200+ adversarial prompts and six reports on where AI models fail at reasoning, charts and research, and using software
- **Tech Fellow, Possible x Fordham Tech Accelerator** (October to November 2026): built the Python backend for a map of internships at employers that sponsor visas. Our team of four narrowed about 1,000 career fair employers to 486 verified sponsors
- **Founder, TEDxAyalaAvenueWomen** (2023 to 2025): ran six events in Manila with 30+ volunteers

## what I'm researching

**The Unbearable Earnestness of AI** (manuscript in preparation): a paper proposing a testable way language models fail, where moral or psychological themes push out a story's cultural facts. In a pilot of 45 texts, a single cultural lens explained 37 of the model readings (82%).

## tools that check AI

Three projects examine different parts of an AI system's reliability: [Probe](https://github.com/sotextual/probe) discovers chatbot policy failures, [Shipgate](https://github.com/sotextual/shipgate) tests model and prompt changes before release, and [Trace](https://github.com/sotextual/trace) verifies agent tool actions. Start with the [Shipgate demo](https://sotextual.github.io/shipgate/) or [Trace's held-out experiment](https://github.com/sotextual/trace/blob/main/research/REAL-TRACES-003.md).

<a href="https://github.com/sotextual/shipgate"><img src="assets/words/shipgate.svg" alt="Shipgate"></a>

Compares two versions of an AI feature and decides whether the new one can ship. It runs in CI with Claude or Gemini, its statistics use only Python's standard library, and it has 71 automated tests. [Demo](https://sotextual.github.io/shipgate/)

<a href="https://github.com/sotextual/probe"><img src="assets/words/probe.svg" alt="Probe"></a>

Reads a chatbot's rules and looks for replies that break them. In its first live run a fixed list of attacks did better, finding 16% of planted bugs to Probe's 11%. I'm still working on why.

<a href="https://github.com/sotextual/trace"><img src="assets/words/trace.svg" alt="Trace"></a>

A policy-verification and pre-execution gating prototype for AI agent tools. In offline replay of 1,020 held-out conversations, its deterministic order-status rule identified all 68 recorded status refusals and flagged none of 1,501 other change calls for status. AI-assisted review identified 11 candidate policy-violating benchmark passes out of 677; independent human validation is pending. In 100 controlled durability cases (including 40 actual subprocess terminations), each workflow persisted exactly one mock refund. [Methods and limitations](https://github.com/sotextual/trace/blob/main/research/REAL-TRACES-003.md).

## things to play with

<a href="https://github.com/sotextual/dogear"><img src="assets/words/dogear.svg" alt="dogear"></a>

Paste some writing and get three real books, with a reason for each. In a test on 50 samples, 0 of 147 picks were made up. [Try it](https://dogear-liard.vercel.app)

<a href="https://github.com/sotextual/laro"><img src="assets/words/laro.svg" alt="Laro"></a>

A football career game that teaches Tagalog. [Play it](https://playlaro.jnd11.workers.dev)

<a href="https://github.com/sotextual/nak-radio"><img src="assets/words/nak.svg" alt="Nak"></a>

A radio that plays a parent's recorded messages to their child. The code compiles and passes 52 simulated checks. The real one is still being built.

<a href="https://github.com/sotextual/nak-radio">
<picture>
  <source media="(max-width: 600px)" srcset="assets/radio-phone.svg">
  <img src="assets/radio.svg" width="100%" alt="Code from Nak types itself out, then runs. The dial moves from morning to surprise, and the radio plays: Back home, it’s already tomorrow, and everyone I love is asleep.">
</picture>
</a>

These lines run the dial on Nak, my story radio. Wait for it to stop.

<details>
<summary>Read the code</summary>

```cpp
// Smoothing: move 1/8 of the way to each new reading, which hides noise.
if (station_ < 0) smooth_ = raw;
else smooth_ += (raw - smooth_) / 8.0f;

const float width = (kMaxRaw + 1) / float(stationCount);
int target = int(smooth_ / width);
if (target >= stationCount) target = stationCount - 1;
```

The rest is in [dial.h](https://github.com/sotextual/nak-radio/blob/main/story_radio/dial.h).

</details>

<a href="https://github.com/sotextual/tusok"><img src="assets/words/tusok.svg" alt="Tusok"></a>

A Roblox game about running a street-food cart in Manila.

## also here

- **Ask me about:** testing AI features, Tagalog, Muay Thai, or running a TEDx event without sponsors
- **Fun fact:** I taught a beginner Muay Thai workshop at Fordham on a $171.45 grant

[LabelRoom](https://github.com/sotextual/labelroom) lets a team grade AI answers without seeing each other's scores. [Residency](https://github.com/sotextual/residency) is an experiment in freeing up storage by treating apps like a cache. [Palletizer](https://github.com/sotextual/palletizer-102) stacks boxes in a simulated robot cell. [House prices](https://github.com/sotextual/housing-price-prediction-ml) predicts sale prices in Ames, Iowa.

The [milestones](MILESTONES.md) list what was tested, how, and what still needs checking.
