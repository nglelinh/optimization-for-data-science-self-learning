---
layout: post
title: "30-01 High-Dimensional Probability and Concentration Inequalities for Optimization"
chapter: '30'
order: 1
categories:
- chapter30
lang: en
lesson_type: optional
---

> **Free online reference:** Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science* (2nd ed., Cambridge University Press, 2026) — personal-use PDF: [HDP-2.pdf (UC Irvine)](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-2.pdf) · book page: [HDP-book.html](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html).

<div class="textbook-objectives" markdown="1">

**Learning Objectives**

After completing this lesson, you will be able to:
1. Explain why averages of independent random variables concentrate exponentially tightly around their expectation (Hoeffding and Bernstein inequalities).
2. Distinguish sub-Gaussian ($$\|\cdot\|_{\psi_2}$$) and sub-exponential ($$\|\cdot\|_{\psi_1}$$) norms and apply them to mini-batch SGD gradient error analysis.
3. State and apply Maurey's empirical method and the Johnson–Lindenstrauss (JL) lemma to convex-hull approximation, Frank–Wolfe, and sketching.
4. Connect basic random matrix concentration ideas (covariance estimation, spectral norm) to conditioning and stability in high-dimensional convex optimization.

</div>

## 1. Opening Problem

Consider Empirical Risk Minimization over $$N$$ i.i.d. data samples:

$$\min_{w \in \mathcal{W} \subset \mathbb{R}^d} \; \hat{L}(w) = \frac{1}{N} \sum_{i=1}^{N} \ell(w; z_i), \qquad \text{approximating} \qquad L(w) = \mathbb{E}_{z \sim \mathcal{D}}[\ell(w; z)].$$

In modern data science, the dimension $$d$$ can reach thousands or millions. When running mini-batch SGD with batch size $$B$$, each update uses the noisy gradient $$\hat{g}_t = \frac{1}{B}\sum_{j \in \mathcal{B}_t} \nabla \ell(w_t; z_j)$$ rather than the true gradient $$\nabla L(w_t)$$. Likewise, representing a point in $$\operatorname{conv}(T) \subset \mathbb{R}^d$$ exactly via Carathéodory's theorem requires up to $$d + 1$$ vertices—prohibitive when $$d$$ is huge.

**Question:** How many samples $$B$$ (or vertices $$k$$, or projected dimensions $$m$$) are needed so that the approximation error is below $$\varepsilon > 0$$ with probability at least $$1 - \delta$$, **without paying a heavy penalty in dimension $$d$$**?

## 2. Intuition and Exploration

Probability in high dimensions behaves very differently from 2D/3D intuition:

- **Concentration of measure:** Even when individual terms $$X_i$$ fluctuate across $$[a_i, b_i]$$, positive and negative deviations cancel out in averages. The probability that $$\left\lvert \frac{1}{N}\sum_{i=1}^N (X_i - \mathbb{E}[X_i]) \right\rvert \ge t$$ decays **exponentially** as $$e^{-c N t^2}$$, vastly outperforming Chebyshev's $$O(1/(Nt^2))$$.
- **Thin-shell phenomenon:** A standard Gaussian vector $$g \sim \mathcal{N}(0, I_d)$$ rarely lies near the origin; its norm $$\lVert g \rVert_2$$ concentrates tightly within a thin shell around radius $$\sqrt{d}$$ of thickness $$O(1)$$.
- **Dimension-free randomized approximation:** Allowing an error tolerance $$\varepsilon$$, Maurey's empirical method approximates any point in a bounded convex hull using only $$k = O(1/\varepsilon^2)$$ vertices—**independent of $$d$$**. Similarly, the Johnson–Lindenstrauss lemma embeds $$N$$ points from $$\mathbb{R}^d$$ into $$\mathbb{R}^m$$ with $$m = O(\varepsilon^{-2} \ln N)$$ while nearly preserving all pairwise distances.

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Maurey's Empirical Method).**
Let $$T \subset \mathbb{R}^d$$ satisfy $$\operatorname{diam}(T) \le 1$$, and let $$x \in \operatorname{conv}(T)$$. For every positive integer $$k$$, there exist $$x_1, \dots, x_k \in T$$ (repetitions allowed) such that

