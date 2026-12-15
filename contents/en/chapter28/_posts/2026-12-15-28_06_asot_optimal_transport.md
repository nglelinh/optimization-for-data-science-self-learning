---
layout: post
title: "28-06 ASOT: Unbalanced Optimal Transport for Action Segmentation"
chapter: '28'
order: 7
categories:
- chapter28
lang: en
lesson_type: optional
---

<div class="textbook-objectives" markdown="1">
<strong>Learning Objectives.</strong> After completing this lesson, you will be able to:

- Formulate Unsupervised Action Segmentation as an Optimal Transport coupling problem between $$N$$ video frames and $$K$$ action classes.
- Explain the role of all three terms in the **FUGW** (Fused Unbalanced Gromov–Wasserstein) objective: Kantorovich visual matching (KOT), quadratic Gromov–Wasserstein temporal consistency (GW), and Kullback–Leibler (KL) marginal relaxation.
- Compute the GW penalty and KL relaxation by hand on a small numerical example, and derive the two core steps of GPU-friendly **Projected Mirror Descent**.
</div>

## 1. Opening Problem

In computer vision, a long untrimmed video of $$N$$ consecutive frames typically contains multiple actions occurring in sequence, repeating, or skipping steps—for example, preparing a recipe or assembling a device. When no frame-level annotations are available and **the action ordering is unknown**, how can we assign every frame in $$[N]$$ to one of $$K$$ action classes so that:

1. Each frame matches its visually closest action prototype;
2. Adjacent frames do not flicker erratically between labels;
3. Brief or completely absent actions are not artificially forced to occupy equal duration with dominant actions?

Classical approaches based on Hidden Markov Models (HMMs) or Viterbi decoding typically assume a known or rigid transition order. In 2024, Ming Xu and Stephen Gould (CVPR 2024) introduced **ASOT (Action Segmentation Optimal Transport)**—a unified nonconvex optimization framework combining three Optimal Transport primitives and solved directly on GPUs via *Projected Mirror Descent*.

**Question:** How can visual fidelity, order-free temporal coherence, and imbalanced action durations be encoded into a single smooth optimization problem that parallelizes cleanly on GPUs?

## 2. Intuition and Exploration

View action segmentation as filling in a soft assignment (coupling) matrix $$\mathbf{T} \in \mathbb{R}_+^{N \times K}$$, where row $$i$$ represents frame $$i$$ and column $$j$$ represents action $$j$$:

- **Kantorovich OT (KOT) alone:** Each frame looks only at its own visual dissimilarity $$C^k_{ij}$$. Any local blur or occlusion causes rapid label flickering across consecutive frames.
- **Adding Gromov–Wasserstein (FGW):** We introduce a structural penalty coupling every pair of frames within temporal radius $$Nr$$. Assigning two nearby frames to *different* actions incurs a quadratic cost, whereas assigning them to the *same* action incurs zero cost. Scattered frame assignments snap into contiguous temporal segments without requiring any prior action order.
- **Relaxing to Unbalanced OT (FUGW):** Balanced OT forces every column sum to equal $$\frac{1}{K}$$, artificially inflating rare actions and hallucinating absent ones. Replacing the hard column constraint with a soft penalty $$\lambda\,\mathrm{KL}(\mathbf{T}^\top \mathbf{1}_N \,\|\, \mathbf{q})$$ lets each action expand or shrink to its true duration—including dropping to zero when absent.

### Short Video: In-Depth Walkthrough of ASOT (4 min)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;"><video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/opt-2806-asot-optimal-transport.mp4"></video></div>

*Duration 4 min 00 s (1080×1920, Vietnamese narration): visualizes the classical $$N$$-frame / $$K$$-action problem, coupling matrix $$\mathbf{T}$$, KOT flickering, structural matrices $$\mathbf{C}^v, \mathbf{C}^a$$, live marginal bars under KL relaxation, and Projected Mirror Descent convergence.*

## 3. Formal Definitions and Main Results

Let $$[N] = \{1,\dots,N\}$$ denote the video frames with uniform histogram $$\mathbf{p} = \frac{1}{N}\mathbf{1}_N \in \Delta_N$$, and $$[K] = \{1,\dots,K\}$$ denote the action categories with uniform prior $$\mathbf{q} = \frac{1}{K}\mathbf{1}_K \in \Delta_K$$. Define the row-constrained transport polytope

