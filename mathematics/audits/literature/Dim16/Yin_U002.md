---
author: Yin
---

# Cubical torsion averages of a Laurent polynomial

<a id="dim16-u002"></a>
<a id="cubical-grid"></a>
## Theorem 1 applied to equation (B)

Let \(d\ge1\) be fixed and let \(P\) be any fixed nonzero element of \(\mathbb Z[X_1^{\pm1},\ldots,X_d^{\pm1}]\).
For a positive integer \(N\), let \(\mu_N=\{z\in\mathbb C:z^N=1\}\), and give \(\mathbb T^d=(S^1)^d\) its Haar probability measure \(d\theta\).
Dimitrov's Theorem 1 gives
\[
 \lim_{N\to\infty}\frac{1}{N^d}
     \sum_{\substack{\boldsymbol\zeta\in\mu_N^d\\P(\boldsymbol\zeta)\ne0}}
                  \log|P(\boldsymbol\zeta)|
     =\int_{\mathbb T^d}\log|P(\mathbf z)|\,d\theta
     =m(P).
\]
Every coordinate ranges independently over all \(N\)-th roots of unity, including those of smaller order.
A point at which \(P\) vanishes contributes no summand, and the denominator is the cardinality \(N^d\) of the original grid, including all its zero points.
The theorem permits \(P\) to have zeros on the unit torus and gives convergence through all positive integer \(N\) tending to infinity. [Equation (B), printed p. 5](../../../literature/pdf/Dim16.pdf#page=5) and [Theorem 1, printed p. 6](../../../literature/pdf/Dim16.pdf#page=6).

The inspection on 2026-12-10 checked the retained arXiv:1611.04664v2 edition against the public versioned text.
Equation (B) on p. 5 displays the finite-group normalization and the exact nonvanishing condition.
Theorem 1 on p. 6 specifies the sublattices \(\Gamma=N\mathbb Z^d\), whose annihilators are precisely the full groups \(\mu_N^d\).
This unit accepts that arithmetic statement at theorem level.
Dimitrov's proof, an error rate, and extensions to primitive-coordinate samples, power graphs or general sublattices are outside the scope of the inspection. [Versioned arXiv text, Section 1](https://arxiv.org/html/1611.04664v2#S1).