$$\left\lVert x - \frac{1}{k}\sum_{j=1}^{k} x_j \right\rVert_2 \le \frac{1}{\sqrt{k}}.$$

</div>

<div class="textbook-proof" markdown="1">

*Proof.* Write $$x = \sum_{i=1}^m \lambda_i z_i$$ with $$z_i \in T$$, $$\lambda_i \ge 0$$, and $$\sum_{i=1}^m \lambda_i = 1$$. Translating $$T$$ if needed, assume $$\lVert z_i \rVert_2 \le 1$$. Let $$Z$$ be a random vector taking value $$z_i$$ with probability $$\lambda_i$$, so $$\mathbb{E}[Z] = x$$. For i.i.d. copies $$Z_1, \dots, Z_k$$ and $$\bar{Z} = \frac{1}{k}\sum_{j=1}^k Z_j$$:

$$\mathbb{E}\left\lVert \bar{Z} - x \right\rVert_2^2 = \frac{1}{k^2}\sum_{j=1}^{k}\mathbb{E}\left\lVert Z_j - x \right\rVert_2^2 = \frac{1}{k}\bigl(\mathbb{E}\lVert Z \rVert_2^2 - \lVert x \rVert_2^2\bigr) \le \frac{1}{k}.$$

Hence at least one realization $$(x_1, \dots, x_k)$$ satisfies $$\left\lVert \frac{1}{k}\sum_{j=1}^k x_j - x \right\rVert_2 \le \frac{1}{\sqrt{k}}$$. $$\square$$

</div>

<div class="textbook-definition" markdown="1">

**Definition 1 (Sub-Gaussian and Sub-Exponential Norms).**
For a real random variable $$X$$:
- The **sub-Gaussian norm** is

$$\lVert X \rVert_{\psi_2} = \inf\left\{ t > 0 : \mathbb{E}\left[\exp\left(\frac{X^2}{t^2}\right)\right] \le 2 \right\}.$$

- The **sub-exponential norm** is

$$\lVert X \rVert_{\psi_1} = \inf\left\{ t > 0 : \mathbb{E}\left[\exp\left(\frac{\lvert X \rvert}{t}\right)\right] \le 2 \right\}.$$

Key relation: $$X$$ is sub-Gaussian if and only if $$X^2$$ is sub-exponential, with $$\lVert X^2 \rVert_{\psi_1} = \lVert X \rVert_{\psi_2}^2$$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 2 (General Hoeffding Inequality).**
Let $$X_1, \dots, X_N$$ be independent, mean-zero, sub-Gaussian random variables. There exists an absolute constant $$c > 0$$ such that for every $$t \ge 0$$,

$$\mathbb{P}\left\{ \left\lvert \sum_{i=1}^{N} X_i \right\rvert \ge t \right\} \le 2\exp\left( -\frac{c\, t^2}{\sum_{i=1}^{N} \lVert X_i \rVert_{\psi_2}^2} \right).$$

*Bounded case:* If $$X_i \in [a_i, b_i]$$ are independent with $$\mathbb{E}[X_i] = 0$$, then explicitly