$$
\mathcal{U}(\mathbf{p}) = \left\{ \mathbf{T} \in \mathbb{R}_+^{N \times K} : \mathbf{T}\mathbf{1}_K = \mathbf{p} \right\}.
$$

Given an optimal coupling $$\mathbf{T}^\star \in \mathcal{U}(\mathbf{p})$$, frame $$i$$ is decoded via $$j^\star(i) = \arg\max_{j \in [K]} T^\star_{ij}$$.

<div class="textbook-definition" markdown="1">
<strong>Definition 3.1 (Visual and Structural Cost Matrices in ASOT).</strong> Given frame embeddings $$\mathbf{X} = [\mathbf{x}_1,\dots,\mathbf{x}_N]^\top \in \mathbb{R}^{N \times d}$$ and action embeddings $$\mathbf{A} = [\mathbf{a}_1,\dots,\mathbf{a}_K]^\top \in \mathbb{R}^{K \times d}$$:

1. The **Kantorovich visual cost matrix** $$\mathbf{C}^k \in \mathbb{R}^{N \times K}$$ measures cosine dissimilarity:

$$
C^k_{ij} := 1 - \frac{\mathbf{x}_i^\top \mathbf{a}_j}{\|\mathbf{x}_i\|_2 \|\mathbf{a}_j\|_2}.
$$

2. The **temporal adjacency matrix** $$\mathbf{C}^v \in \mathbb{R}^{N \times N}$$ (with radius $$r \in (0, 1]$$) and **action dissimilarity matrix** $$\mathbf{C}^a \in \mathbb{R}^{K \times K}$$ are defined by

$$
C^v_{ik} := \begin{cases} 1/r, & 1 \le \lvert i - k \rvert \le Nr, \\ 0, & \text{otherwise}, \end{cases}
\qquad
C^a_{jl} := \begin{cases} 0, & j = l, \\ 1, & j \ne l. \end{cases}
$$
</div>

<div class="textbook-definition" markdown="1">
<strong>Definition 3.2 (The ASOT Objective — Entropic FUGW).</strong> With trade-off weight $$\alpha \in [0, 1]$$, unbalanced marginal penalty $$\lambda > 0$$, and entropic regularization $$\varepsilon > 0$$, ASOT solves the nonconvex problem

$$
\min_{\mathbf{T} \in \mathcal{U}(\mathbf{p})} \; \mathcal{F}_{\mathrm{ASOT}}(\mathbf{T})
:= (1-\alpha)\langle \mathbf{C}^k, \mathbf{T} \rangle
+ \alpha \langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T} \rangle
+ \lambda\,\mathrm{KL}\!\left(\mathbf{T}^\top \mathbf{1}_N \,\|\, \mathbf{q}\right)
- \varepsilon H(\mathbf{T}),
$$

where $$\langle \mathbf{U}, \mathbf{V} \rangle = \sum_{i,j} U_{ij} V_{ij}$$, $$H(\mathbf{T}) = -\sum_{i,j} T_{ij}(\log T_{ij} - 1)$$, and $$\mathrm{KL}(\mathbf{u} \,\|\, \mathbf{v}) = \sum_j \left(u_j \log \frac{u_j}{v_j} - u_j + v_j\right)$$.
</div>

<div class="textbook-theorem" markdown="1">
<strong>Proposition 3.3 (Factorized Quadratic Gromov–Wasserstein Penalty).</strong> Under the multiplicative loss $$L(a, b) = ab$$, the Gromov–Wasserstein discrepancy factorizes as

$$
\mathcal{F}_{\mathrm{GW}}(\mathbf{T}) = \sum_{i,k=1}^N \sum_{j,l=1}^K C^v_{ik} C^a_{jl} T_{ij} T_{kl} = \langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T} \rangle.
$$

Moreover, $$\mathcal{F}_{\mathrm{GW}}(\mathbf{T}) \ge 0$$ for all $$\mathbf{T} \ge 0$$, and a pair of frames $$(i, k)$$ incurs a positive penalty $$\frac{1}{r} T_{ij} T_{kl}$$ if and only if $$1 \le \lvert i-k \rvert \le Nr$$ and $$j \ne l$$.
</div>

