<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/header-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-wide-dark.svg">
  <img src="assets/header-wide-light.svg" width="100%" alt="SorbetUP. Learning representations, and building tools that people and agents share. A research loop: hypothesis, implement, experiment, analyse, refine.">
</picture>

I am an engineering student in AI and data science, working on AI for healthcare. My long-term goal is research on how models learn structured representations of the world.

One idea connects most of what I build: **a person and a coding agent should work on the same readable artefact, and the agent should only have to read the part it needs.** Less context means less compute and a lower bill. A shared artefact means the work can be checked. I build with coding agents on purpose, to find out how to get both.

## Graphimo

**A visual canvas for Python programs and experiments.** Functions become blocks you connect, run and inspect; the program stays a plain `.py` file.

<a href="https://github.com/SorbetUP/Graphimo">
  <img src="assets/graphimo-canvas.png" width="100%" alt="Graphimo canvas: a noisy signal block feeding a moving average, a statistics table, a comparison plot and a frequency spectrum.">
</a>

- Compare parameter variants, keep run history, branch from an earlier experiment.
- Agents can search existing components, read only the relevant blocks and detect conflicting edits through revision checks.
- Optional PyTorch architecture editing, plus an addon system.

`Python` `JavaScript` · release candidate · Apache-2.0 · [**Repository →**](https://github.com/SorbetUP/Graphimo)

## FaceOcclusion

**How much of a face is hidden?** An ongoing team project on regression under label noise, distribution shift and a fairness-aware metric.

- With frozen backbones and 100 labels, a face-specialised network scored 2.8× better than an ImageNet one (mean of three seeds).
- Once both were fully fine-tuned, that advantage mostly disappeared. The write-up reports this, the other negative results and the limits of the evaluation.

<img src="assets/face-occlusion.png" width="100%" alt="A painting with a growing black rectangle. The first ensemble's estimate moves from 0.17 to 0.23, the final one from 0.17 to 0.61.">

<sub>A growing occluder on a painting by Edgar Degas (The Met, CC0): estimates before and after the training distribution was realigned with the test one.</sub>

`PyTorch` · work in progress · MIT (code) · [**Repository →**](https://github.com/SorbetUP/FaceOcclusion)

## Also

| Project | What it is |
| --- | --- |
| [**CodexForge**](https://github.com/SorbetUP/CodexForge) | A reinstallable setup that reduces the tokens coding agents consume. It assembles existing tools such as Headroom and RTK with skills and project memory. MIT. |
| [**ElephantNote**](https://github.com/SorbetUP/ElephantNote) | Local-first Markdown notes with search, a note graph, sync and optional local models, extended through [addons](https://github.com/SorbetUP/Elephant-Addons). In development, source-available for noncommercial use. |
| [**zgx**](https://github.com/SorbetUP/zgx) (fork) | A retained-mode Rust GUI framework by [its upstream authors](https://github.com/zeronsh/zgx). My side branches experiment with embedding Chromium and tracing first-frame latency. |

## Questions I care about

- Which structure can a model learn without exhaustive labels?
- What does a predictive objective such as a JEPA keep, and what does it silently throw away?
- How should objects, relations and their transformations be represented in a latent space?
- Can learned mechanisms be reused compositionally in situations never seen in training?
- Where can a better architecture replace more parameters?

These are interests and open questions, not results.

## How I work

`hypothesis → implementation → experiment → analysis → refinement`

Change one thing at a time. Compare against a baseline given the same data and budget. Write the success criterion before reading the numbers. Keep negative results. Prefer experiments that fit on one machine.

<sub>Python · PyTorch · Rust · C · Linux and macOS</sub>