$$\mathbb{P}\left\{ \left\lvert \sum_{i=1}^{N} X_i \right\rvert \ge t \right\} \le 2\exp\left( -\frac{2t^2}{\sum_{i=1}^{N} (b_i - a_i)^2} \right).$$

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 3 (Bernstein's Inequality).**
Let $$X_1, \dots, X_N$$ be independent, mean-zero, sub-exponential random variables, and set $$K = \max_i \lVert X_i \rVert_{\psi_1}$$. There exists an absolute constant $$c > 0$$ such that for every $$t \ge 0$$,

$$\mathbb{P}\left\{ \left\lvert \sum_{i=1}^{N} X_i \right\rvert \ge t \right\} \le 2\exp\left( -c \min\left( \frac{t^2}{K^2 N}, \; \frac{t}{K} \right) \right).$$

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 4 (Johnson–Lindenstrauss Lemma).**
Let $$\mathcal{X} \subset \mathbb{R}^d$$ be a set of $$N$$ points and $$\varepsilon \in (0, 1)$$. For $$m \ge C \varepsilon^{-2} \ln N$$ (with an absolute constant $$C > 0$$), there exists a linear map $$Q : \mathbb{R}^d \to \mathbb{R}^m$$ (e.g., scaled random Gaussian projection) such that for all $$x, y \in \mathcal{X}$$,

$$(1 - \varepsilon)\lVert x - y \rVert_2 \le \lVert Qx - Qy \rVert_2 \le (1 + \varepsilon)\lVert x - y \rVert_2.$$

</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Mini-batch sample size via Hoeffding).**
Suppose each per-sample loss satisfies $$\ell(w; z_i) \in [0, 1]$$. We want $$\lvert \hat{L}(w) - L(w) \rvert < \varepsilon = 0.05$$ with probability at least $$1 - \delta = 0.99$$. How large must $$N$$ be?

*Solution.* Set $$X_i = \ell(w; z_i) - \mathbb{E}[\ell(w; z_i)]$$ (range width $$b_i - a_i = 1$$). Applying Hoeffding with $$t = N\varepsilon$$:

$$2\exp(-2N\varepsilon^2) \le \delta \implies N \ge \frac{1}{2\varepsilon^2}\ln\left(\frac{2}{\delta}\right) = 200 \ln(200) \approx 1060.$$

Notice this bound is completely **independent of the dimension $$d$$**.

</div>

<div class="textbook-example" markdown="1">

**Example 2 (Dimension-free sparse convex approximation).**
Given $$T \subset \mathbb{R}^{10000}$$ with $$\operatorname{diam}(T) \le 1$$, exact representation of $$x \in \operatorname{conv}(T)$$ can require $$10001$$ vertices. By Maurey's method, achieving Euclidean error $$\le 0.1$$ requires only $$k \ge 1/(0.1)^2 = 100$$ vertices with equal weights $$1/100$$.

</div>

## 5. Applications

1. **Mini-batch SGD and stochastic gradient estimation:** Hoeffding and Bernstein deliver high-probability error guarantees for sub-Gaussian or bounded loss gradients.
2. **Frank–Wolfe (Conditional Gradient):** Maurey's method directly mirrors the $$O(1/k)$$ convergence rate and sparsity of iterates after $$k$$ steps.
3. **Sketching least-squares optimization:** The Johnson–Lindenstrauss lemma compresses $$A \in \mathbb{R}^{N \times d}$$ ($$N \gg d$$) to $$QA \in \mathbb{R}^{m \times d}$$ before solving $$\min_x \lVert Ax - b \rVert_2^2$$.
4. **Covariance estimation & spectral conditioning:** Matrix Bernstein (Chapter 4) and chaining/Rademacher bounds (Chapters 6 & 8) govern uniform generalization errors.
5. **Compressed sensing, Lasso, and SDP:** Chapter 9 links matrix deviations on sets to exact/stable recovery with $$m = O(s \ln(d/s))$$ measurements.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Let $$X_1, \dots, X_N \in [-2, 2]$$ be independent with $$\mathbb{E}[X_i] = 0$$. Use Hoeffding's inequality to find the smallest $$N$$ ensuring $$\mathbb{P}\{\lvert \bar{X}_N \rvert \ge 0.1\} \le 0.05$$.

<details markdown="1">
<summary>Answer</summary>

With $$b_i - a_i = 4$$, we require $$2\exp\!\bigl(-2(0.1N)^2 / (16N)\bigr) = 2\exp(-N/800) \le 0.05$$, giving $$N \ge 800\ln(40) \approx 2952$$.

</details>

### Tier 2: Conceptual

