---
author: Yin
---

<a id="tom26-u001"></a>
# Finite exceptions for the heights of totally positive and totally real algebraic numbers

<a id="positive"></a>
## The totally positive bound

Let \(\alpha\) have degree \(n\) over \(\mathbb Q\), and let \(a\ge1\) be the leading coefficient of its primitive integer minimal polynomial.
Tomar uses \(M(\alpha)=a\prod_{i=1}^n\max(1,|\alpha_i|)\), \(\Omega(\alpha)=M(\alpha)^{1/n}\) and the absolute logarithmic Weil height \(h(\alpha)=\log\Omega(\alpha)\).
Total positivity means that all conjugates are real and strictly positive. [Definitions, p. 1](../../../literature/pdf/Tom26--hexagon-v2.pdf#page=1)

Theorem 1.1 states that for each \(\epsilon>0\), the totally positive algebraic numbers with \(h(\alpha)<m_0-\epsilon\) form a finite set, where
\[
 m_0=\frac{19152077587359311629}{35184372088832000000}=0.5443347841\ldots .
\]
This includes nonintegral algebraic numbers.
The theorem also states that only finitely many such \(\alpha\) satisfy \(\Omega(\alpha)\le1.7234615\).
For the smallest limit point \(\ell_+\) of the absolute measures of totally positive algebraic **integers**, it gives \(\ell_+\ge e^{m_0}>1.7234615\). [Theorem 1.1, p. 2](../../../literature/pdf/Tom26--hexagon-v2.pdf#page=2) · [Exact rational constant, equation (3.1), p. 7](../../../literature/pdf/Tom26--hexagon-v2.pdf#page=7)

The finite exceptional set for \(m_0-\epsilon\) may depend on \(\epsilon\).
Every sequence of pairwise distinct totally positive algebraic numbers therefore satisfies \(\liminf h(\alpha)\ge m_0\).
The theorem leaves open whether the sublevel set \(h(\alpha)<m_0\) is finite.

<a id="real"></a>
## The totally real corollary and inspection scope

Corollary 1.2 gives \(h(\beta)\ge m_0/2-\epsilon\) outside a finite set of totally real algebraic numbers for each \(\epsilon>0\).
Its explicit strict bounds are \(h(\beta)>0.2721673\) and \(\Omega(\beta)>1.3128067\) outside a finite set.
For nonzero totally real \(\beta\), the square is totally positive and has height \(2h(\beta)\), and each exceptional square has at most two preimages. [Corollary 1.2 and its proof, p. 2](../../../literature/pdf/Tom26--hexagon-v2.pdf#page=2)

On 10 December 2026 UTC the inspecting agent read the definitions and statements in the [Hexagon v2 original](readme.md#edition) and checked the rendered theorem, corollary and rational constant on pp. 2 and 7.
The preprint describes a discriminant-energy term added to an auxiliary-function inequality and reports computer and Lean verification.
The inspection establishes the source statements and their applicability at that scope, without a review of the main proof or a rerun of the certificate and formal verification. [Introduction, p. 2](../../../literature/pdf/Tom26--hexagon-v2.pdf#page=2) · [Formal verification discussion, p. 9](../../../literature/pdf/Tom26--hexagon-v2.pdf#page=9)