<div class="textbook-proof" markdown="1">
<strong>Proof.</strong> By matrix multiplication, the $$(i, j)$$ entry of $$\mathbf{C}^v \mathbf{T} \mathbf{C}^a$$ is

$$
(\mathbf{C}^v \mathbf{T} \mathbf{C}^a)_{ij} = \sum_{k=1}^N \sum_{l=1}^K C^v_{ik} T_{kl} C^a_{lj}.
$$

Since $$\mathbf{C}^a$$ is symmetric ($$C^a_{lj} = C^a_{jl}$$), taking the Frobenius inner product with $$\mathbf{T}$$ yields $$\langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T} \rangle = \sum_{i,k,j,l} C^v_{ik} C^a_{jl} T_{ij} T_{kl}$$. Nonnegativity of all entries guarantees $$\mathcal{F}_{\mathrm{GW}}(\mathbf{T}) \ge 0$$, with nonzero contributions precisely when $$C^v_{ik} = 1/r$$ and $$C^a_{jl} = 1$$. $$\square$$
</div>

<div class="textbook-theorem" markdown="1">
<strong>Theorem 3.4 (Projected Mirror Descent Solver for ASOT).</strong> Because $$\mathbf{C}^v$$ and $$\mathbf{C}^a$$ are symmetric, the gradient of the transport energy $$\mathcal{E}(\mathbf{T}) = (1-\alpha)\langle \mathbf{C}^k, \mathbf{T}\rangle + \alpha\langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T}\rangle$$ is

$$
\nabla \mathcal{E}(\mathbf{T}) = (1-\alpha)\mathbf{C}^k + 2\alpha \mathbf{C}^v \mathbf{T} \mathbf{C}^a.
$$

Using the KL Bregman divergence induced by negative entropy, each Projected Mirror Descent iteration with step size $$\tau > 0$$ consists of:

1. **Mirror update:** $$\widetilde{\mathbf{T}}^{(t)} = \mathbf{T}^{(t)} \odot \exp\!\left(-\tau \nabla \mathcal{E}(\mathbf{T}^{(t)})\right)$$.
2. **KL projection (Unbalanced Sinkhorn scaling):** Project $$\widetilde{\mathbf{T}}^{(t)}$$ onto the strictly convex subproblem with row constraint $$\mathbf{T}\mathbf{1}_K = \mathbf{p}$$ and column penalty $$\lambda\,\mathrm{KL}(\mathbf{T}^\top \mathbf{1}_N \,\|\, \mathbf{q})$$ via alternating row–column scaling.

Every operation reduces to batched matrix products and element-wise exponentials, enabling fast GPU execution in a few dozen iterations.
</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">
<strong>Example 4.1 (Hand Verification: KOT vs. FGW vs. FUGW for $$N = 4, K = 2$$).</strong> Consider a 4-frame clip ($$\mathbf{p} = \frac{1}{4}\mathbf{1}_4$$) and $$K = 2$$ actions ($$\mathbf{q} = \frac{1}{2}\mathbf{1}_2$$). Suppose frame $$2$$ has mild visual noise, giving the cost matrix

$$
\mathbf{C}^k = \begin{pmatrix} 0.1 & 0.9 \\ 0.55 & 0.45 \\ 0.1 & 0.9 \\ 0.1 & 0.9 \end{pmatrix}.
$$

Set neighborhood radius $$Nr = 1$$ (adjacent frames only, $$r = 1/4 \Rightarrow 1/r = 4$$). Compare two hard assignments in $$\mathcal{U}(\mathbf{p})$$:

