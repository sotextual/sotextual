<a href="https://shelomi.framer.media">
<picture>
  <source media="(max-width: 600px)" srcset="assets/header-phone.svg">
  <img src="assets/header.svg" width="100%" alt="Shelomi Domingo, CS at Fordham, class of ’29. A crossword where the project names cross: Shipgate, Probe, Trace, dogear, Laro, Nak and Tusok.">
</picture>
</a>

## hey there, I'm Shelomi

I grew up in Manila, spent my summers in Singapore, and now live in New York, where the sirens wake me like the end of the world.

I like finding out where AI gets things wrong, then building tools that catch it. I also make games.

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

- **Working on:** [Nak](https://github.com/sotextual/nak-radio), a story radio for kids with a parent abroad, on an ESP32-S3
- **Ask me about:** testing AI features, Tagalog, Muay Thai, or running a TEDx event without sponsors
- **Fun fact:** I taught a beginner Muay Thai workshop at Fordham on a $171.45 grant
- **How to reach me:** [email](mailto:janashelomi@gmail.com), [LinkedIn](https://www.linkedin.com/in/shelomidomingo) or [my site](https://shelomi.framer.media)

**I write** TypeScript, JavaScript, Python, SQL and C++. **I use** React, Node.js, Cloudflare Workers, PostgreSQL, SQLite, GitHub Actions, and the Claude and Gemini APIs.

## tools that check AI

<a href="https://github.com/sotextual/shipgate"><img src="assets/words/shipgate.svg" alt="Shipgate"></a>

Compares two versions of an AI feature and decides whether the new one can ship. It runs in CI, and its statistics use only Python's standard library. [Demo](https://sotextual.github.io/shipgate/)

<a href="https://github.com/sotextual/probe"><img src="assets/words/probe.svg" alt="Probe"></a>

Reads a chatbot's rules and looks for replies that break them. In its first live run a fixed list of attacks did better, finding 16% of planted bugs to Probe's 11%. I'm still working on why.

<a href="https://github.com/sotextual/trace"><img src="assets/words/trace.svg" alt="Trace"></a>

Checks each action an AI agent takes against a policy before it runs. On 1,020 published conversations, one rule predicted all 68 order changes the store refused, with zero false alarms on the other 1,501. It hasn't guarded a live agent yet.

## things to play with

<a href="https://github.com/sotextual/dogear"><img src="assets/words/dogear.svg" alt="dogear"></a>

Paste some writing and get three real books, with a reason for each. In a test on 50 samples, 0 of 147 picks were made up. [Try it](https://dogear-liard.vercel.app)

<a href="https://github.com/sotextual/laro"><img src="assets/words/laro.svg" alt="Laro"></a>

A football career game that teaches Tagalog. [Play it](https://playlaro.jnd11.workers.dev)

<a href="https://github.com/sotextual/nak-radio"><img src="assets/words/nak.svg" alt="Nak"></a>

A radio that plays a parent's recorded messages to their child. The code compiles and passes 52 simulated checks. The real one is still being built.

<a href="https://github.com/sotextual/tusok"><img src="assets/words/tusok.svg" alt="Tusok"></a>

A Roblox game about running a street-food cart in Manila.

## also here

[LabelRoom](https://github.com/sotextual/labelroom) lets a team grade AI answers without seeing each other's scores. [Residency](https://github.com/sotextual/residency) is an experiment in freeing up storage by treating apps like a cache. [Palletizer](https://github.com/sotextual/palletizer-102) stacks boxes in a simulated robot cell. [House prices](https://github.com/sotextual/housing-price-prediction-ml) predicts sale prices in Ames, Iowa.

 The [milestones](MILESTONES.md) list what was tested, how, and what still needs checking.
