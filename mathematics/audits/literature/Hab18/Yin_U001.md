---
author: Yin
---

# Approximation by bounded-height points and small sums of roots of unity

<a id="hab18-u001"></a>
<a id="counting"></a>
## Counting points close to a fixed zero set

In the [arXiv edition](readme.md#edition), \(X^{\mathrm{alg}}\) is the union of the connected positive-dimensional real semialgebraic subsets of \(X\).
The neighborhood \(\mathcal N(X,r)\) uses strict distance \(<r\) in the maximum norm on \(\mathbb R^n\).
An o-minimal structure here contains the real semialgebraic sets and is closed under Boolean operations, products and projections, with its definable subsets of the line finite unions of intervals and points.
Polynomial boundedness requires each definable real function on the line to be eventually bounded above by a polynomial at \(+\infty\).
For \(q=(q_1,\ldots,q_n)\) with real algebraic coordinates, \(H(q)=\max_j H(q_j)\) uses the absolute multiplicative Weil height and the degree is \([\mathbb Q(q_1,\ldots,q_n):\mathbb Q]\). [Definitions, pp. 1–2](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=1) · [Height and definability, p. 8](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=8)

Theorem 2 applies to a closed \(X\subseteq\mathbb R^n\) definable in a polynomially bounded o-minimal structure.
For each integer \(e\ge1\) and real \(\epsilon>0\) there are \(c\ge1\) and \(0<\theta\le1\), depending on \(X,e,\epsilon\), with the following property for every \(\lambda\ge1/\theta\) and \(T\ge1\).
At most \(cT^\epsilon\) real algebraic vectors of degree \(\le e\) and height \(\le T\) belong to \(\mathcal N(X,T^{-\lambda})\setminus\mathcal N(X^{\mathrm{alg}},T^{-\theta\lambda})\).
The exception count is a count of distinct vectors, with an open neighborhood removed even when \(X^{\mathrm{alg}}\) is nonclosed. [Theorem 2, p. 2](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=2)

<a id="lojasiewicz"></a>
## Distance to zeros of a fixed definable function

For \(Z\ne\varnothing\), \(\operatorname{dist}^*(x,Z)=\min(1,\inf_{z\in Z}\lVert x-z\rVert_\infty)\), with value one for \(Z=\varnothing\). [Distance convention, p. 3](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=3)
In the same polynomially bounded setting let \(D\subseteq\mathbb R^n\) be compact and definable, let \(f:D\to\mathbb R\) be continuous and definable, and let \(Z=f^{-1}(0)\).
Theorem 8 gives \(c>0\) and rational \(\delta>0\) such that \(\operatorname{dist}^*(x,Z)\le c|f(x)|^\delta\) throughout \(D\).
The proof invokes van den Dries and Miller, reference [21], §4.14(2), for \(f\) and the truncated distance.
The constants concern a fixed function on a fixed domain, and Example 6 demonstrates failure of uniformity for a definable family of fibers. [Theorem 8 and Example 6, p. 9](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=9)

<a id="subsum"></a>
## A proper vanishing subsum on the algebraic locus

For fixed \(a_0,\ldots,a_n\in\mathbb C^\times\), put \(L(x)=a_0+\sum_{j=1}^n a_j e^{2\pi i x_j}\) and \(X=\{x\in[0,1]^n:L(x)=0\}\).
This set is compact and definable in the polynomially bounded structure \(\mathbb R_{\mathrm{an}}\), since the sines and cosines are restricted to a compact interval.
One may apply Theorem 8 on the cube to the real function \(|L|\).
For \(n\ge2\), §8 uses the following consequence of Ax's Corollary 2 at each \(x'\in X^{\mathrm{alg}}\).
There is a nonempty proper subset \(J\subsetneq\{1,\ldots,n\}\) such that \(a_0+\sum_{j\in J}a_j e^{2\pi i x'_j}=0\).
The index set may depend on \(x'\).
For a point \(q\) close to \(x'\), the modulus of this same subsum at \(q\) is at most \(2\pi\sum_{j\in J}|a_j|\lVert q-x'\rVert_\infty\) by the Lipschitz bound for the exponential on real arguments. [Application, pp. 33–34](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=33)

For a torsion coordinate \(e^{2\pi i q_j}\), take \(q_j\in[0,1)\cap\mathbb Q\).
Writing \(q_j=b_j/d_j\) in lowest terms gives \(H(q_j)=\max(|b_j|,d_j)=d_j\), including \(H(0)=1\).
Thus \(H(q)=\max_j d_j\le m\) if all coordinates are \(m\)-th roots of unity, and the rational angle vector has degree one.
A common primitive vector of composite order can have \(\max_j d_j<m=\operatorname{lcm}_j d_j\).
For prime \(p\) the maximum is \(p\) whenever at least one of the \(p\)-th roots is different from one. [Height convention, p. 1](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=1) · [Prime-order angles, p. 33](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=33)

Theorem 7 itself counts exceptional primes for each fixed \(n\), coefficient vector and \(\epsilon>0\).
It gives \(c\ge1,\lambda>0\) for which at most \(cT^\epsilon\) primes \(p\le T\) admit \(p\)-th roots with \(0<|a_0+\sum_{j=1}^na_j\zeta_j|<c^{-1}p^{-\lambda}\).
In §8 the approximation bound handles angle vectors outside the enlarged neighborhood of \(X^{\mathrm{alg}}\).
Inside that neighborhood the proper subsum at \(q\) is small, with exact vanishing known at \(x'\).
The proof applies induction to the subsum when it is nonzero at \(q\), or to the complementary subsum after rotation when it vanishes there.
The published identity was checked against the publisher's bibliographic record, and the definitions, theorem statements and these proof steps were inspected directly in the specified preprint.
The internal proof of the counting theorem and the original van den Dries–Miller and Ax results were not independently audited. [Theorem 7, p. 7](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=7) · [Proof, pp. 33–34](../../../literature/pdf/Hab18--arxiv-v1.pdf#page=33)