- **Noisy plan $$\mathbf{T}_{\text{noisy}}$$** (labels $$[1, 2, 1, 1]$$, mass $$0.25$$ on the chosen column per row):
  - KOT cost: $$\langle \mathbf{C}^k, \mathbf{T}_{\text{noisy}}\rangle = 0.25(0.1 + 0.45 + 0.1 + 0.1) = 0.1875$$.
  - GW cost: two adjacent transitions $$(1,2)$$ and $$(2,3)$$ give $$4$$ ordered pairs, each incurring $$4 \times 0.25 \times 0.25 = 0.25$$, so $$\mathcal{F}_{\mathrm{GW}}(\mathbf{T}_{\text{noisy}}) = 1.0$$.
  - Column marginal: $$\mathbf{T}_{\text{noisy}}^\top \mathbf{1}_4 = (0.75, 0.25)^\top$$.

- **Smooth plan $$\mathbf{T}_{\text{smooth}}$$** (labels $$[1, 1, 1, 1]$$):
  - KOT cost: $$\langle \mathbf{C}^k, \mathbf{T}_{\text{smooth}}\rangle = 0.25(0.1 + 0.55 + 0.1 + 0.1) = 0.2125$$.
  - GW cost: $$\mathcal{F}_{\mathrm{GW}}(\mathbf{T}_{\text{smooth}}) = 0$$.
  - Column marginal: $$\mathbf{T}_{\text{smooth}}^\top \mathbf{1}_4 = (1.0, 0.0)^\top$$.

**Comparison:**
1. Under **KOT** ($$\alpha = 0$$): $$0.1875 < 0.2125$$, so KOT picks $$\mathbf{T}_{\text{noisy}}$$ and flickers at frame $$2$$.
2. Under **Balanced FGW** ($$\mathbf{T}^\top \mathbf{1}_4 = (0.5, 0.5)^\top$$): both plans are **infeasible**; the solver must hallucinate two frames of absent action $$2$$.
3. Under **ASOT (FUGW)** with $$\alpha = 0.2, \lambda = 0.05$$:
   - $$\mathrm{KL}((0.75, 0.25) \,\|\, (0.5, 0.5)) \approx 0.1308$$, while $$\mathrm{KL}((1.0, 0.0) \,\|\, (0.5, 0.5)) = \ln 2 \approx 0.6931$$.
   - Total objective: $$\mathcal{F}(\mathbf{T}_{\text{noisy}}) \approx 0.3565$$ vs. $$\mathcal{F}(\mathbf{T}_{\text{smooth}}) \approx 0.2047$$.

ASOT suppresses the noisy jump at frame $$2$$ while allowing absent action $$2$$ to vanish cleanly.
</div>

## 5. Applications

- **Self-Training for Unsupervised Video Action Segmentation:** In Xu & Gould (CVPR 2024), ASOT serves both as a standalone temporal post-processor and as a **pseudo-label generator** inside a self-training loop: frame embeddings $$\mathbf{X}$$ define $$\mathbf{C}^k$$, ASOT decodes temporally coherent soft labels $$\mathbf{T}^\star$$, and those labels train the frame encoder on benchmarks including *Breakfast*, *50-Salads*, *YouTube Instructions*, and *Desktop Assembly*.
- **Order-Free Procedural Modeling:** Because ASOT enforces locality without a fixed left-to-right grammar, FUGW formulations extend naturally to surgical phase recognition, wearable sensor segmentation, and multimodal text–video alignment.
- **Connection to Nonconvex Deep Learning Optimization:** Although $$\langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T}\rangle$$ is nonconvex, entropic regularization $$-\varepsilon H(\mathbf{T})$$ smooths the landscape so Projected Mirror Descent reaches high-quality stationary points in a few dozen GPU iterations.

## 6. Exercises and Extensions

### Tier 1: Computational

1. In Example 4.1, increase $$\lambda$$ from $$0.05$$ to $$\lambda = 0.5$$ while keeping $$\alpha = 0.2$$. Recompute $$\mathcal{F}(\mathbf{T}_{\text{noisy}})$$ and $$\mathcal{F}(\mathbf{T}_{\text{smooth}})$$ and determine which plan wins.

<details markdown="1">
<summary>Solution</summary>

- $$\mathcal{F}(\mathbf{T}_{\text{noisy}}) \approx 0.8(0.1875) + 0.2(1.0) + 0.5(0.1308) = 0.4154$$.
- $$\mathcal{F}(\mathbf{T}_{\text{smooth}}) \approx 0.8(0.2125) + 0.2(0) + 0.5(0.6931) = 0.5166$$.