2. Explain why for $$g \sim \mathcal{N}(0, I_d)$$, the squared norm $$\lVert g \rVert_2^2$$ is sub-exponential rather than sub-Gaussian.

<details markdown="1">
<summary>Answer</summary>

Each coordinate $$g_i$$ is sub-Gaussian, so its square $$g_i^2 \sim \chi_1^2$$ has exponential tail decay $$e^{-ct}$$ rather than Gaussian decay $$e^{-ct^2}$$. A sum of $$d$$ independent sub-exponential terms remains sub-exponential.

</details>

### Tier 3: Analytical & Proofs

3. Prove the one-sided Hoeffding inequality for independent $$X_1, \dots, X_N \in [0, 1]$$: $$\mathbb{P}\{\bar{X}_N - \mathbb{E}[\bar{X}_N] \ge \varepsilon\} \le \exp(-2N\varepsilon^2)$$.

<details markdown="1">
<summary>Answer</summary>

Apply Markov's inequality to $$\exp\!\bigl(\lambda \sum_{i=1}^N (X_i - \mathbb{E}[X_i])\bigr)$$ for $$\lambda > 0$$ and use Hoeffding's lemma $$\mathbb{E}[e^{\lambda(X_i - \mathbb{E}[X_i])}] \le e^{\lambda^2/8}$$. This yields $$\exp(-\lambda N\varepsilon + N\lambda^2/8)$$, which is minimized at $$\lambda = 4\varepsilon$$ to give $$\exp(-2N\varepsilon^2)$$.

</details>

### Tier 4: Comparative & Critical Thinking

4. Compare Chebyshev, Hoeffding, and Bernstein inequalities for choosing the mini-batch size in SGD. In what regime does the variance-sensitive form of Bernstein significantly outperform Hoeffding?

<details markdown="1">
<summary>Answer</summary>

Chebyshev scales as $$O(1/\delta)$$ with confidence failure probability $$\delta$$, whereas Hoeffding and Bernstein scale as $$O(\ln(1/\delta))$$. When the per-sample variance $$\sigma^2$$ is much smaller than the uniform bound squared $$M^2$$ (e.g., sparse gradients), Bernstein's variance-dependent bound is substantially tighter than Hoeffding's worst-case range bound.

</details>

### Tier 5: Exploratory

5. Run a short Python experiment with $$N = 100$$ points on the unit sphere in $$\mathbb{R}^{500}$$, applying a scaled Gaussian projection $$Q = \frac{1}{\sqrt{m}} G$$ for $$m \in \{20, 50, 100, 200\}$$. Plot the empirical maximum pairwise distortion $$\varepsilon$$ against the theoretical scaling $$\sqrt{(\ln N)/m}$$.

**Additional Practice.**
Work through selected exercises on $$\psi_2/\psi_1$$ norms, Lipschitz concentration, and matrix Bernstein in *High-Dimensional Probability* (2nd ed., 2026), Chapters 2–5.

<div class="content-box summary-box textbook-block" markdown="1">

## Summary

- **Dimension-free convex approximation:** Maurey's method approximates points in a bounded convex hull using $$k$$ vertices with error $$O(1/\sqrt{k})$$.
- **Concentration of independent sums:** Hoeffding governs sub-Gaussian/bounded terms; Bernstein governs sub-exponential terms with both Gaussian and exponential tail regimes.
- **Dimension reduction:** The Johnson–Lindenstrauss lemma preserves pairwise distances among $$N$$ points using $$m = O(\varepsilon^{-2}\ln N)$$ dimensions.
- **Suggested reading path in Vershynin (2026):** Chapter 2 (Hoeffding/Bernstein) $$\to$$ Chapter 3 (Random vectors & JL) $$\to$$ Chapter 4 (Random matrices & covariance estimation) $$\to$$ Chapters 5–6 (Lipschitz concentration, Hanson–Wright, symmetrization) $$\to$$ Chapters 8–9 (Chaining, Rademacher, compressed sensing & Lasso).

</div>
