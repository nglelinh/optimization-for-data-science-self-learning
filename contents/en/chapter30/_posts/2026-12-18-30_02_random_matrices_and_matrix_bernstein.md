---
layout: post
title: "30-02 Random Matrices, Matrix Bernstein, and Covariance Estimation"
chapter: '30'
order: 2
categories:
- chapter30
lang: en
lesson_type: optional
---

> **Free online reference:** Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science* (2nd ed., Cambridge University Press, 2026) — personal-use PDF: [HDP-2.pdf (UC Irvine)](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-2.pdf) · book page: [HDP-book.html](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html).

<div class="textbook-objectives" markdown="1">

**Learning Objectives**

After completing this lesson, you will be able to:
1. Understand the role of the operator (spectral) norm $$\lVert A \rVert$$ and $$\varepsilon$$-net arguments for bounding random matrix deviations.
2. State and apply the **Matrix Bernstein inequality** to sums of independent symmetric random matrices.
3. Determine the sample complexity $$N$$ required for the sample covariance matrix $$\Sigma_N$$ to approximate $$\Sigma$$ in spectral norm.
4. Connect matrix concentration to conditioning in quadratic optimization, PCA, subsampled Newton, and SDP relaxations.

</div>

## 1. Opening Problem

In optimization for machine learning (PCA, Ridge regression, Newton/quasi-Newton methods), the true covariance matrix $$\Sigma = \mathbb{E}[XX^\top] \in \mathbb{R}^{d \times d}$$ is unknown, and we only observe $$N$$ i.i.d. mean-zero samples $$X_1, \dots, X_N \in \mathbb{R}^d$$. We estimate it via the **sample covariance matrix**:

$$\Sigma_N = \frac{1}{N} \sum_{i=1}^{N} X_i X_i^\top.$$

While scalar Hoeffding can bound entrywise errors $$\max_{j,k} \lvert (\Sigma_N - \Sigma)_{jk} \rvert$$, convergence rates of optimization algorithms (through the condition number $$\kappa = \lambda_{\max}/\lambda_{\min}$$) depend on the **spectral norm** $$\lVert \Sigma_N - \Sigma \rVert$$.

**Question:** How many samples $$N$$ (as a function of dimension $$d$$ and spectrum of $$\Sigma$$) are needed to ensure $$\lVert \Sigma_N - \Sigma \rVert \le \varepsilon \lVert \Sigma \rVert$$ with high probability?

## 2. Intuition and Exploration

For any fixed unit vector $$x \in \mathbb{S}^{d-1}$$, the quadratic form $$x^\top (\Sigma_N - \Sigma) x$$ is an average of $$N$$ independent scalar random variables and concentrates tightly around $$0$$. The difficulty is taking the supremum over **all** directions on the sphere:

$$\lVert \Sigma_N - \Sigma \rVert = \sup_{x \in \mathbb{S}^{d-1}} \lvert x^\top (\Sigma_N - \Sigma) x \rvert.$$

Two core techniques in Chapter 4 of Vershynin handle this supremum:

- **$$\varepsilon$$-net (covering) argument:** Discretize $$\mathbb{S}^{d-1}$$ with a finite $$\frac{1}{4}$$-net $$\mathcal{N}$$ of size $$\lvert \mathcal{N} \rvert \le 9^d$$. The operator norm is at most twice the maximum over $$\mathcal{N}$$. A union bound costs $$\ln(9^d) = d\ln 9$$, yielding optimal sample complexity $$N = \Omega(d/\varepsilon^2)$$ for isotropic data.
- **Matrix Bernstein (matrix MGF):** Control $$\mathbb{E}\operatorname{tr}\exp(\lambda \sum_i S_i)$$ directly. When the data exhibits low **effective rank**, the required sample size depends on the effective rank times $$\ln d$$ rather than the ambient dimension $$d$$.

## 3. Formal Definitions and Main Results

<div class="textbook-definition" markdown="1">

**Definition 1 (Operator Norm and $$\varepsilon$$-net).**
- The **operator (spectral) norm** of $$A \in \mathbb{R}^{m \times d}$$ is
  $$\lVert A \rVert = \sup_{x \in \mathbb{S}^{d-1}} \lVert Ax \rVert_2 = s_{\max}(A).$$
  For real symmetric $$A$$, $$\lVert A \rVert = \sup_{x \in \mathbb{S}^{d-1}} \lvert x^\top A x \rvert = \max_i \lvert \lambda_i(A) \rvert$$.
- A finite subset $$\mathcal{N} \subset K$$ is an **$$\varepsilon$$-net** of $$K \subset \mathbb{R}^d$$ if every $$x \in K$$ lies within Euclidean distance $$\varepsilon$$ of some point in $$\mathcal{N}$$. On the unit sphere $$\mathbb{S}^{d-1}$$, there always exists an $$\varepsilon$$-net with $$\lvert \mathcal{N} \rvert \le (1 + 2/\varepsilon)^d$$.

