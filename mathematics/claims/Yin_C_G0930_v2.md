---
author: Yin
---

# The leading archimedean size of a permutation evaluation determinant

<a id="statement"></a>
## Maximum minors at the characteristic-zero rank

This proof draft was developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
It tests whether the archimedean cost in the [fixed-width construction](Yin_C_G0930_v1.md#data) can be reduced by taking account of the spectrum of the permutation rows.

Use exactly the sequences, \(P,d=2g,\mu,L,G,x,K,N=K^g,E,M\) of [C930 v1](Yin_C_G0930_v1.md#data), with the [pure alternating actions](Yin_C_G0930_v1.md#action) on \(u\) blocks of size \(b=g/u\).
In particular \(K\ge2\) is fixed, \(\mu\to0^+\), \(u\ll(\log(3d))^{212}\), \(M\mu=o(d)\) and the matrix contains the entire Galois orbit.
Put \(R=\operatorname{rank}_L E\).

<a id="maximum"></a>
**Definition (archimedean maximum and row covariance).**
At each complex embedding \(\iota\) put
\[
  \mathcal M_\iota=\max_{|I|=|J|=R}|\det((\iota E)[I,J])|,\qquad
  G_\iota(\rho)=(\iota E)^*\operatorname{diag}(\rho)\,\iota E,
\]
where \(\rho\) is any probability distribution on the row indices.
Here covariance means this uncentered second moment.
Write \(\mathbb E_\iota\) for the [uniform embedding average](Yin_C_G0930_v1.md#places).
The maximum is taken separately at each embedding.

**Claim.**
We have
\[
             \boxed{\quad \frac1R\mathbb E_\iota\log\mathcal M_\iota
                         =\tfrac12g\log K+o(d).\quad}                  \tag{1}
\]
In fact the covariance can be chosen at each embedding to dominate \(e^{-o(g)}\) times the orthogonal projection onto a common rational subspace of dimension \((1-o(1))N\).
The estimate of the missing dimension in [C930 v1, (5)](Yin_C_G0930_v1.md#words) will allow us to complete the determinant.
No lower bound is claimed for a prescribed minor or for every nonzero eigenvalue of the full covariance.

<a id="distribution"></a>
## Representatives available at an embedding

For a Galois-invariant partition of the \(d\) roots into \(a\) sets of \(n\) roots each, assume \(a=O(u)\) and \(n\ge b\).
The product of the polynomial discriminants of the sets is a nonzero rational integer.
As in [C345 v539](Yin_C_G0345_v539.md#energy), apply [Pri11, Theorem 4.2, (4.16), PDF pp. 15–16](../audits/literature/Pri11/Yin_U002.md#pri11-u002) to each monic complex polynomial, with distinct roots and smoothing radius \(1/n\).
The nonnegative radicands sum to at most
\[
                       (2\mu+a(\log n+4))/n=o(1).
\]
Thus every fixed compactly supported Lipschitz test with finite Dirichlet integral has uniformly vanishing discrepancy from Haar measure on the circle, since its modulus of continuity at \(1/n\) tends to zero.
All radii are in \([e^{-\mu},e^\mu]\) by reciprocity.
For any fixed finite partition into equal angular sectors the fractions in each sector therefore converge uniformly to the sector lengths divided by \(2\pi\), by bounding the indicators on the annulus above and below with such tests.
Refining fixed partitions after taking the limit gives uniform angular discrepancy tending to zero.

In the oriented case [C345 v274](Yin_C_G0345_v274.md#cycles) gives the partition into \(2u\) canonical halves.
Each block of the selected tuple at any embedding is one such half.
In the inversion case use the \(u\) sets of \(2b\) roots above the label blocks.
Choose an orientation of each pair independently with probabilities \(1/2,1/2\).
The expected fraction in a fixed sector equals its paired-block fraction and the variance is at most \(1/(4b)\).
For a fixed sector partition and positive tolerance, the union bound over the sectors and \(u\) blocks makes the failure probability tend to zero.
Correct at most one sign per block to attain even parity relative to the starting tuple, changing each fraction by at most \(1/b\).
Choosing successively finer partitions and smaller tolerances sufficiently slowly gives a tuple with angular discrepancy \(o(1)\) in every block.
The even flips make it available in the actual Galois orbit.

At each embedding we can therefore use a tuple \(y\) with the stated discrepancy and every pure even position permutation within its blocks.
In the inversion case the pure lifts work for any chosen orientation.
In the oriented case the lifts preserve the selected halves.
Equivalently, one can compose the position permutations on the right before applying the automorphism specifying the tuple.
By [C930 v1, (2)](Yin_C_G0930_v1.md#parity) the uniform covariance of the even permutations equals that of all permutations of a block for \(b>K^2\), by testing quadratic forms.
The latter equality of averages requires no assertion about odd permutations being Galois automorphisms.

<a id="balanced"></a>
## The subspace spanned by products of alternating tensors

Use the [alternating tensors and subspaces](Yin_C_G0930_v1.md#space) with their ordinary complex Euclidean inner products.
Let \(P_l\) be the orthogonal projection onto \(W_l(l/K)\) for \(l\) divisible by \(K\) and put \(r_l=\operatorname{rank}P_l\).
For a fixed placement of the disjoint \(K\)-tuples, the tensor product of the projections onto the alternating lines is in the complex linear span of the position permutations.
Indeed each factor is the signed average of the permutations on its slots.
The sum of these positive operators over placements has range \(W_l(l/K)\), since its kernel is the intersection of their kernels.
Its support projection \(P_l\) is a polynomial in that sum, by interpolation on the finite spectrum.
In particular \(P_l\) is in the permutation algebra and commutes with every permutation-invariant covariance.

We need
\[
                         \log r_l=l\log K-o(l).                        \tag{2}
\]
For \(l\) large take \(s'\) a multiple of \(K\) in \([l^{4/5},(3/2)l^{4/5}]\) and \(n=l-(K-1)s'\).
Then \(n-s'\) is divisible by \(K\) and \(s'\asymp n^{4/5}\).
By [the word count](Yin_C_G0930_v1.md#words) a fraction \(1-o(1)\) of the \(K^n\) words have \((n-s')/K\) disjoint decreasing groups.
For each remaining letter \(a\), insert the larger letters \(K,\ldots,a+1\) before the entire old word and the smaller letters \(a-1,\ldots,1\) after it.
Use distinct inserted positions for each such letter, retaining the original word as a single interval.
This completes the packing on \(l\) positions.
Each output permits at most \(l+1\) possible old intervals of the given length.
The integral leading terms of the completely packed words give \(r_l\ge(1-o(1))K^n/(l+1)\), proving (2).

<a id="covariance"></a>
## Covariances of short groups of nodes

For \(l=Km\), use an ideal list of \(m\) copies of each vertex of a rotated regular \(K\)-gon on the unit circle.
The vectors \(a_K(z)/\sqrt K\) at the \(K\) vertices form an orthonormal basis by summing geometric series.
Thus the covariance averaged over all \(l!\) position permutations equals
\[
                 \frac{K^l}{l!/(m!)^K}\,P_{\rm bal},
\]
where \(P_{\rm bal}\) projects onto words with each of these basis vectors appearing \(m\) times, using the adjoint vectors for the column space.
The alternating line in \(K\) slots is independent of the orthonormal basis, since a basis change acts on it by its determinant.
Consequently \(P_{\rm bal}\) dominates \(P_l\).
The scalar in the display is at least one.

If every node differs from its assigned vertex by at most \(\delta\le1\), the covariance changes in operator norm by at most \(l C^l\delta\) for a constant \(C\) depending only on \(K\).
Indeed the one-slot rows have bounded norm and bounded derivative on \(|z|\le2\).
Telescope their tensor products and then the two factors of the outer product, and average.
When \(l C^l\delta\le1/2\), the permuted covariance dominates \(\tfrac12P_l\).
For this last step the covariance commutes with \(P_l\), so positivity on the orthogonal complement suffices.

On \(K+1\) slots take nodes in the same disk separated pairwise by at least a fixed \(\eta>0\).
The covariance averaged over their permutations dominates
\[
                           c(K,\eta)(P_K\otimes I_K)                   \tag{3}
\]
with \(c(K,\eta)>0\).
To see this compress by the projection onto the alternating line in the first \(K\) slots.
The projection commutes with the covariance.
Conditioning on the last node \(z_j\), its compression is \(P_K\) tensored with \(a_K(z_j)^*a_K(z_j)\) times the squared Vandermonde of the other nodes in absolute value divided by \(K!\).
The Vandermonde factors have a uniform positive lower bound.
The average of the last-slot outer products is positive definite by interpolation at \(K\) distinct nodes, with a uniform lower bound by compactness.

<a id="grouping"></a>
## Making both constructions in the same block

Choose \(l=Km\) with \(\gcd(l,K+1)=1\), tending to infinity sufficiently slowly.
For each such fixed \(l\) and sufficiently large \(b\), choose \(s\in[b^{4/5},2b^{4/5}]\) such that
\[
                 b=ql+(K+1)s,\qquad t=qm+s,\qquad b=Kt+s.
\]
There are arbitrarily large allowable \(l\), for example with \(m\equiv1\bmod K+1\).
The congruence for \(s\) is solvable in this interval for all sufficiently large \(b\).

In each block first form \(s\) groups of size \(K+1\), choosing one node per group in each of \(K+1\) fixed disjoint arcs with positive separation.
Uniform angular distribution supplies enough nodes, and \(s=o(b)\).
The remaining \(ql\) nodes still have angular discrepancy \(o(1)\).
Sort them by angle, divide them into \(K\) consecutive parts of \(qm\) nodes and each part into \(q\) consecutive groups of \(m\).
Combine the groups of the same index from the \(K\) parts.
Indeed the ordered angles differ from the uniform grid by \(o(1)\) uniformly, and \(m/(ql)=1/(qK)\) tends to zero for fixed \(l\).
With the radial bound these are the approximations needed for the regular packets.
All errors tend to zero uniformly in the block and embedding for fixed \(l\).
Choose thresholds successively for the allowed \(l\)'s so that the required approximation \(l C^l\delta\le1/2\), the congruence and \(q\ge1\) all hold.
This supplies a common \(l,s,t\) for every block and embedding with \(l\to\infty\).

<a id="central"></a>
## Lower bounds on the central eigenspaces

Let \(P=P_l^{\otimes q}\otimes(P_K\otimes I_K)^{\otimes s}\) in the arranged positions of one block.
In this section \(P\) denotes the projection only.
Averaging the packet covariances first and then all position permutations shows that the block covariance dominates
\[
  2^{-q}c(K,\eta)^s T,\qquad
  T=\frac1{b!}\sum_{\pi\in S_b} U_\pi P U_\pi^* .
\]
Indeed the covariance for independent packet permutations is the tensor product of the packet covariances, and tensoring positive lower bounds preserves their order.
Composing a uniform permutation with the packet permutations still gives the uniform distribution.
The range of \(T\) is \(W_b(t)\) by the description of \(P_l\) as the span of full alternating placements.
The operator \(T\) commutes with all \(U_\pi\) and is in their linear span.

Let \(V\) be an eigenspace of \(T\) with eigenvalue \(\lambda>0\).
It is invariant under every permutation and hence under every operator in the permutation algebra.
In particular the restrictions of \(P\) and of the individual placement projections to \(V\) are orthogonal projections.
Conjugacy within \(V\) gives
\[
                 \lambda\dim V=\operatorname{tr}(P|_V).
\]
There must be an individual placement within the grouped slots whose projection is nonzero on \(V\).
Otherwise \(V\) would be orthogonal to the span defining the range of \(P\), contradicting the trace equality.
Its projection of a suitable vector in \(V\) has the form of \(t\) fixed alternating lines tensored with a nonzero vector on the \(s\) free slots, in that placement.
Permuting independently within the \(q\) groups of length \(l\) spans a subspace of dimension \(r_l^q\) in \(V\cap\operatorname{im}P\).
The free-slot vector is held fixed and the other \(s\) alternating lines are unchanged.
It follows that
\[
                    \lambda\ge r_l^q/K^b=e^{-o(b)}
\]
by (2) and \(s=o(b)\).
The prefactor \(2^{-q}c(K,\eta)^s\) is also \(e^{-o(b)}\) since \(l\to\infty\).
Taking the product over the \(u\) blocks gives a covariance on actual rows dominating \(aP_W\), with \(0<a\le1\), \(-\log a=o(g)\), and \(P_W\) the orthogonal projection onto \(W=\bigotimes_B W_b(t)\).

<a id="completion"></a>
## Completing the rank and extracting a minor

Use the [complementary columns of C930 v1](Yin_C_G0930_v1.md#words).
Write \(r_*=\dim W\), \(k=R-r_*\).
Take the same \(k\) rows \(B\) of \(E\) and the same \(k\) complementary columns, assembled into an \(N\)-by-\(k\) matrix \(F\), at every embedding.
Choose them with \(\det(BF)\ne0\) as in [C930 v1, determinant completion](Yin_C_G0930_v1.md#minor).
The columns of \(F\) have norms at most \(\sqrt N\) and are orthogonal to the rational space \(W\).

When \(k>0\) mix the covariance above with weight \(1/2\) and the uniform distribution on the rows of \(B\) with weight \(1/2\).
The result dominates
\[
                (a/2)P_W+(2k)^{-1}(\iota B)^*\iota B .
\]
This lower operator has rank \(R\).
Indeed projecting the last \(k\) rows orthogonally off \(W\) leaves them independent by the determinant of \(BF\).
Its product of positive eigenvalues is
\[
 (a/2)^{r_*}(2k)^{-k}
        \det\big((\iota B)(I-P_W)(\iota B)^*\big)
 \ \ge\ (a/2)^{r_*}(2k)^{-k}N^{-k}|\det\iota(BF)|^2 .
\]
The equality follows by stacking a scaled orthonormal basis of \(W\) and the scaled rows of \(\iota B\), then taking the Schur complement of the first row Gram block.
For the inequality pair the projected rows with the columns of \(F\) and bound the absolute determinant by the two Euclidean volumes, using Cauchy–Binet and Cauchy–Schwarz.
For \(k=0\) use the original covariance and the lower bound \((a/2)^{r_*}\).
The mixed covariance has the same rank \(R\) as the lower operator, so on the common support its determinant is at least this bound.

By [C930 v1, (5)](Yin_C_G0930_v1.md#words), \(k/N\le u(b+1)^{K-1}\exp(-s^2/(2Kb))\).
Since \(BF\) is integral and its determinant nonzero, its average log absolute determinant is nonnegative.
The average logarithm of the product of the \(R\) positive covariance eigenvalues is therefore at least \(-o(gR)\).

On the other hand, expanding the sum of all principal minors of order \(R\) by Cauchy–Binet gives for this product the upper bound
\[
          \binom NR\mathcal M_\iota^2
             \sum_{|I|=R}\prod_{i\in I}\rho_i
          \le \binom NR\mathcal M_\iota^2/R!.
\]
Here the probabilities may vary with the embedding.
Using \(\log R!\ge R\log R-R\), \(\log\binom NR\le N\log2\) and \(R/N\to1\) gives the desired lower bound in (1).
Every row at every embedding has norm at most \(\sqrt N\exp((K-1)M\mu)\), so Hadamard gives the upper bound.

<a id="limits"></a>
## Remaining comparison

The leading archimedean maximum in (1) is linear in the original degree per rank, while the [normalized log norm of the common divisor](Yin_C_G0930_v1.md#statement) is sublinear per rank.
The probability measures in the proof are devices for finding large minors.
They confer no arithmetic divisibility on a chosen submatrix.
Neither estimate controls a different observation map or a quotient by a large old space, and the unrestricted gap remains open.

## Assessment history

### Decision embedding-wise-maximum

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:29 |
| status | proved |
| reason | The balanced-packet covariance and the lower estimate on every nonzero central eigenspace give the required common subspace. The complementary determinant has controlled cost after taking the embedding average. The minors in that average are maximized separately at each embedding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Archimedean estimate](#statement) | Entire comparison, covariance, maximum per embedding, asymptotic quantifiers and limitations. |
| argument | [Notation](#maximum) | Rows, matrices, rank and separate choices of minors. |
| argument | [Distribution](#distribution) | Both orientations, phase concentration, discriminants and averaging. |
| argument | [Balanced blocks](#balanced) | Regular packet comparison and ranks. |
| argument | [Covariance](#covariance) | Operator bounds and invariance. |
| argument | [Grouping](#grouping) | Integer parameters, order, allocation, perturbations and free coordinates. |
| argument | [Central sum](#central) | Positive eigenspaces, traces, the common subspace and all embeddings. |
| argument | [Completion](#completion) | Integral complement, probability mixture and Cauchy–Binet bound. |
| argument | [Limits](#limits) | Comparison with common divisibility only. |
| dependency | [Action](Yin_C_G0930_v1.md#action) | Fixed width setting and actual alternating lifts. |
| dependency | [Parity](Yin_C_G0930_v1.md#parity) | Equality of covariances above the size threshold. |
| dependency | [Complement](Yin_C_G0930_v1.md#words) | Integral annihilator, missing dimension and completion. |
| dependency | [Orientations](Yin_C_G0345_v274.md#cycles) | Canonical halves and even changes of sign. |
| dependency | [Energy method](Yin_C_G0345_v539.md#energy) | Smoothing the block discriminant products. |
| dependency | [Pritsker](../audits/literature/Pri11/Yin_U002.md#pri11-u002) | Theorem 4.2 (4.16) at the distinct monic lists and actual smoothing radius. |
| review | [R1697](../audits/reviews/Yin_R_G1697_v1.md#finding) | Independent whole proof, rank supplements, source comparisons and constants. |

## Current assessment

[Selected decision](#decision-embedding-wise-maximum)
