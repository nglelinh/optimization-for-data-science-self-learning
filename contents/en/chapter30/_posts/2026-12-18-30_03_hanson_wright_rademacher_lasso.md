---
layout: post
title: "30-03 Hanson–Wright, Rademacher Complexity, and Sparse Recovery (Lasso)"
chapter: '30'
order: 3
categories:
- chapter30
lang: en
lesson_type: optional
---

> **Free online reference:** Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science* (2nd ed., Cambridge University Press, 2026) — personal-use PDF: [HDP-2.pdf (UC Irvine)](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-2.pdf) · book page: [HDP-book.html](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html).

<div class="textbook-objectives" markdown="1">

**Learning Objectives**

After completing this lesson, you will be able to:

1. State and apply the **Hanson–Wright inequality** for concentration of random quadratic forms $$X^\top A X$$.

2. Use **symmetrization** and **Rademacher complexity** to derive uniform generalization bounds for Empirical Risk Minimization (ERM).

3. Define **Gaussian width** $$w(T)$$ and connect it to the **Matrix Deviation Inequality**.

4. Explain why convex **Lasso /** $$\ell_1$$**-minimization** recovers $$s$$-sparse vectors in $$\mathbb{R}^d$$ using only $$m = O(s \ln(2d/s))$$ random measurements.

</div>

## 1. Opening Problem

Consider an underdetermined linear regression model ($$m \ll d$$):

$$
y = A x^* + \xi, \qquad A \in \mathbb{R}^{m \times d}, \; x^* \in \mathbb{R}^d.
$$

Without structural assumptions, this linear system has infinitely many solutions. However, if $$x^*$$ is $$s$$**-sparse** (at most $$s$$ nonzero entries, $$\lVert x^* \rVert_0 \le s$$), we can solve the convex **Basis Pursuit / Lasso** program:

$$
\min_{x \in \mathbb{R}^d} \; \lVert x \rVert_1 \quad \text{s.t.} \quad Ax = Ax^* \qquad \text{(or } \min_{x \in \mathbb{R}^d} \frac{1}{2m}\lVert Ax - y \rVert_2^2 + \lambda \lVert x \rVert_1 \text{)}.
$$

Similarly, in supervised learning (ERM), we must control the empirical-to-population gap **uniformly** over the hypothesis class $$\mathcal{W}$$: $$\sup_{w \in \mathcal{W}} \lvert \hat{L}(w) - L(w) \rvert$$.

**Question:** What geometric quantity measures the true "effective size" of a set $$\mathcal{W}$$ (or a sparse set), governing both ERM generalization error and the minimum sample count $$m$$ for Lasso?

## 2. Intuition and Exploration

Three tools from Chapters 6–9 of Vershynin answer this question cleanly:

* **Hanson–Wright (Chapter 6):** Quadratic forms $$X^\top A X$$ appear throughout least-squares analysis and norm concentration. When coordinates of $$X$$ are independent and sub-Gaussian, $$X^\top A X$$ concentrates around its expectation governed by $$\lVert A \rVert_F$$ (Gaussian tail) and $$\lVert A \rVert$$ (exponential tail).

* **Symmetrization & Rademacher complexity (Chapters 6–8):** By introducing independent Rademacher signs $$\varepsilon_i \in \{-1, +1\}$$, uniform generalization reduces to measuring how well $$\mathcal{F}$$ aligns with pure random noise.

* **Gaussian width & matrix deviations (Chapters 7 & 9):** For a bounded set $$T \subset \mathbb{R}^d$$, its Gaussian width $$w(T) = \mathbb{E}\sup_{x \in T} \langle g, x \rangle$$ ($$g \sim \mathcal{N}(0, I_d)$$) replaces ambient dimension $$d$$ as the effective complexity. For unit $$s$$-sparse vectors, $$w(T)^2 \asymp s \ln(2d/s) \ll d$$.

## 3. Formal Definitions and Main Results

<div class="textbook-theorem" markdown="1">

**Theorem 1 (Hanson–Wright Inequality).**
Let $$X = (X_1, \dots, X_d)^\top \in \mathbb{R}^d$$ have independent mean-zero coordinates with $$\lVert X_i \rVert_{\psi_2} \le K$$. For any real matrix $$A \in \mathbb{R}^{d \times d}$$, there exists an absolute constant $$c > 0$$ such that for every $$t \ge 0$$,

$$
\mathbb{P}\Bigl\{ \bigl\lvert X^\top A X - \mathbb{E}[X^\top A X] \bigr\rvert \ge t \Bigr\} \le 2\exp\left( -c \min\left( \frac{t^2}{K^4 \lVert A \rVert_F^2}, \; \frac{t}{K^2 \lVert A \rVert} \right) \right).
$$

</div>

<div class="textbook-definition" markdown="1">

**Definition 1 (Empirical Rademacher Complexity).**
Given a function class $$\mathcal{F}$$, a sample $$S = (z_1, \dots, z_N)$$, and i.i.d. Rademacher signs $$\varepsilon_1, \dots, \varepsilon_N \in \{-1, +1\}$$, the **empirical Rademacher complexity** of $$\mathcal{F}$$ on $$S$$ is

$$
\hat{\mathcal{R}}_S(\mathcal{F}) = \mathbb{E}_{\varepsilon}\left[ \sup_{f \in \mathcal{F}} \frac{1}{N} \sum_{i=1}^{N} \varepsilon_i f(z_i) \right].
$$

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 2 (Symmetrization and Uniform Generalization).**
For i.i.d. samples $$z_1, \dots, z_N$$ and function class $$\mathcal{F}$$,

$$
\mathbb{E}\left[ \sup_{f \in \mathcal{F}} \left\lvert \frac{1}{N}\sum_{i=1}^{N} \bigl(f(z_i) - \mathbb{E}[f(z_i)]\bigr) \right\rvert \right] \le 2\, \mathbb{E}\bigl[\hat{\mathcal{R}}_S(\mathcal{F})\bigr].
$$

If $$f(z) \in [0, 1]$$ for all $$f \in \mathcal{F}$$, combining with McDiarmid's bounded-differences inequality yields, with probability at least $$1 - \delta$$ uniformly over all $$f \in \mathcal{F}$$:

$$
\mathbb{E}[f(z)] - \frac{1}{N}\sum_{i=1}^{N} f(z_i) \le 2\, \hat{\mathcal{R}}_S(\mathcal{F}) + 3\sqrt{\frac{\ln(2/\delta)}{2N}}.
$$

</div>

<div class="textbook-definition" markdown="1">

**Definition 2 (Gaussian Width).**
For a bounded set $$T \subset \mathbb{R}^d$$ and $$g \sim \mathcal{N}(0, I_d)$$, the **Gaussian width** of $$T$$ is

$$
w(T) = \mathbb{E}\left[ \sup_{x \in T} \langle g, x \rangle \right].
$$

Its square $$w(T)^2$$ serves as the **effective dimension** of $$T$$ (for the unit sphere, $$w(\mathbb{S}^{d-1})^2 \approx d$$).

</div>

<div class="textbook-theorem" markdown="1">

**Theorem 3 (Matrix Deviation Inequality & Sparse Recovery).**
Let $$A \in \mathbb{R}^{m \times d}$$ have independent, isotropic ($$\mathbb{E}[A_i A_i^\top] = I_d$$), sub-Gaussian rows with $$\lVert A_i \rVert_{\psi_2} \le K$$. For any bounded set $$T \subset \mathbb{R}^d$$, there exists a constant $$C_K > 0$$ depending only on $$K$$ such that

$$
\mathbb{E}\left[ \sup_{x \in T} \bigl\lvert \lVert Ax \rVert_2 - \sqrt{m}\lVert x \rVert_2 \bigr\rvert \right] \le C_K \cdot w(T).
$$

*Corollary for Lasso / Basis Pursuit:* On the unit tangent cone intersections for $$s$$-sparse vectors, $$w(T) \le C\sqrt{s \ln(2d/s)}$$. Hence $$m \ge C_1 \varepsilon^{-2} s \ln(2d/s)$$ random measurements guarantee restricted isometry / restricted eigenvalue conditions, ensuring exact (or noise-stable) sparse recovery via convex $$\ell_1$$ optimization.

</div>

## 4. Worked Examples and Computation

<div class="textbook-example" markdown="1">

**Example 1 (Measurement savings in sparse recovery).**
Take $$d = 10\,000$$ and sparsity $$s = 20$$. Classical linear algebra requires $$m = 10\,000$$ measurements. With Lasso, the effective dimension scales as

$$
s \ln\left(\frac{2d}{s}\right) = 20 \ln(1000) \approx 138.2,
$$

allowing accurate recovery from far fewer than $$d$$ measurements.

</div>

<div class="textbook-example" markdown="1">

**Example 2 (Rademacher complexity of** $$\ell_2$$**-bounded linear predictors).**
Let $$\mathcal{F}_B = \{x \mapsto \langle w, x \rangle : \lVert w \rVert_2 \le B\}$$ with $$\lVert x_i \rVert_2 \le R$$. Using Jensen's inequality and orthogonality $$\mathbb{E}[\varepsilon_i \varepsilon_j] = \delta_{ij}$$:

$$
\hat{\mathcal{R}}_S(\mathcal{F}_B) = \frac{B}{N}\mathbb{E}_\varepsilon\left\lVert \sum_{i=1}^N \varepsilon_i x_i \right\rVert_2 \le \frac{B}{N}\sqrt{\sum_{i=1}^N \lVert x_i \rVert_2^2} \le \frac{BR}{\sqrt{N}}.
$$

The bound decays as $$O(BR/\sqrt{N})$$ independently of ambient dimension $$d$$.

</div>

## 5. Applications

1. **Lasso & Elastic Net:** Restricted eigenvalue conditions implied by the Matrix Deviation Inequality yield $$\ell_2$$ estimation error $$O\bigl(\sigma\sqrt{(s \ln d)/m}\bigr)$$.

2. **SVMs & margin-based classifiers:** Talagrand's contraction lemma (Chapter 6) combines with linear Rademacher bounds to control Lipschitz losses (hinge, logistic).

3. **Random quadratic forms in statistics & spectral algorithms:** Hanson–Wright underpins prediction-error concentration $$\lVert A(\hat{x} - x^*) \rVert_2^2$$ and low-rank graph recovery.

## 6. Exercises and Extensions

### Tier 1: Computational

1. Compute $$s \ln(2d/s)$$ for $$d = 5000$$ and $$s = 15$$, and express it as a percentage of $$d$$.

<details markdown="1">
<summary>Answer</summary>

$$15 \ln(10000/15) \approx 15 \cdot 6.502 \approx 97.5$$, which is about $$1.95\%$$ of $$d$$.

</details>

### Tier 2: Conceptual

2. Why do both the Frobenius norm $$\lVert A \rVert_F$$ and the operator norm $$\lVert A \rVert$$ appear in the Hanson–Wright inequality?

<details markdown="1">
<summary>Answer</summary>

$$\lVert A \rVert_F^2$$ controls the variance of $$X^\top A X$$ (driving the Gaussian tail $$e^{-ct^2/\lVert A \rVert_F^2}$$ for moderate $$t$$), while $$\lVert A \rVert$$ controls the maximum single-direction sensitivity (driving the sub-exponential tail $$e^{-ct/\lVert A \rVert}$$ for large $$t$$).

</details>

### Tier 3: Analytical & Proofs

3. Use Cauchy–Schwarz and Jensen's inequality to prove $$w(T) \le \sqrt{d} \cdot \operatorname{rad}(T)$$ for every bounded set $$T \subset \mathbb{R}^d$$.

<details markdown="1">
<summary>Answer</summary>

For all $$x \in T$$, $$\langle g, x \rangle \le \lVert g \rVert_2 \lVert x \rVert_2 \le \lVert g \rVert_2 \operatorname{rad}(T)$$. Taking the supremum over $$T$$ and then expectation gives $$w(T) \le \operatorname{rad}(T)\mathbb{E}\lVert g \rVert_2 \le \operatorname{rad}(T)\sqrt{\mathbb{E}\lVert g \rVert_2^2} = \sqrt{d}\operatorname{rad}(T)$$.

</details>

### Tier 4: Comparative & Critical Thinking

4. Compare the Rademacher complexity of $$\ell_2$$-constrained linear models ($$\lVert w \rVert_2 \le B$$, $$\lVert x_i \rVert_2 \le R$$) versus $$\ell_1$$-constrained models ($$\lVert w \rVert_1 \le B$$, $$\lVert x_i \rVert_\infty \le R_\infty$$). When does $$\ell_1$$ yield a substantially sharper bound?

<details markdown="1">
<summary>Answer</summary>

The $$\ell_2$$ bound scales as $$O(BR/\sqrt{N})$$, while the $$\ell_1$$ bound scales as $$O(BR_\infty\sqrt{(\ln d)/N})$$. When features have dense bounded coordinates ($$\lVert x_i \rVert_2 \approx \sqrt{d} R_\infty$$), $$\ell_1$$ dramatically outperforms $$\ell_2$$ because $$\sqrt{\ln d} \ll \sqrt{d}$$.

</details>

### Tier 5: Exploratory

5. Implement Lasso recovery in Python (via `scikit-learn` or proximal gradient/ISTA) for $$d = 500$$, $$s = 10$$, and Gaussian $$A \in \mathbb{R}^{m \times d}$$. Sweep $$m$$ from $$20$$ to $$200$$ and plot the empirical recovery probability ($$\lVert \hat{x} - x^* \rVert_2 / \lVert x^* \rVert_2 < 10^{-3}$$) to observe the **phase transition**.

**Additional Practice.**
Explore Dudley's inequality, Talagrand's contraction lemma, and the $$M^*$$ theorem in *High-Dimensional Probability* (2nd ed., 2026), Chapters 6, 8, and 9.

<div class="content-box summary-box textbook-block" markdown="1">

## Summary

* **Hanson–Wright** extends Bernstein-type concentration to random quadratic forms $$X^\top A X$$ via $$\lVert A \rVert_F$$ and $$\lVert A \rVert$$.

* **Symmetrization & Rademacher complexity** turn uniform ERM generalization bounds into the expected alignment with random signs.

* **Gaussian width** $$w(T)$$ **& Matrix Deviation** capture effective dimension $$w(T)^2$$, establishing why Lasso recovers $$s$$-sparse vectors from $$m = O(s \ln(2d/s))$$ measurements.

</div>