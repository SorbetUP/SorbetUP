<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/header-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-wide-dark.svg">
  <img src="assets/header-wide-light.svg" width="100%" alt="SorbetUP. Learning representations, and building tools that people and agents share. A research loop: hypothesis, implement, experiment, analyse, refine.">
</picture>

I am an engineering student in AI and data science, working on AI for healthcare, and **I am looking for a PhD in machine learning**. I want to understand how models learn structured representations of the world by prediction, and what they miss when they do.

[**Research**](#research) · [**Experiments**](#faceocclusion-how-much-of-a-face-is-hidden) · [**Graphimo**](#graphimo-a-visual-canvas-for-python-experiments) · [**How I work**](#how-i-work)

## Research

My starting point is the joint-embedding predictive architecture: predict the *representation* of what comes next, not its pixels.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/jepa-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/jepa-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/jepa-wide-dark.svg">
  <img src="assets/jepa-wide-light.svg" width="100%" alt="An encoder and an action-conditioned predictor estimate the representation that a target encoder, a moving average of the first, computes from the next observation.">
</picture>

This avoids spending capacity on unpredictable detail, but it raises the questions I want to work on. Each one comes with the experiment I would start from. They are **hypotheses and plans, not results**.

#### 1. What does prediction throw away?

Small, hard-to-predict structures may be the ones that count, such as a focal anomaly in a scan. **First test:** probe one encoder for global and for local, rare factors; vary only the training objective. <sub>Read: [Predictability bias](https://arxiv.org/abs/2610.13237)</sub>

#### 2. How can collapse be prevented simply?

A constant representation predicts itself perfectly. **First test:** compare a moving-average target with explicit regularisation, tracking effective rank and downstream error. <sub>Read: [VICReg](https://arxiv.org/abs/2105.04906), [LeJEPA](https://arxiv.org/abs/2511.08544)</sub>

#### 3. Can a latent model follow actions over many steps?

Planning needs rollouts that do not drift. **First test:** train on short horizons, test on longer ones, with an encoder the predictor cannot bypass. <sub>Read: [V-JEPA 2](https://arxiv.org/abs/2506.09985)</sub>

#### 4. Do objects and relations need to be built in?

Composition is hard if everything is one vector. **First test:** slots against a single latent at equal parameters, on held-out combinations. <sub>Read: [Slot Attention](https://arxiv.org/abs/2006.15055), [SCAN](https://arxiv.org/abs/1711.00350)</sub>

#### 5. Where can architecture replace scale?

Ideas that run on one machine can be checked and ablated. **First test:** give each model the same data and compute budget, then compare error against both. <sub>Read: [I-JEPA](https://arxiv.org/abs/2301.08243)</sub>

## Experiments

### FaceOcclusion: how much of a face is hidden?

An ongoing team project: regressing the hidden fraction of a face from 100,000 noisily labelled images, under label shift and a fairness-aware metric. PyTorch.

| Question | What the experiments show |
| --- | --- |
| Does specialised pretraining help? | With frozen backbones and 100 labels, a face-specialised network scores 2.8× better than an ImageNet one (mean of three seeds). After full fine-tuning the advantage mostly disappears. |
| Why did the score plateau? | Occluders of known size showed that the models badly under-estimated occlusion. Realigning the training distribution cut that error from 0.100 to 0.025, at the price of over-estimating clean faces. |
| What did not work? | Group-balanced losses, larger inputs and EfficientNet-B0 brought no gain. The LoRA run was inconclusive. |

<img src="assets/data-efficiency.png" width="100%" alt="Validation score against number of labels for a face-specialised network and ResNet-18 with frozen backbones: the specialised network is better at every size.">

<img src="assets/face-occlusion.png" width="100%" alt="A painting with a growing black rectangle. The first ensemble's estimate moves from 0.17 to 0.23, the final one from 0.17 to 0.61.">

<sub>A growing occluder on a painting by Edgar Degas (The Met, CC0), before and after the training distribution was realigned.</sub>

Most configurations ran with a single seed and the held-out split was looked at several times; the write-up says so.

[**Read the full study →**](https://github.com/SorbetUP/FaceOcclusion)

## Research tooling

### Graphimo: a visual canvas for Python experiments

**A person and a coding agent should work on the same readable artefact, and the agent should only have to read the part it needs.** Less context means less compute and a lower bill; a shared artefact means the work can be checked.

**[Try Graphimo in your browser →](https://sorbetup.github.io/Graphimo/)** Nothing to install; the first visit downloads Python (about 30 MB).

<a href="https://sorbetup.github.io/Graphimo/">
  <img src="assets/graphimo-canvas.png" width="100%" alt="Graphimo canvas: a noisy signal block feeding a moving average, a statistics table, a comparison plot and a frequency spectrum.">
</a>

- Python functions become blocks you connect and run; the program stays a plain `.py` file.
- Compare parameter variants, keep run history, branch from an earlier experiment.
- Optional PyTorch architecture editing, plus an addon system.

`Python` `JavaScript` · release candidate · Apache-2.0 · [**Live demo →**](https://sorbetup.github.io/Graphimo/) · [**Repository →**](https://github.com/SorbetUP/Graphimo)

## How I work

`hypothesis → implementation → experiment → analysis → refinement`

Change one thing at a time. Give the baseline the same data and budget. Write the success criterion before reading the numbers. Keep negative results. Prefer experiments that fit on one machine.

## Also

| Project | What it is |
| --- | --- |
| [**AgentForge**](https://github.com/SorbetUP/AgentForge) | A setup that reduces the tokens coding agents consume, built around existing tools such as Headroom and RTK. |
| [**ElephantNote**](https://github.com/SorbetUP/ElephantNote) | Local-first Markdown notes with search and a note graph. In development, source-available for noncommercial use. |
| [**zgx**](https://github.com/SorbetUP/zgx) (fork) | A Rust GUI framework by [its upstream authors](https://github.com/zeronsh/zgx). My side branches experiment with embedding Chromium in it. |

<sub>Python · PyTorch · Rust · C · Linux and macOS. I build with coding agents, on purpose.</sub>