</div>

<div class="textbook-lemma" markdown="1">

**Lemma 1 (Operator Norm on an $$\varepsilon$$-net).**
For any symmetric matrix $$A \in \mathbb{R}^{d \times d}$$ and any $$\varepsilon$$-net $$\mathcal{N}$$ of $$\mathbb{S}^{d-1}$$ with $$\varepsilon \in (0, 1/2)$$,

$$\lVert A \rVert \le \frac{1}{1 - 2\varepsilon} \max_{x \in \mathcal{N}} \lvert x^\top A x \rvert.$$

In particular, setting $$\varepsilon = \frac{1}{4}$$ ($$\lvert \mathcal{N} \rvert \le 9^d$$) gives $$\lVert A \rVert \le 2 \max_{x \in \mathcal{N}} \lvert x^\top A x \rvert$$.

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Matrix Bernstein Inequality).**
Let $$S_1, \dots, S_N \in \mathbb{R}^{d \times d}$$ be independent symmetric random matrices with $$\mathbb{E}[S_i] = 0$$ and $$\lVert S_i \rVert \le K$$ almost surely. Define the matrix variance parameter

$$\sigma^2 = \left\lVert \sum_{i=1}^{N} \mathbb{E}[S_i^2] \right\rVert.$$

Then for every $$t \ge 0$$,

$$\mathbb{P}\left\{ \left\lVert \sum_{i=1}^{N} S_i \right\rVert \ge t \right\} \le 2d \exp\left( -\frac{t^2 / 2}{\sigma^2 + K t / 3} \right).$$

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 2 (Covariance Estimation via Matrix Bernstein).**
Let $$X_1, \dots, X_N \in \mathbb{R}^d$$ be i.i.d. with $$\mathbb{E}[X_i] = 0$$, $$\mathbb{E}[X_i X_i^\top] = \Sigma$$, and $$\lVert X_i \rVert_2 \le \sqrt{M}$$ almost surely. For $$\Sigma_N = \frac{1}{N}\sum_{i=1}^N X_i X_i^\top$$, there exists an absolute constant $$C > 0$$ such that with probability at least $$1 - \delta$$,

$$\lVert \Sigma_N - \Sigma \rVert \le C \left( \sqrt{\frac{M \lVert \Sigma \rVert \ln(2d/\delta)}{N}} + \frac{M \ln(2d/\delta)}{N} \right).$$

In terms of the **effective rank** $$r(\Sigma) = \operatorname{tr}(\Sigma) / \lVert \Sigma \rVert \le d$$, when $$\lVert X_i \rVert_2^2 \approx \operatorname{tr}(\Sigma)$$ it suffices to take $$N = \Omega\bigl(\varepsilon^{-2} r(\Sigma) \ln(2d/\delta)\bigr)$$ samples.

</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Sample size for low effective rank covariance).**
Suppose $$d = 1000$$, $$\lVert \Sigma \rVert = 1$$, $$\operatorname{tr}(\Sigma) = 20$$ ($$r(\Sigma) = 20 \ll 1000$$), and $$\lVert X_i \rVert_2^2 \le M = 25$$. Setting $$S_i = \frac{1}{N}(X_i X_i^\top - \Sigma)$$ gives $$\lVert S_i \rVert \le 26/N$$ and $$\sigma^2 \le 25/N$$. To guarantee $$\mathbb{P}\{\lVert \Sigma_N - \Sigma \rVert \ge 0.2\} \le 0.01$$ ($$2d = 2000$$):

$$2000 \exp\left( -\frac{0.02\, N}{25 + 26 \cdot 0.2 / 3} \right) \le 0.01 \implies N \ge \frac{26.733}{0.02}\ln(200000) \approx 16\,316.$$

Compared with isotropic data ($$M \approx 1000$$), the low effective rank reduces the required sample count dramatically.

</div>

<div class="textbook-example" markdown="1">

**Example 2 ($$\varepsilon$$-net vs. Matrix Bernstein).**
For isotropic Gaussian data $$X_i \sim \mathcal{N}(0, I_d)$$ ($$r(\Sigma) = d$$), $$\varepsilon$$-net bounds achieve the optimal $$N = O(d/\varepsilon^2)$$ scaling without the $$\ln d$$ factor. When the spectrum decays rapidly ($$r(\Sigma) \ll d$$), Matrix Bernstein dominates by replacing $$d$$ with $$r(\Sigma) \ln d$$.

</div>

## 5. Applications

