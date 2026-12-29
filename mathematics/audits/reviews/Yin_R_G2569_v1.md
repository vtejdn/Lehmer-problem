---
author: Yin
---

# Independent review of parity equations on Walsh support

<a id="finding"></a>
## Full argument and distance bounds

At 2026-12-29T03:30 UTC I found the full argument of [C933 v216](../../claims/Yin_C_G0933_v216.md#statement) valid for (1)–(4), including the maximum distance assertion.
I reviewed the 8,498 bytes before assessment with SHA-256 `455BE7CB9BA98073C10FFB86D706B65F9AE07757287F5AB1846BA1B33C0983D4` as an isolated Codex agent for Sheng Yin outside proof development.
I received the fixed object and scope without development discussion or prior conclusions.
I formed and reported my initial findings from the candidate and the mathematical inputs before consulting their assessments, reviews and source evidence.

### Keeping the full norm after restriction

The power and degree assumptions match v37 and v215, and positive measure excludes torsion roots by irreducibility.
The common factor \((\zeta^i)^g\) cancels from the ratio of the two powered polynomials, giving the trace weights of v37.
Taking \(x_i=2z_i-1\) preserves the energy and multiplies each Walsh coefficient by \((-1)^{|t|}\), preserving its support and order at two.
At \(\beta=0\) the minimum in v37 is at least \(D-R(f)\) for any nonzero integer array \(f\), and \(\lambda\ge0\) by integrality.
Thus the loss in the lower bound is at most \(6\mu D+g\log2\), uniformly in \(f\) for all sufficiently large dyadic levels at fixed \(P\).

A nonzero slice \(d\) has degree at most \(R\) by restriction of Walsh monomials.
Extending it on \(A\) by the indicator of an assignment \(a\) adds at most \(h\) to its degree and adds \(\sum_{i\in A}a_i\mathbb E_b w_{bi}\) to its energy.
This last sum averages to zero over \(a\), so a fixed nonpositive choice proves (5), even when \(R+h>D\) or the remaining cube is a singleton.
For (6) one returns to the original slice.
The \(2^r\) translates of \(x^0\) are distinct since every vector of \(W\) vanishes outside \(A\).
They give equal squared values at each complementary vertex, so the resulting lower bound factors before taking the logarithm.

### Independent columns and uniform separation

The rank gives \(r\le h\), and fewer than \(r/2\) basis columns can have multiplicity greater than \(2h/r\).
With duplicate edges merged the graph is simple, with \(r/2\le l\le h\) candidates and at most \(h\) edges.
A vertex precedes all its neighbors with probability \(1/(1+\deg u)\).
Adjacent vertices cannot both do so, and Cauchy–Schwarz gives an expected size at least \(l^2/(l+2h)\ge r^2/(12h)\).
Uniqueness of the basis expansion excludes every other occurring column from the span of the resulting independent set \(I\).
Indeed a nonbasis column supported on \(I\) would give an edge inside \(I\).

For each fixed \(b\), conditioning on the signs in \(I\) leaves a uniform coset of the common kernel.
Every other occurring character is nontrivial on this kernel and has conditional mean zero.
Convexity of the exponential thus gives a lower bound of \(2^r\prod_{u\in I}\cosh Z_u(b)\) for the orbit sum, with no independence assumption on the omitted characters.
Each retained sum uses distinct labels and fixed signs.
For \(1\le j\le 2\exp(L/3)\) we have \(\log(1/(j\mu))\ge 2L/3-\log2\).
At fixed \(P\) there are finitely many such lengths, so the lower limits of the minima in v215 give one common tail with an absolute positive multiple of \(L\) after decreasing the constant.
Subtracting \(\log2\) in the bound for \(\log\cosh\) preserves this order for sufficiently large \(L\).
This proves (1) uniformly in the array and the symmetry subspace, even if they vary with the level.

### Rank and distance

Under (2) we have \(D-R\ge r_D\), so cancellation gives \(c_0Lr^2/h\le7\mu D+(2h-r+g)\log2\).
Taking \(4c_1^2\log2\le c_0\) allows absorption of \(2h\log2\) when \(h/r\le K\le c_1\sqrt L\), which also implies \(h/r\le\exp(L/3)\) for large \(L\).
The remaining estimate gives (3).
In the unrestricted case \(h\le D\) and eventually \(g<D\), giving \(r^2\ll D^2/L\) whenever (1) applies.
Outside its range \(r<D\exp(-L/3)\).

Walsh inversion turns each equation on \(S\) into one sign for the entire translated array.
The signs compose, giving the required absolute symmetry on the span, and a basis from the generators covers at most \(K\dim W_K\) coordinates.
All right sides agree with evaluation at \(t_0\), so the affine set is independent of its choice in the nonempty support.
Solving on pivot columns costs at most \(\dim W_K\) bit changes from every starting vector, including zero changes at rank zero.
The normalized maximum distance is therefore \(O((1+g/(\mu D))K/L)\), uniformly before the supremum and with the stated empty-family convention.
First taking the level limit at fixed \(P\) removes the extra term, and then \(K/L\le c_1/\sqrt L\) tends to zero as \(\mu\) decreases.
Since \(S\subseteq E_K\), the estimate for \(E_K\) gives no such upper bound for distance to \(S\).
This intermediate result leaves the simultaneous selection and the Task open.

### Source verification and limits

The pre-assessment bodies of v215 and v37 match the digests in [R2568](Yin_R_G2568_v1.md#finding) and [R1896](Yin_R_G1896_v1.md#finding).
I checked the selected decisions, the relevant arguments and the independent findings and bindings for signed separation and the full norm inequality.
I used those results at their recorded scope, including the [accepted external evidence](../literature/Ope26u/Yin_U001.md#evidence) for relative Theorem B in the proof of square-class independence.
I did not re-audit the entire earlier proof chains or replay the external formal verification.

The candidate gives a self-contained random-order proof of the Caro–Wei bound without naming it.
For attribution I checked [Gruber, arXiv:1101.1291v2, §2, p. 2, Theorems 1 and 2](https://arxiv.org/pdf/1101.1291v2#page=2).
The graph here is finite, undirected and loopless, and the sum of reciprocal closed-neighborhood sizes is precisely the bound in Theorem 2, with the average-degree consequence in Theorem 1.
The local argument supplies the proof independently of this reference.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v216.md#origin) | Distinction between parity on vertices and on Walsh indices. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v216.md#statement) | All assumptions, (1)–(4), unrestricted rank, maximum distance, empty family and order of limits. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0933_v216.md#conditional) | Uniform full norm, nonzero slice, independent assignment and orbit factorization in (5)–(6). |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0933_v216.md#columns) | Multiplicities, local proof and attribution of the Caro–Wei bound, span exclusion, conditioning, (7) and uniform separation in (1). |
| [Finding](#finding) | [Distance](../../claims/Yin_C_G0933_v216.md#distance) | Absorption, both rank ranges, sign action, pivots, supremum and limiting scope. |
| [Finding](#finding) | [Vertex test](../../claims/Yin_C_G0933_v215.md#test) | Admissibility, grid weights, Walsh convention and vertex comparison. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0933_v215.md#separation) | Uniform minima in (3) over distinct labels and all signs for each fixed length. |
| [Finding](#finding) | [Vertex decision](../../claims/Yin_C_G0933_v215.md#decision-codimension) | Selected input for signed separation and scope of the vertex result. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0933_v37.md#statement) | Full labels, power hypotheses, traces, energy and sign convention. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v37.md#transfer) | Both inequalities (1)–(2) at zero depth for all nonzero integer arrays. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0933_v37.md#degree) | Inversion, multilinear degree and divisibility at the degree deficit. |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G0933_v37.md#orders) | Nonnegative valuation, independence and admissibility of zero depth. |
| [Finding](#finding) | [Norm](../../claims/Yin_C_G0933_v37.md#norm) | Nonzero integer norm, order and energy comparison with the finite upper bound. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0933_v37.md#abundance) | Definition of the integer degree deficit used in the criterion. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0933_v37.md#criterion) | All three bounds in (9), simultaneous quantifiers and comparison with distance to the true support. |
| [Finding](#finding) | [Source limits](../../claims/Yin_C_G0933_v37.md#inputs) | Use of relative Theorem B for square-class independence. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0933_v37.md#decision-integer-walsh-arrays) | Selected norm, degree, criterion and limits. |
| [Finding](#finding) | [R2568](Yin_R_G2568_v1.md#finding) | Existing independent coverage of signed separation and vertex comparison. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | Existing independent coverage of full norm, divisibility and criterion. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded acceptance and verification limits for the input to square-class independence. |
