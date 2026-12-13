---
author: Yin
---

# Finite content after removing the full Galois orbit

<a id="statement"></a>
## A weighted bound for the new rank

This proof draft is a project deduction developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The [one-layer argument](Yin_C_G0930_v5.md#limits) leaves open the cost of removing many old layers.
Here a mixed determinant charges the old invariant rank once in each copy of a stratum.
An alternative bound uses small integral columns annihilating the old invariant rows.

<a id="data"></a>
**Definition (the two full orbits).**
Use the [strict records, representatives and box of C930 v1](Yin_C_G0930_v1.md#data).
Thus \(d=2g=2ub\to\infty\), the positive total log Mahler measures \(\mu\) tend to zero, \(u\ll(\log(3d))^{212}\), \(K\ge2\) is fixed, \(j=K-1\) and \(N=K^g\).
The \(g\) inverse pairs have representatives \(x_i\) and form \(u\) blocks of size \(b\).
Use the [actual block actions](Yin_C_G0930_v1.md#action) and \(b>K^2\), as holds eventually.
In the oriented case choose a canonical half of each block.
In the independent inversion case choose any initial orientations.
Let \(G\) be the Galois group of the splitting field over \(\mathbb Q\).
For a common nonzero integer power \(m\), with \(1\le |m|\le M\) and \(M\mu=o(d)\), let \(E_0,E_+\) have respectively all rows
\[
 v_K(\sigma x),\qquad v_K(\sigma(x^m))\quad(\sigma\in G),\qquad
 v_K(z)=\bigotimes_{i=1}^{g}(1,z_i,\ldots,z_i^j).
\]
The power is entrywise.
Repetitions of rows are harmless.

Use a number field \(F\) containing the roots and the required square roots, enlarged when necessary.
Put
\[
 \Lambda_0=\{z\in\mathcal O_F^N:E_0z=0\},
 \qquad
 r=\operatorname{rank}_F\binom{E_0}{E_+}-\operatorname{rank}_F E_0 .
\]
For \(r>0\) take the ideal \(I_+\) of all order-\(r\) minors on \(E_+\Lambda_0\) and its normalized log norm
\[
 \mathcal D_+=\sum_{p,v\mid p}w_v\nu_v(I_+)\log p,\qquad
 w_v=[F_v:\mathbb Q_p]/[F:\mathbb Q],\quad \nu_v(p)=1 .
\]
This is the [saturated quotient of C930 v5](Yin_C_G0930_v5.md#quotient) with the whole old matrix.
Its localization and invariance under finite extension follow by the same diagonalization for this matrix of arbitrary rank.
The [place conventions](Yin_C_G0930_v1.md#places) include separate counting of conjugate complex embeddings.
All asymptotic bounds below are along the displayed sequences, with no specified rate in \(M\mu=o(d)\).

<a id="strata"></a>
**Definition (unused widths and invariant matrices).**
Use the [complete layers](Yin_C_G0930_v5.md#layers) for the product of the supported alternating groups, including all even inversion masks in each block in the independent inversion case.
Every Galois coset of this supported subgroup gives a complete layer in each orbit, since the common power commutes with the action.
The required distinctness within layers follows from the absence of torsion quotients between distinct roots at a [strict record](Yin_C_G0904_v82.md#records).
Use the [integral basis and factorization of C930 v5, (2)–(3)](Yin_C_G0930_v5.md#factor).
For the tuple of basis indices \(w=(w_B)_B\) put \(t_B=j-h(w_B)\).
For \(\mathbf t\in\{0,\ldots,j\}^u\) put
\[
 n_{\mathbf t}=\prod_B n_{B,j-t_B},\qquad
 n_{B,h}=\#\{w_B:h(w_B)=h\}.
\]
Thus \(n_{\mathbf t}\) counts the copies of the invariant columns at these unused widths.
Let \(A_{\mathbf t},B_{\mathbf t}\) be the matrices with one invariant row \(c_{\ell,\mathbf h}\) per old and new layer respectively, where \(\mathbf h=j-\mathbf t\) coordinatewise.
Set
\[
 p_{\mathbf t}=\operatorname{rank}A_{\mathbf t},\qquad
 k_{\mathbf t}=\operatorname{rank}\binom{A_{\mathbf t}}{B_{\mathbf t}}-p_{\mathbf t}.
\]
Ranks here and below are over the number field.

**Claim.**
There are uniform bounds \(H_0=d^{1/2+o(1)}\) and \(H_+=o(d)\) such that
\[
 r=\sum_{\mathbf t}n_{\mathbf t}k_{\mathbf t},\qquad
 \mathcal D_+\le H_+r+H_0\sum_{\mathbf t:k_{\mathbf t}>0}n_{\mathbf t}p_{\mathbf t}
 \quad(r>0).                                                     \tag{1}
\]
In particular a weighted old rank at most \(r d^{1/2-\epsilon}\) for some fixed \(\epsilon>0\) gives \(\mathcal D_+/r=o(d)\).
There is no nonzero positive-order quotient determinant when \(r=0\).

One may omit from the last sum any strata where the image of the old kernel under \(B_{\mathbf t}\) is spanned over \(F\) by evaluations of integral old-kernel columns \(z\) satisfying, uniformly,
\[
                 H(z):=\mathbb E_\iota\log\max(1,\|\iota z\|_\infty)=o(d).       \tag{2}
\]
Here and below the kernel in a single stratum is that of \(A_{\mathbf t}\).
In this version \(H_+\) can increase by another \(o(d)\) term.
The [character decomposition](#characters) gives a refinement of the old rank in (1).

<a id="heights"></a>
## Heights before local elimination

In each layer and block let \(H_{\ell B,\iota}\) be the log circle maximum in [C930 v5, heights](Yin_C_G0930_v5.md#heights).
For an old layer use \(k_B=\lceil n_B/\sqrt b\rceil\) in the displayed finite confluent determinant bound there, with \(n_B=b\) or \(2b\).
After division by \(k_B\), the three terms on the right are bounded by
\[
 O(\sqrt b\log(3b)),\qquad O(\sqrt b\,m_{\ell B,\iota}),\qquad
 O(\sqrt b\log(3b)),
\]
using \(\log\binom{n_B+k_B-1}{a}\le a\log(e(n_B+k_B)/a)\) for \(a>0\).
The mean log discriminant is nonnegative, and the sum of the mean block measures is at most \(\mu\).
This use of the finite inequality allows the smoothing parameter to vary with \(b\).
Thus the old invariant row has \(H\ll_K u\sqrt b\log(3b)\).
For a powered layer use the fixed-parameter limit in the same argument with total mean at most \(M\mu\).
It gives \(H=o(d)\) uniformly for each row selected before taking embedding averages.

For the old rows one can also bound the mean logarithm of the maximum over the entire list by \(d^{1/2+o(1)}\).
At a fixed block position its possibilities are the \(2u\) canonical halves in the oriented case, or the \(u\) paired blocks with two inversion parities in the signed case.
Changes of lift of the square roots change only a common sign at fixed unused width, by the parity of the number of spin factors.
Bound the maximum of the nonnegative log bounds by their sum at each position and sum over positions.
The extra polynomial factor in \(u\) is \(d^{o(1)}\).
We will use this stronger estimate only on the old side.

<a id="presentation"></a>
**Choice of columns.**
At a fixed \(\mathbf t\) one may use redundant invariant columns.
More precisely, right multiply both matrices by a matrix of rational integers of full row rank over \(F\), using the same map for every layer and every copy \(w\) of this pattern.
This preserves both ranks and the field image of the old kernel.
An integral kernel column in the presentation maps to an integral kernel column in the original coordinates.
Hence bounding the valuations using such columns suffices, even at primes dividing a clearing integer.
We use maps for which both the log number of columns and the log of the largest absolute column sum are \(O_K(u\log(3b))\).
They preserve the preceding height bounds.
The [unimodular change of the box itself](Yin_C_G0930_v4.md#basis) need not have small archimedean norm, since all height estimates are on evaluations in the invariant coordinates.

<a id="characters"></a>
## The action on blocks and its sign characters

Let \(P\le S_u\) be the image on the blocks.
Over a transported block record the interchange of its two halves in the oriented case, or the parity of the inversions of its representatives in the signed case.
These data define an image in \(\mathbb F_2^u\rtimes S_u\), with kernel of the projection to \(P\) denoted by \(D\le\mathbb F_2^u\).
Use sign bits on the source positions, so right composition by a mask in \(D\) adds that mask.
The multiplication law follows by transporting halves or adding inversion parities under composition.
The [two actions on the actual roots](Yin_C_G0345_v274.md#cycles) ensure that every remaining within-block permutation has no effect on the invariant directions.
We make no splitting assumption on this image.

For unused width \(t\) in an oriented block homogenize the products of elementary coefficients to degree \(t\) using \(e_0=1\).
Inverting the entire half reverses the coefficient vector \((e_0,\ldots,e_b)\) and divides by the unit \(e_b\).
On its degree-\(t\) monomials separate the sums and differences of reversal partners, retaining a fixed monomial only in the positive space.
The common scalar \(e_b^{-t}\) has no effect on the line.
For a signed block use \(U=S_++S_-\), \(V=S_+-S_-\) from [C930 v4, spin evaluation](Yin_C_G0930_v4.md#evaluation).
Odd inversion fixes \(U\) and negates \(V\) with transported square roots.
Expand products in \(U,V\) and separate by the parity of the exponent of \(V\).
These choices are integral presentations as above, invertible on the original span in characteristic zero.
At \(t=0\) only the positive space occurs.
For \(t>0\) both parts of the old local row are nonzero.
In the oriented case the original and reversed coefficient vectors are nonproportional because the two root sets are disjoint, and their degree-\(t\) monomial vectors remain nonproportional.
In the signed case use nonvanishing of \(U,V\) and the monomials \(U^t,U^{t-1}V\).
These facts also hold for the powered rows.

Index the resulting groups of columns by masks \(e\) supported on the positive \(t_B\).
The action of \(d_0\in D\) on such a group multiplies it by \((-1)^{e\cdot d_0}\) up to a common nonzero row scalar.
The same sign transport applies to \(x^m\) for either sign of \(m\), using the initial tuple raised to that power.
Group together masks having the same character \(\chi\) on \(D\).
Both row spans split as direct sums of their projections onto these groups.
Indeed summing the translated row after undoing its common scalars with weights \(\chi(d_0)/|D|\) isolates the group, since any nontrivial sign character sums to zero.
This is a field argument only.

Write \(p_{\mathbf t,\chi},k_{\mathbf t,\chi}\) for the ranks defined as above on each projection.
Both the old rank and the stacked rank add over \(\chi\), so \(k_{\mathbf t}=\sum_\chi k_{\mathbf t,\chi}\).
In (1) one can replace \(p_{\mathbf t}\) by
\[
                  \sum_{\chi:k_{\mathbf t,\chi}>0}p_{\mathbf t,\chi}.          \tag{3}
\]
Indeed discard the other groups by using columns supported only in the retained groups.
The discarded columns are set to zero in the domain, and the remaining kernel image still has dimension \(k_{\mathbf t}\), since both row spans split.
In particular, each retained projected old rank is at most \(|P|\), since for fixed block permutation the masks differ by \(D\) and give a single projected direction.
This proves the sublinear conclusion if \(|P|\le d^{1/2-\epsilon}\), independently of \(|D|\).

<a id="mixed"></a>
## One mixed determinant per copy

In a layer the evaluation on the columns at \(w\) is the invariant row multiplied by the product of the block entries \(D_{\ell B}[\gamma_B,w_B]\) of [C930 v5, (3)](Yin_C_G0930_v5.md#factor).
Each tensor product of the \(D_{\ell B}\) has full column rank.
Hence one may isolate any \(w\) by field row operations within the layer.
In the original unimodular basis the common old kernel in the box is therefore the direct sum of the corresponding invariant kernels, also over each local ring by intersection with the integral columns.
Any redundant presentation or restriction to a collection of characters is applied only after this decomposition.
Applying the same isolation on the new side proves the rank identity in (1).

Fix a pattern with \(k=k_{\mathbf t}>0\), using all its columns or the retained groups in (3).
Choose \(p\) independent actual old invariant rows in these columns, where \(p\) is their rank, and \(k\) actual powered invariant rows independent modulo them.
Denote the two selected matrices by \(A,B\), respectively.
Choose one nonzero order-\((p+k)\) minor \(\Delta\) of their stack.
All choices so far are fixed before valuations.

At a finite place use integral invertible column operations and old row operations to put \(A\) in the form \((\operatorname{diag}(a_1,\ldots,a_p),0)\) over the local discrete valuation ring.
These operations preserve the full-row minor ideal of the stack by multilinearity in both directions.
Every nonzero full-row minor now uses the first \(p\) columns, so its ideal equals
\[
                  (a_1\cdots a_p)\, I_k(B|_{\ker A}).
\]
Here the kernel uses the last columns in the transformed coordinates and agrees with the full old kernel on the retained groups.
Since the \(a_i\) are integral, one can choose \(k\) local integral kernel columns on which the selected powered rows have nonzero determinant of valuation at most \(\nu_v(\Delta)\).
This remains valid for \(p=0\) with empty product one.
By the product formula for integral determinants and the row bounds above,
\[
               \sum_{p',v\mid p'} w_v\nu_v(\Delta)\log p'
                 \le p\,d^{1/2+o(1)}+k\,o(d).                            \tag{4}
\]
The term \(\tfrac12\log(p+k)\) per row from Hadamard is \(O_K(u\log(3b))\).

If (2) is available instead, choose \(k\) such columns and \(k\) actual powered rows giving an invertible evaluation before taking valuations.
At each embedding bound each entry by the row maximum times the column maximum times the presentation length.
Factoring the bounds separately from the rows and columns before applying Hadamard gives mean log determinant at most \(k\,o(d)\).
There is no maximum of the new row heights over a growing list inside this average.

<a id="assembly"></a>
## Return to the quotient of the box

For each powered layer take the local triangular operations on all its rows from [C930 v5, pivots](Yin_C_G0930_v5.md#pivots).
For each \(w\) use the chosen \(k_{\mathbf t}\) powered layers at their pivot rows at \(w\), and the chosen local kernel columns supported at \(w\).
These columns map back into the localization of \(\Lambda_0\).
As in [C930 v5, assembly](Yin_C_G0930_v5.md#assembly), the tensor triangular order makes an order-\(r\) block triangular matrix.
Each diagonal determinant is the invariant determinant just constructed times the products of the chosen block pivots.
The full determinant belongs to the localized ideal \(I_+\) by multilinearity.
In particular no independent operations across layers on a single projected character group are needed on the powered side.

Each fixed invariant determinant bound occurs \(n_{\mathbf t}\) times.
For a chosen layer and block each pivot of that exact cost occurs \(n_{\mathbf t}/n_{B,j-t_B}\) times.
Thus [C930 v5, (6)](Yin_C_G0930_v5.md#pivots) bounds their aggregate cost by
\[
       O_K\left(\sum_{\mathbf t}n_{\mathbf t}k_{\mathbf t}
                     (u\log(3b)+M\mu)\right)=o(d)r ,
\]
using \(\sum_i h_{\rm abs}(x_i^m)=|m|\mu/2\).
Together with (4) or (2) this proves (1) and its refinements.

<a id="first"></a>
## Comparing the first positive strata

Define
\[
 c_t=\log(K/(K-t)),\qquad C(\mathbf t)=\sum_B c_{t_B}.
\]
The [exact cost counts of C930 v4](Yin_C_G0930_v4.md#statement) give uniformly
\[
                n_{\mathbf t}=K^g\exp(-bC(\mathbf t))(1+o(1)).            \tag{5}
\]
Indeed the relative errors at positive basis cost \(h\) are exponentially small in \(b\) for fixed \(K\), and there are only \(u\) factors.
At basis cost \(h=0\) the count is exactly one.
There are \(K^u\) patterns, and the ranks of either invariant matrix are at most \(2^u u!\) by the block and sign description.
The logarithms of these bounds are \(o(b)\).

Suppose some pattern has positive new rank and cost \(C_*\).
For any fixed \(\eta>0\) the aggregate second term in (1) from patterns of cost at least \(C_*+\eta\) is \(o(r)\), by (5) and the lower bound on \(r\) from that one pattern.
The same reasoning allows a different cheaper positive pattern for each discarded pattern, with a common lower bound \(\eta\) on the cost difference.
No separation of arbitrary unequal sums of the \(c_t\) is presumed.

A pattern with at most \(s\) positive widths has old rank at most \((2u)^s\), by the local directions above.
If \(C_*\le s_0 c_1\) and \(s_0\log(2u)\le(1/2-\epsilon)\log d\), then \(\mathcal D_+/r=o(d)\).
Indeed discard costs at least \(C_*+c_1\) and use at most \(s_0+1\) positive widths for the others, absorbing \(2u=d^{o(1)}\).
This includes every positive witness on a bounded number of blocks.
The conclusions concern the common divisor across the saturated quotient, leaving individual minors and the unrestricted gap unresolved.

## Assessment history

### Decision weighted-old-orbit-cost

| Field | Value |
| --- | --- |
| date | 2026-12-13T10:15 |
| status | proved |
| reason | The invariant strata reduce the quotient to fixed choices of mixed minors followed by local elimination. Each old rank is charged once per active copy. The two clarifications specify nonzero determinants and basis cost zero in the senses verified by R1715. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Weighted quotient](#statement) | (1)–(5), character refinement, alternative kernel bound and stated sufficient conditions for sublinear cost. |
| argument | [Full orbits](#data) | Actual Galois action, one common power, integral kernels and prime weights. |
| argument | [Strata](#strata) | Unused widths, ranks and zero quotient case. |
| argument | [Heights](#heights) | Old and powered rows before elimination. |
| argument | [Presentation](#presentation) | Integral coordinates and permissible changes. |
| argument | [Characters](#characters) | Block signs, classes, extraction and loss at two. |
| argument | [Mixed determinants](#mixed) | Product formula after local saturation. |
| argument | [Assembly](#assembly) | Local kernel columns, simultaneous triangular determinant and aggregate cost. |
| argument | [First positive strata](#first) | Basis counts at every cost and uniform rank thresholds. |
| dependency | [Strict records](Yin_C_G0930_v1.md#data) | Definitions, power preservation and block sizes. |
| dependency | [Action](Yin_C_G0930_v1.md#action) | Independent permutations and orientations. |
| dependency | [Places](Yin_C_G0930_v1.md#places) | Local normalization and base extension. |
| dependency | [Power preservation](Yin_C_G0904_v82.md#records) | Absence of torsion quotients. |
| dependency | [Supported lifts](Yin_C_G0345_v274.md#cycles) | Within-block actions. |
| dependency | [Ranks](Yin_C_G0930_v4.md#statement) | Exact cost counts and both integral bases. |
| dependency | [Spin factors](Yin_C_G0930_v4.md#evaluation) | Choice of coherent signs and parity. |
| dependency | [Saturated quotient](Yin_C_G0930_v5.md#quotient) | Ideals and localization. |
| dependency | [Layers](Yin_C_G0930_v5.md#factor) | Invariant rows and exact decomposition. |
| dependency | [Row heights](Yin_C_G0930_v5.md#heights) | Confluent estimate and original unit costs. |
| dependency | [Block pivots](Yin_C_G0930_v5.md#pivots) | Exact-cost aggregate. |
| dependency | [Triangular assembly](Yin_C_G0930_v5.md#assembly) | Local row operations and inclusion in the quotient ideal. |
| review | [R1715](../audits/reviews/Yin_R_G1715_v1.md#finding) | Independent whole proof, prior hypotheses and exact clarifications. |

## Current assessment

[Selected decision](#decision-weighted-old-orbit-cost)