When $$\lambda$$ is too large, the KL penalty against dropping action $$2$$ outweighs the GW smoothness gain, reverting to the noisy plan.
</details>

### Tier 2: Conceptual

2. Why does ASOT enforce a hard constraint on the **rows** ($$\mathbf{T}\mathbf{1}_K = \mathbf{p}$$) while relaxing the **columns** ($$\mathbf{T}^\top \mathbf{1}_N \approx \mathbf{q}$$) via KL divergence? What would happen if the two were swapped?

<details markdown="1">
<summary>Solution</summary>

Every row corresponds to a physical frame in the video and must receive total assignment probability $$\frac{1}{N}$$. Every column corresponds to an action class whose duration can vary widely or equal $$0$$ in a given video. Swapping the constraints would let the solver discard difficult frames while still forcing all actions to appear equally often.
</details>

### Tier 3: Analytical & Proofs

3. Show that when $$\mathbf{C}^v$$ is a banded matrix of radius $$m = \lfloor Nr \rfloor$$ and $$\mathbf{C}^a = \mathbf{1}_K \mathbf{1}_K^\top - \mathbf{I}_K$$, the product $$\mathbf{C}^v \mathbf{T} \mathbf{C}^a$$ can be computed in $$\mathcal{O}(NK)$$ time instead of $$\mathcal{O}(N^2 K + NK^2)$$.

<details markdown="1">
<summary>Solution</summary>

First, $$\mathbf{T}\mathbf{C}^a = (\mathbf{T}\mathbf{1}_K)\mathbf{1}_K^\top - \mathbf{T} = \mathbf{p}\mathbf{1}_K^\top - \mathbf{T}$$ takes $$\mathcal{O}(NK)$$ operations. Second, multiplying by the constant-weight banded matrix $$\mathbf{C}^v$$ is a 1D sliding-window sum of radius $$m$$ (minus the center entry) along the time axis, computable in $$\mathcal{O}(NK)$$ via prefix sums.
</details>

### Tier 4: Comparative & Critical Thinking

4. Compare three action segmentation decoders: (a) **Frame-wise argmax (KOT)**, (b) **HMM Viterbi decoding**, and (c) **ASOT (FUGW)** across temporal coherence, order assumptions, missing/repeated actions, and GPU parallelism.

<details markdown="1">
<summary>Solution</summary>

| Criterion | Frame-wise Argmax (KOT) | HMM + Viterbi | ASOT (FUGW) |
| :--- | :--- | :--- | :--- |
| Temporal coherence | None (flickering) | Yes (via transition matrix) | Yes (via quadratic GW penalty) |
| Requires known action order | No | Typically yes | No |
| Handles repeated / absent actions | Noisy | Rigid in left-to-right HMMs | Naturally via Unbalanced KL |
| GPU parallelism | Fully parallel | Sequential over $$N$$ | Fully parallel via matrix ops |

Use argmax when features are nearly noiseless, HMM/Viterbi when a strict known grammar governs the sequence, and ASOT for unsupervised, order-free, GPU-batched segmentation.
</details>

### Tier 5: Exploratory

5. Implement Projected Mirror Descent for ASOT in Python/PyTorch (~40 lines) on a synthetic $$N = 200, K = 5$$ noisy cost matrix $$\mathbf{C}^k$$. Sweep $$(\alpha, \lambda, r)$$ and analyze how segmentation boundaries and sensitivity to very brief actions behave.

## Summary

<div class="content-box summary-box textbook-block" markdown="1">
- **ASOT** frames unsupervised action segmentation as a **Fused Unbalanced Gromov–Wasserstein (FUGW)** problem over $$\mathcal{U}(\mathbf{p}) = \{\mathbf{T} \ge 0 : \mathbf{T}\mathbf{1}_K = \mathbf{p}\}$$.
- Its three terms work in tandem: **KOT** preserves visual similarity, **GW** enforces order-free temporal coherence, and **Unbalanced KL** adapts to imbalanced or absent actions.
- With entropic regularization $$-\varepsilon H(\mathbf{T})$$, **Projected Mirror Descent** solves this nonconvex objective in milliseconds on GPUs, powering both post-processing and self-training.
</div>
