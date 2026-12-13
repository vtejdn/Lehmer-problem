---
author: Yin
---

# Independent review of the archimedean maximum of permutation evaluation minors

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T08:27 UTC I independently reviewed for Yin the [fixed C930 v2 candidate](../../claims/Yin_C_G0930_v2.md#statement), lines 5–231, SHA-256 `D0062D56C353E74B6F4C87CC979A5EA8E533040B7FD8292F3C30689E80F5E7D7`.
I worked outside proof development, with the fixed proof and the requested checks, without proposer discussion or a development summary.
I formed my findings from the argument and its mathematical inputs before consulting prior project findings.
In particular I checked the needed parts of [C930 v1](../../claims/Yin_C_G0930_v1.md#data), lines 1–237, SHA-256 `34B0B4143105F96E8E584E174270279BEAE606EBAEE7B996A26B29D4AF2EF6F5`, before comparing [R1696](Yin_R_G1696_v1.md#finding) on that same input.
I verified that the [v1 assessment](../../claims/Yin_C_G0930_v1.md#decision-content-on-permutations) was appended with these bytes unchanged.

**I recommend acceptance of (1) and the common rational subspace assertion at the stated scope.**
I found no unresolved mathematical premise.
The leading term per rank in (1) is \(d\log K/4\) for each fixed integer \(K\ge2\), with a separate maximum at every embedding and an average of their logarithms.
The covariance bound is uniform over embeddings, with a choice of probabilities at each.
This finding makes no adoption decision.

### Records, blocks and the row set (lines 10–37)

For degree \(d\) and log measure \(\mu\), the bound \(|a_j|\le\binom dj e^\mu\) gives finiteness under fixed ceilings on both.
Thus failure of the unrestricted gap would give strict drops of the positive minimum at unbounded degrees.
For the stipulated records the positive-measure irreducible factor must attain the minimum and have full degree by first attainment.
Eventually the two nonzero end coefficients have modulus one since \(e^\mu<2\), and a zero root would lower the degree.
Smyth applies to the resulting monic minimum since the unit differs from \(0,1\) and \(e^\mu\) is eventually below the real root greater than one of \(X^3-X-1\).
Reciprocity and exclusion of \(\pm1\) give \(d=2g\).
Transitivity gives all torsion-quotient classes the same size \(f\).
Each class product is a unit of height \(f\mu/d\), as it differs from an \(f\)-th power by torsion.
Different classes give distinct products even modulo torsion, so the degree is \(d/f\) and the total log measure remains \(\mu\).
Hence \(f=1\), and a torsion product of two roots forces them to be inverses.
This checks the record uses in [R562 v1139](Yin_R_G0562_v1139.md#finding), [v1223](Yin_R_G0562_v1223.md#finding) and [v1725](Yin_R_G0562_v1725.md#finding).
Only the [norm calculation](../../claims/Yin_C_G0345_v421.md#norm) is needed from the open v421 submission, also covered by [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) and [its review](Yin_R_G0562_v264.md#finding).

Use ceiling one for the log measure independently of the exponent bound \(M\).
Two distinct labels give independent roots since equality of positive heights forces equal absolute exponents in any power relation.
Their joint degree in a block is at most \(\min(2db,d^2)\).
The exponent in the product bound for two heights is \(2(3(3!)^2-2)=212\), giving \(b\gg d/(\log(3d))^{212}\) and \(u=g/b\ll(\log(3d))^{212}\).
I used the [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) at their reviewed scopes ([R562 v268](Yin_R_G0562_v268.md#finding) and [v269](Yin_R_G0562_v269.md#finding)).
They leave the natural alternating or symmetric action on each minimal block.
For [C345 v270](../../claims/Yin_C_G0345_v270.md#partition), the block kernel projects normally with index at most \(u!<b!/2\), so its commutator projects onto each \(A_b\).
In the subdirect decomposition any diagonal link identifies natural point stabilizers up to relabeling for \(b\ge9\).
Equality of those stabilizers in the commutator would give a block of size between two and \(u\), contrary to the size bound.
Thus the factors act independently, including for \(u=1\), as checked against [R562 v270](Yin_R_G0562_v270.md#finding).

### Angular distribution and orientations (lines 42–69)

For each monic block polynomial write \(m_B\) for its total log measure and \(\Delta_B\) for its discriminant.
Its simple roots suffice for Pritsker's estimate even if its coefficients are complex.
At smoothing radius \(1/n\) the radicand is
\[
 H_B=2m_B/n-\log|\Delta_B|/n^2+(\log n+4)/n .
\]
It bounds the nonnegative regularized energy from above.
Galois invariance permutes the integral discriminants, so their product is a nonzero rational integer.
Using \(\sum m_B=\mu\) gives \(0\le H_B\le\sum H_B\le(2\mu+a(\log n+4))/n=o(1)\) uniformly since \(n\ge b\) and \(a=O(u)\).
Only the product needs absolute value at least one.
This is the [energy step](../../claims/Yin_C_G0345_v539.md#energy) checked in [R562 v673](Yin_R_G0562_v673.md#finding).

Reciprocity puts all radii between \(e^{-\mu}\) and \(e^\mu\).
On a fixed annulus containing these radii eventually, angular upper and lower cutoffs with linear transitions near the endpoints extend by a radial cutoff supported away from zero.
These are compact Lipschitz tests of finite Dirichlet integral, with arbitrarily small difference of Haar means and modulus \(O(1/n)\) at the smoothing radius for each fixed test.
A fixed equal mesh thus gives uniform convergence for its sectors.
An arbitrary arc costs at most two further mesh sectors at the ends, giving vanishing discrepancy on subsequent refinement.

Every element of the sign kernel on pairs squares to the identity.
A lift \(h\) of a supported three-cycle has \(h^6=1\), and \(h^4\) lifts that cycle with no action outside its three pairs.
If kernel signs are constant per block, this supported lift is unique.
For the lifts of \((1\,2\,i),(1\,2\,j)\) with distinct \(i,j\), the square of their product is a kernel sign supported on at most four pairs and hence trivial.
Its sign at 1 equates the two transports from 1 to 2.
Transport to the other labels then gives two intrinsic inverse orbits per block, permuted as sets by \(G\), as in [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) and [R562 v274](Yin_R_G0562_v274.md#finding).
Thus the image of each initially chosen half already has the required distribution.

Otherwise a nonconstant kernel sign commuted with a three-cycle meeting both signs supplies a double flip.
Conjugation supplies all double flips in every block.
The edge signs of \(h^4\) multiply to one, so a double flip on the negative targets if necessary gives a pure three-cycle in any chosen orientation.
For independent fair orientations the sector fraction has expectation equal to the sector fraction in the \(2b\)-root block and variance at most \(1/(4b)\).
For \(J\) fixed sectors and tolerance \(\epsilon>0\), the probability that any fraction at a given embedding deviates from its mean by more than \(\epsilon\) is at most \(Ju/(4b\epsilon^2)=o(1)\).
One correction per block changes each fraction by at most \(1/b\) and realizes an even flip from the starting tuple.
Taking the mesh and tolerance successively gives the desired tuple separately at each embedding, with uniform error and no union bound over embeddings.
Right composition with pure permutations of the initial tuple supplies every required even rearrangement.
In the signed quadratic sum of v1 (2), a repeated pair of source letters for \(b>K^2\) cancels each pair of matrix entries by a transposition.
Testing row evaluations against arbitrary columns and averaging block by block therefore gives the full symmetric covariance on actual even rows.
Arbitrary sorting in the subsequent symmetric average requires no odd Galois lift.

### Dimension and packet estimates (lines 74–147)

On \(K\) slots the signed permutation average is the orthogonal projection onto \(\mathbb C\omega\), since \(\|\omega\|^2=K!\) and only the all-distinct words survive.
The placement projections are products on disjoint slots.
Their sum has kernel the intersection of their kernels, and interpolation of its support on the distinct eigenvalues gives \(P_l\) in the permutation algebra.
Thus \(P_l\) commutes with every permutation-invariant covariance.

I checked the word estimate and complement of v1 together.
In the greedy scan, \(L_{a+1}-L_a\) counts the groups ready for \(a\).
Updating by the minimum of the new \(L_{a+1}\) and the old \(L_a\) plus the letter indicator gives exactly the minimum over cuts on iteration.
Every decreasing group meets a counted slot since missing each prescribed interval forces the next letter past its right endpoint.
For a fixed cut the count \(X\) has law \(\operatorname{Bin}(b,1/K)\).
With \(z=s/b\), the exponential moment gives
\[
 \Pr(X<t)\le e^{zt}(1+(e^{-z}-1)/K)^b
 \le \exp\big((-zs+bz^2/2)/K\big)=e^{-s^2/(2Kb)} .
\]
There are at most \((b+1)^{K-1}\) cuts.
A good word is the unique greatest term of its alternating row up to the chosen sign.
For a bad word, deleting the counted slots of a minimizing cut removes fewer than \(t\) slots and leaves no full decreasing group.
Equal lengths of longest decreasing subsequences ending at the remaining slots give at most \(K-1\) weakly increasing classes.
The sum over distinct class rearrangements is a zero-one column with the original word least.
One alternating group avoids the deleted slots and repeats a class, so a transposition annihilates the pairing.
The two triangular constructions give exact dimension and a complementary basis, also on tensoring over blocks.

For (2), \(s'\) can be taken divisible by \(K\) in the stated interval, and \(n-s'=l-Ks'\) with \(s'\asymp n^{4/5}\).
The one-block estimate just checked allows us to select \((n-s')/K\) groups in a fraction \(1-o(1)\) of all words of length \(n\).
Each leftover letter \(a\) uses \(K-a\) larger letters before the old interval and \(a-1\) smaller letters after it, each list in decreasing order and each new slot used once.
All \(l\) slots are now packed.
Reading back an interval of length \(n\) gives at most \(l+1\) preimages, so the distinct leading words give
\[
 0\le l\log K-\log r_l\le (K-1)s'\log K+\log(l+1)+o(1).
\]

In the ideal packet the conjugate column vectors at the rotated vertices divided by \(\sqrt K\) are orthonormal by the geometric sum.
There are \(l!/(m!)^K\) equiprobable orthogonal words, each of squared norm \(K^l\) before normalization.
This gives the displayed scalar, at least one.
A common change of basis scales the alternating tensor by its determinant, so each full placement lies in the balanced space in this basis.
If \(A\ge1\) bounds both one-slot norms and derivative norms on \(|z|\le2\), telescoping bounds the row error by \(l A^l\delta\) and the outer product error by \(2l A^{2l}\delta\).
Thus \(C=2A^2\) suffices.
Commutation with \(P_l\) removes all off-diagonal blocks, allowing the lower bound \(P_l/2\) despite possible zero eigenvalues on the complement.

For (3), conditional on the last node \(z_j\), the unit alternating component on the other slots has modulus \(|\Delta_{\widehat j}|/\sqrt{K!}\) by the power determinant.
Thus the squared factor is at least \(\eta^{K(K-1)}/K!\).
It multiplies the last-slot outer product before averaging with weights \(1/(K+1)\).
The average \((K+1)^{-1}\sum_j a_K(z_j)^*a_K(z_j)\) has a uniformly positive minimum eigenvalue on the compact set of separated tuples in the closed disk, since a polynomial of degree below \(K\) vanishing on those nodes is zero.
The compressing projection commutes with the covariance, proving (3) with the product of these bounds, decreased to at most one if needed.

Choose \(m\equiv1\bmod (K+1)\).
Then \(l=Km\) is coprime to \(K+1\), and for fixed \(l\) the interval for \(s\) eventually contains a solution of \((K+1)s\equiv b\bmod l\).
It gives \(q=(b-(K+1)s)/l\ge1\), \(t=qm+s\) and \(Kt+s=b\).
Each separated arc supplies a positive fraction of the nodes, enough for the \(s=o(b)\) exceptional groups, with fixed Euclidean separation since the radii tend uniformly to one.
Removing them increases discrepancy by \(O_K(s/b)\).
For remaining discrepancy \(D\), sorted angles divided by \(2\pi\) differ from grid positions by at most \(D+1/(ql)\), using both one-sided counts at ties.
Groups of index \(j\) in the \(K\) parts start \(qm\) grid points apart, exactly a \(1/K\) turn.
Within each group the spread on the grid is at most \(1/(qK)\).
Hence \(\delta=O_K(D+1/q+\mu)\) suffices.
For fixed \(l\) this tends uniformly to zero, so successive thresholds enforce \(l C^l\delta\le1/2\) while \(l\to\infty\), with the same integers for all blocks and embeddings.

### Central eigenspaces (lines 152–182)

Averaging independently within packets gives the tensor product of the covariances, which dominates the tensor product of their positive lower bounds.
A subsequent uniform permutation is still uniform, so the block covariance dominates \(2^{-q}c^s T\).
The ranges of the conjugates of the grouped projection \(P\) span exactly \(W_b(t)\), since any \(t\) placements can be assigned \(m\) to each regular packet and one to each exceptional packet with one free slot.
Positivity gives this same range for \(T\).

For every positive eigenspace \(V\) of \(T\), centrality makes \(V\) invariant under all permutations, hence under \(P\) and each grouped placement projection.
Taking traces on this entire space gives \(\lambda\dim V=\dim(V\cap\operatorname{im}P)>0\).
Some individual placement projection must act nontrivially there because their ranges span \(\operatorname{im}P\).
Its nonzero output consists of fixed alternating lines times one nonzero tensor on the free slots.
That tensor may be entangled across the free slots.
Holding it and the exceptional lines fixed, independent permutations in the \(q\) regular packets span a copy of \(W_l(l/K)^{\otimes q}\) inside \(V\cap\operatorname{im}P\).
This needs no irreducibility or multiplicity assumption.
Thus \(\lambda\ge r_l^q/K^b\), and the negative logarithm of the resulting block lower factor is
\[
 q(l\log K-\log r_l)+(K+1)s\log K+q\log2+s\log(1/c)=o(b)
\]
since \(ql\le b\), \(q/b\le1/l\) and \(s=o(b)\).
Taking all blocks multiplies the loss in logarithms by \(u\), giving \(G_\iota(\rho_\iota)\succeq a P_W\) with \(-\log a=o(g)\).
The space \(W\) has a rational spanning set independent of all node choices.

### The fixed integral supplement and extraction (lines 187–223)

Over \(L\), \(W\) lies in the row space.
Indeed v1 (2) puts the odd operators in the even span by separation and rational elimination.
On \(K\) slots alternation supplies a nonzero Vandermonde times \(\omega\).
On \(K+1\) slots varying the last node spans the remaining factor by interpolation at \(K\) distinct nodes.
Products and placements give the required inclusion on the original representatives, independently of embedding-dependent packets.
The complementary product columns with at least one bad factor form a basis of the annihilator of \(W\).
Evaluation on this basis has kernel exactly \(W\) in the row space and rank \(k=R-r_*\).
A nonzero \(k\)-minor selects actual rows \(B\) and columns \(F\) once over \(L\).
All entries of \(E\) are integral even for negative powers because the roots are units.
The columns of \(F\) are real zero-one vectors of norm at most \(\sqrt N\), and rationality makes the annihilator calculation compatible with Hermitian orthogonality at every embedding.

For \(k>0\) put \(Z=(\iota B)(I-P_W)\).
Then \(ZF=\iota(BF)\) is invertible, giving \(k\) independent projected rows.
Stack orthonormal rows for \(W\) scaled by \(\sqrt{a/2}\) with \(\iota B/\sqrt{2k}\).
The column Gram matrix is the lower operator in line 196.
Its positive eigenvalue product is the determinant of the row Gram matrix, where projecting the last rows off the first gives
\[
 p_{\mathrm{lower}}=(a/2)^{r_*}(2k)^{-k}\det(ZZ^*).
\]
Cauchy–Binet and Cauchy–Schwarz on the \(k\)-minors give
\[
 |\det\iota(BF)|^2\le\det(ZZ^*)\det(F^*F)\le N^k\det(ZZ^*).
\]
Mixing the packet distribution and the uniform distribution on the selected rows with equal weights therefore gives a covariance that dominates this rank-\(R\) operator and has rank at most \(R\).
Their supports coincide, and factoring out the smaller positive square root there gives determinant monotonicity.
For \(k=0\) the original covariance suffices, with the empty determinant one.

Put \(\epsilon_b=u(b+1)^{K-1}\exp(-s^2/(2Kb))\).
Since \(s^2/b\ge b^{3/5}\), \(d\epsilon_b\to0\) for fixed \(K\).
Hence \(1-r_*/N\le\epsilon_b\), \(R/N\to1\), and \(k/R\le\epsilon_b/(1-\epsilon_b)\) eventually.
The **same** nonzero algebraic integer \(\det(BF)\) works throughout, so \(\mathbb E_\iota\log|\det\iota(BF)|=\log|N_{L/\mathbb Q}(\det(BF))|/[L:\mathbb Q]\ge0\).
Thus the product \(p_\iota\) of positive covariance eigenvalues satisfies
\[
 \mathbb E_\iota\log p_\iota
 \ge r_*\log(a/2)-k\log(2N\max(1,k))\ge-o(gR).
\]
Here \(\log N=g\log K\) and \(k\le N\).
This use of the norm permits small values at particular embeddings.

With \(A=\operatorname{diag}(\sqrt\rho)\,\iota E\), the coefficient of \(x^R\) in \(\det(I+xA^*A)\) is \(p_\iota\).
Expansion on column sets \(J\) and then row sets \(I\) gives
\[
 p_\iota=\sum_{|J|=R}\sum_{|I|=R}
       |\det((\iota E)[I,J])|^2\prod_{i\in I}\rho_i
 \le \binom NR\,\mathcal M_\iota^2/R!.
\]
Each distinct row set occurs \(R!\) times in the ordered expansion of \((\sum_i\rho_i)^R=1\), with nonnegative repeated-index terms.
There is just one column count.
Taking logarithms, using \(\log R!\ge R\log R-R\) by integration and \(\log\binom NR\le N\log2\), gives
\[
 R^{-1}\mathbb E_\iota\log\mathcal M_\iota
 \ge \tfrac12\big(\log R-1-(N/R)\log2\big)-o(g)
 =\tfrac12g\log K-o(g).
\]
In each conjugate tuple the sum of absolute log moduli over the representatives is exactly \(\mu\), by reciprocity.
The same sum is at most \(M\mu\) after any allowed permutation and signed powers.
Each row therefore has norm at most \(\sqrt N e^{(K-1)M\mu}\), including for arbitrarily many additional rows.
Hadamard gives the opposite bound \(\tfrac12\log N+(K-1)M\mu\) per rank, proving (1).

### Comparison, sources and limits (lines 228–231)

I also checked the direction of the finite comparison in v1.
The normalized valuation weight gives \(w_v\nu_v(I)=f_v\operatorname{ord}_v(I)/[L:\mathbb Q]\) for residue degree \(f_v\), as the ramification index cancels.
Clearing a denominator for one transposition on \(K^2+1\) slots, extending by identities and multiplying by even permutations costs \(C_K^u\) across the blocks.
The Vandermonde ratio on each exceptional packet cancels all interpolation denominators.
Thus the standard good rows have the common integral multiplier \(D\) of v1 (3).
The determinant \(\pm D^{r_*}\det(BF)\) belongs to the maximal-minor ideal by integral expansion, bounding its normalized log norm from above.
The within-packet pair probability at most \(K/(b-1)\) applied to the full block Vandermonde row bound gives
\[
 \mathbb E_\iota\log|\iota D|
 \le u\log C_K+\frac{Kub}{2(b-1)}\log b+K\mu/2
\]
for one partition, since \(\sum h(x_i)=g\mu/d=\mu/2\).
The remaining cost per rank is at most \((k/R)((K-1)M\mu+\tfrac32\log N)=o(1)\).
This verifies the \(o(d)\) comparison independently of the archimedean lower estimate.

I checked [Pritsker, arXiv:1307.5734v1, pp. 14–16](../../literature/pdf/Pri11.pdf#page=15), including Theorem 4.2 (4.16) and the energy bound, with the normalized measures on p. 2, and [Smyth, p. 169](../../literature/pdf/Smy71.pdf#page=1).
I accept the stated inputs at the application scope above.
I used the recorded source examinations for the height, place and group inputs without re-auditing the underlying external proofs or classification.
I found no missing substantive source premise.
For the classical calculations left implicit or named without locators, the following checked identifications apply.

* [DLMF 3.3.1–3.3.2](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) applies to distinct eigenvalues for the support polynomial and to \(K\) distinct nodes for degree at most \(K-1\).
* Knill, Kni14, arXiv:1306.0062v3, [p. 1, (1)](Yin_R_G1645_v1.md#source-completeness-and-prior-evidence) and [p. 16, Corollary 8](Yin_R_G1620_v1.md#source-completeness-and-evidence-used), gives the minor expansions with ordinary transpose.
  Use \(Z^t,F\) for \(ZF\) and \(\bar A,A\) for the Gram polynomial.
* Nayak, Nay18, arXiv:1704.05421v2, [§1, Theorem 1.1, pp. 1–2](Yin_R_G1622_v1.md#dependency-checks-and-source-attribution), applies to \(F^*F\) and the row Gram matrices of nonsingular minors.
  Singular minors give zero directly.

No estimate here selects a fixed large minor across embeddings, gives arithmetic divisibility from the probabilities, or bounds the full spectrum below outside \(W\).
The argument gives no uniformity for growing \(K\), arbitrary observation maps or quotients by an earlier space.
It neither produces nor excludes the assumed sequences, so the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) of [Yin's individual Task](../../tasks/Yin_T_G0001_v1.md#contract) remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v2 statement](../../claims/Yin_C_G0930_v2.md#statement) | All hypotheses, fixed width, (1), common rational subspace and quantifiers. |
| [Finding](#finding) | [Maximum](../../claims/Yin_C_G0930_v2.md#maximum) | Actual rank, separate maxima, uncentered covariance and embedding average. |
| [Finding](#finding) | [Distribution](../../claims/Yin_C_G0930_v2.md#distribution) | Discriminants, tests, uniform discrepancy, both orientations and actual even rows. |
| [Finding](#finding) | [Balanced subspace](../../claims/Yin_C_G0930_v2.md#balanced) | Projection algebra, word extension, preimage loss and (2). |
| [Finding](#finding) | [Packet covariances](../../claims/Yin_C_G0930_v2.md#covariance) | Ideal normalization, stability, commuting compressions and every factor in (3). |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0930_v2.md#grouping) | Integer feasibility, separated groups, sorted grid approximation and simultaneous thresholds. |
| [Finding](#finding) | [Central eigenspaces](../../claims/Yin_C_G0930_v2.md#central) | Range, trace on each eigenspace, fixed free tensor, dimension and uniform product loss. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0930_v2.md#completion) | Fixed supplement, rank and Gram determinant, zero deficit, field norm, weighted minors, factorial and upper bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0930_v2.md#limits) | Linear versus sublinear estimates, separate choices and limits for the original problem. |
| [Finding](#finding) | [C930 v1 statement](../../claims/Yin_C_G0930_v1.md#statement) | Rank and common-divisor estimate (1) only for the comparison. |
| [Finding](#finding) | [C930 v1 decision](../../claims/Yin_C_G0930_v1.md#decision-content-on-permutations) | Same mathematical input and scope of the selected v1 support for this proof. |
| [Finding](#finding) | [R1696](Yin_R_G1696_v1.md#finding) | Comparison after independent checks of the v1 inputs and their source identifications. |
| [Finding](#finding) | [Data](../../claims/Yin_C_G0930_v1.md#data) | Strict records, total measure, representatives, complete orbit and all permitted extra rows. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Uniform embeddings, integral height and normalized ideal norm. |
| [Finding](#finding) | [Action](../../claims/Yin_C_G0930_v1.md#action) | Equal blocks, pure supported lifts and sign choices. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0930_v1.md#parity) | Identity (2) for quadratic forms and the fixed denominator for the comparison. |
| [Finding](#finding) | [Alternation](../../claims/Yin_C_G0930_v1.md#packets) | Both packet sizes, coefficient interpolation and integral cancellation. |
| [Finding](#finding) | [Space](../../claims/Yin_C_G0930_v1.md#space) | Rational generators, standard rows with multiplier (3) and field inclusion. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0930_v1.md#cost) | One partition for (4) and the height cost. |
| [Finding](#finding) | [Words](../../claims/Yin_C_G0930_v1.md#words) | Integral pivots, full annihilator and (5) for both lengths. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0930_v1.md#minor) | Fixed rows and columns over the field, integrality, (6) and size of the remainder. |
| [Finding](#finding) | [C901 v80](../../claims/Yin_C_G0901_v80.md#statement) | Strict minimum and first attainment only. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | Record reduction to reciprocal units. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Descent at equal measure for strict records. |
| [Finding](#finding) | [C345 v421](../../claims/Yin_C_G0345_v421.md#norm) | Degree and total measure of a unit fiber product only. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Torsion classes, inverse pairs and independence across labels. |
| [Finding](#finding) | [C345 v264 block](../../claims/Yin_C_G0345_v264.md#block) | Pair degree and exponent 212. |
| [Finding](#finding) | [C345 v268](../../claims/Yin_C_G0345_v268.md#statement) | Reviewed alternatives for the induced action on a minimal block. |
| [Finding](#finding) | [C345 v268 subdirect argument](../../claims/Yin_C_G0345_v268.md#normal) | Decomposition of the block commutator into diagonal factors. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | Reviewed exclusion of the classical alternatives at fixed measure ceiling. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Fixed measure ceiling, polylogarithmic block count and independent alternating actions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Natural actions, block kernel and absence of diagonal links. |
| [Finding](#finding) | [C345 v274 statement](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal input and the two sign alternatives. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Canonical halves, transport, double flips and pure lifts. |
| [Finding](#finding) | [C345 v539](../../claims/Yin_C_G0345_v539.md#energy) | Product of discriminants and sum of energies only. |
| [Finding](#finding) | [Pri11](../literature/Pri11/Yin_U002.md#pri11-u002) | Theorem 4.2 (4.16) on simple complex monic blocks, smoothing radius and compact Lipschitz tests. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the multiplicative threshold. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent labels and the absolute joint degree. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of algebraic integers and total log measure. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Normalized local weights in the v1 comparison only. |