1. **Subsampled Newton & Ridge regression:** Matrix Bernstein ensures $$(1-\varepsilon) H \preceq \hat{H}_N \preceq (1+\varepsilon) H$$ for subsampled Hessians, preserving fast second-order convergence.
2. **PCA & Davis–Kahan theorem:** The angle between estimated and true top-$$k$$ eigenspaces scales as $$\lVert \Sigma_N - \Sigma \rVert / (\lambda_k - \lambda_{k+1})$$.
3. **SDP relaxations & spectral clustering:** Matrix Bernstein proves concentration of random graph adjacency matrices around their expectation, underpinning exact recovery guarantees in stochastic block models.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Let $$d = 200$$, and let $$S_i$$ be independent mean-zero symmetric matrices with $$\lVert S_i \rVert \le 1$$ and $$\sigma^2 = 16$$. Evaluate the Matrix Bernstein upper bound for $$\mathbb{P}\{\lVert \sum_i S_i \rVert \ge 10\}$$ and for $$t = 20$$.

<details markdown="1">
<summary>Answer</summary>

At $$t = 10$$: $$400 \exp(-50 / (16 + 10/3)) \approx 30.1$$ (vacuous, since $$t$$ is near $$\sqrt{\sigma^2 \ln(2d)}$$). At $$t = 20$$: $$400 \exp(-200 / (16 + 20/3)) \approx 0.059$$.

</details>

### Tier 2: Conceptual

2. Why does Matrix Bernstein carry a prefactor of $$2d$$ instead of $$2$$ as in the scalar Bernstein inequality?

<details markdown="1">
<summary>Answer</summary>

The proof bounds $$\lambda_{\max}$$ via $$\ln \operatorname{tr}\exp(\lambda \sum_i S_i)$$, where the trace sums over all $$d$$ eigenvalues. Taking a factor of $$d$$ accounts for all $$d$$ eigenvalues, and the factor of $$2$$ covers both the upper ($$\lambda_{\max}$$) and lower ($$-\lambda_{\min}$$) tails.

</details>

### Tier 3: Analytical & Proofs

3. Prove Lemma 1: for any symmetric $$A \in \mathbb{R}^{d \times d}$$ and any $$\varepsilon$$-net $$\mathcal{N}$$ of $$\mathbb{S}^{d-1}$$ with $$\varepsilon < 1/2$$, $$\lVert A \rVert \le \frac{1}{1 - 2\varepsilon} \max_{x \in \mathcal{N}} \lvert x^\top A x \rvert$$.

<details markdown="1">
<summary>Answer</summary>

Pick $$x \in \mathbb{S}^{d-1}$$ with $$\lvert x^\top A x \rvert = \lVert A \rVert$$, and $$x_0 \in \mathcal{N}$$ with $$\lVert x - x_0 \rVert_2 \le \varepsilon$$. Writing $$x^\top A x - x_0^\top A x_0 = (x - x_0)^\top A x + x_0^\top A (x - x_0)$$ yields $$\lVert A \rVert \le \lvert x_0^\top A x_0 \rvert + 2\varepsilon \lVert A \rVert$$. Rearranging gives the bound.

</details>

### Tier 4: Comparative & Critical Thinking

4. In high-dimensional quadratic optimization ($$d = 10^5$$), when should you prefer Matrix Bernstein over an $$\varepsilon$$-net bound, and when is the reverse true?

<details markdown="1">
<summary>Answer</summary>

Prefer Matrix Bernstein when the data has decaying spectrum ($$r(\Sigma) \ll d$$), yielding $$O(r(\Sigma)\ln d / \varepsilon^2)$$ samples. Prefer $$\varepsilon$$-net bounds for isotropic sub-Gaussian data ($$\Sigma = I_d$$, $$r(\Sigma) = d$$), which avoid the extra $$\ln d$$ factor.

</details>

### Tier 5: Exploratory

5. Simulate $$\Sigma_N$$ in Python for $$N \in \{50, 200, 1000, 5000\}$$ and $$d = 100$$ under (a) $$\Sigma = I_{100}$$ and (b) $$\Sigma = \operatorname{diag}(1, 1/2, \dots, 1/100)$$. Plot $$\lVert \Sigma_N - \Sigma \rVert$$ vs. $$N$$ and compare against the effective rank $$r(\Sigma)$$.

**Additional Practice.**
Explore the exercises on Davis–Kahan perturbation bounds, spectral clustering, and covariance estimation in *High-Dimensional Probability* (2nd ed., 2026), Chapter 4.

<div class="content-box summary-box textbook-block" markdown="1">

## Summary

- **$$\varepsilon$$-nets** reduce operator norm bounds on $$\mathbb{S}^{d-1}$$ to a finite maximum over $$(1 + 2/\varepsilon)^d$$ points, optimal for isotropic data.
- **Matrix Bernstein** controls spectral norm deviations of independent symmetric sums using the matrix variance $$\sigma^2$$ and spectral bound $$K$$, paying only a $$\ln(2d)$$ factor.
- **Effective rank $$r(\Sigma) = \operatorname{tr}(\Sigma)/\lVert \Sigma \rVert$$** drives covariance estimation sample complexity in PCA, subsampled Newton, and SDP.

</div>
