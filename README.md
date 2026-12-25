<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-narrow-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/header-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-wide-dark.svg">
  <img src="assets/header-wide-light.svg" width="100%" alt="Diagram of a joint-embedding predictive architecture: an encoder and an action-conditioned predictor estimate the representation that a target encoder computes from the next observation.">
</picture>

I am an engineering student in AI and data science, working on AI for healthcare, and **I am looking for a PhD in machine learning**. I am most interested in how models learn structured representations by prediction, and in what they miss when they do.

## Research interests

- **Predictive representation learning.** What does a joint-embedding objective such as a JEPA keep, and what does it silently throw away?
- **World models.** How should objects, relations and the effect of actions be represented in a latent space?
- **Compositional generalisation.** Can learned mechanisms be recombined in situations never seen in training?
- **Efficiency.** Where can a better architecture replace more parameters and more compute?

These are the questions I want to work on, not results I claim.

## Machine learning work

### FaceOcclusion: how much of a face is hidden?

An ongoing team project: regressing the hidden fraction of a face from 100,000 noisily labelled images, under label shift and a fairness-aware metric. PyTorch.

| Question | What the experiments show |
| --- | --- |
| Does specialised pretraining help? | With frozen backbones and 100 labels, a face-specialised network scores 2.8× better than an ImageNet one (mean of three seeds). After full fine-tuning the advantage mostly disappears. |
| Why did the score plateau? | Occluders of known size showed that the models badly under-estimated occlusion. Realigning the training distribution cut that error from 0.100 to 0.025, at the price of over-estimating clean faces. |
| What did not work? | Group-balanced losses, larger inputs and EfficientNet-B0 brought no gain. The LoRA run was inconclusive. |

<img src="assets/data-efficiency.png" width="100%" alt="Validation score against number of labels for a face-specialised network and ResNet-18 with frozen backbones: the specialised network is better at every size.">

Most configurations ran with a single seed and the held-out split was looked at several times; the write-up says so.

[**Read the study →**](https://github.com/SorbetUP/FaceOcclusion)

## Research tooling

### Graphimo: a visual canvas for Python experiments

Functions become blocks you connect, run and compare, while the program stays a plain `.py` file. Optional PyTorch architecture editing, run history, and an interface through which coding agents read only the blocks they need.

<a href="https://github.com/SorbetUP/Graphimo">
  <img src="assets/graphimo-canvas.png" width="100%" alt="Graphimo canvas: a noisy signal block feeding a moving average, a statistics table, a comparison plot and a frequency spectrum.">
</a>

`Python` `JavaScript` · release candidate · Apache-2.0 · [**Repository →**](https://github.com/SorbetUP/Graphimo)

## How I run experiments

`hypothesis → implementation → experiment → analysis → refinement`

Change one thing at a time. Give the baseline the same data and budget. Write the success criterion before reading the numbers. Keep negative results.

## Other engineering

- [**AgentForge**](https://github.com/SorbetUP/AgentForge): a setup that reduces the tokens coding agents consume, built around existing tools such as Headroom and RTK.
- [**ElephantNote**](https://github.com/SorbetUP/ElephantNote): local-first Markdown notes with search and a note graph. In development, source-available for noncommercial use.
- [**zgx**](https://github.com/SorbetUP/zgx) (fork of [zeronsh/zgx](https://github.com/zeronsh/zgx)): side branches experimenting with embedding Chromium in a Rust GUI framework.

<sub>Python · PyTorch · Rust · C. I build with coding agents, and care about making their work checkable and cheap.</sub>
