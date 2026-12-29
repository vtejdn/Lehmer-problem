---
author: Yin
---
# Short multiples and integral representations by shifts in C986 v16

<a id="finding"></a>

## Independent review of the two criteria

On 2026-12-29T19:15 UTC I found the full argument of [C986 v16](../../claims/Yin_C_G0986_v16.md#statement) valid at its stated scope, with lengths and block sizes counted in integers.
I reviewed the working file with SHA-256 F7FD4BAE0CB4DD7760B896BFF5EB62C92018B3813BDEBBEED749D7F590CD3439 as a separate agent for Yin with no role in proof development.
I formed and reported my first findings from that file before consulting the inputs and their assessments.
I received no prior verdict or development discussion.
I then checked the cited arguments at the interfaces below and confirmed that the project results used there had been accepted in the specified versions.

### From multiples to representations

The finite rounding argument needs only the indicated polynomial hypotheses and the first \(2d-1\) entries at \(U=d^2\).
In (4) the number of possibilities for each initial output entry is at most \(K^2+1<(K+1)^2\), even with mixed signs among the samples.
The difference of two coincident outputs vanishes everywhere by continuation.
The Hankel matrix of each nonzero integral word is nonsingular, so neither half of a nonzero pair relation can vanish.
Both halves are units modulo \(P\) over the reals by their rational Bézout identities with \(P\).
This justifies elimination in either ordering, including the zero kernel modulo \(P\) for one word.

Monic reduction preserves integral solvability.
The lifts of the pair multipliers cost at most \(2d-2\) in degree.
For \(e=s-d>0\), reducing the coefficients of a Bézout combination for the residue of any \(g\) modulo \(f_0\) gives products of degree at most \(2e-1<L-d\).
The remaining multiple of \(f_0\) also lies below this cutoff, so all shifts used separately fit.
A constant quotient suffices when \(e=0\).
There are just \(L-d\) scalar basis entries per component, regardless of the number or heights of the quotients.
Rounding the lifted relation coefficients costs at most \(dK\) per coordinate from the two adjacent edges and \((L-d)C/2\) from the scalar basis.
This proves (3) without putting any entry bound on the continuations.

For (5), the at most two boundary terms in v13 remain independent of the block partition.
Its Euclidean covering estimate gives \(\epsilon=d^{-3/4+o(1)}\) as an upper bound at the specified \(W\).
Both \(N\epsilon^2\) and \(\sqrt N\epsilon\) tend to zero.
For fixed \(s\) the sampled indices \(p-j+1+s\) run without repetition as \(p\) varies and \(s<j<n_p\), including in the final partial block.
Thus each telescoping term has norm at most \(12\epsilon^2\), and the row errors contribute at most \(2\sqrt N\epsilon\).
This gives both operator norms at most two for the sampling map and its inverse, uniformly up to a single block of size \(N\).
The same distinct indices select entries of the image of \(r_\ell\) in the correction term, so the coefficient bound before splitting is \(6\cdot2\cdot2\|y\|_2/W\).

At least one word survives removal of zeros since the real representation works on the nonzero space \(V\).
The length hypotheses imply \(N/d\to\infty\), \(N=d^{1+o(1)}\) and the required bound on \(N\mu/d\) in v10.
Each doubled word satisfies the parity and size restrictions, including equality at the upper endpoint.
The prescribed prime set can be fixed before all the splits, and the determinant estimate is uniform in the sums and primes.
Each pair generates by shifts because the joint index divides both \(H(u)\) and \(H(u+v)\), which are coprime.
Halving the coefficients therefore gives a single list for all targets, with \(2\lceil N/t\rceil+8\) words at most.
For \(t=N\) this gives at most ten words.
Under condition 2 the polynomial height bound and \(s=O(D)\) with \(N\le D=d^{O(1)}\) make (3) polynomial in \(d\) at length \(O(D)\).
The same substitution at \(t=d\) gives the other stated length.

### From integral representations to multiples

For (6) the entry covering radius can be bounded by \(R=d^{3/4+o(1)}\) using (6) of v7 at index one.
The subdivision argument gives additive generation by \(S\), so the image contains all of \(\Lambda\).
The bounds in (6) hold even at \(L=B=1\) by counting the coefficients in each summand of (7) before combining them.
In the contracted lattice loop the horizontal and vertical increments have norms at most \(3R+2R\) and \(R+2R\), respectively.
Their common diagonal sum stays inside the ball since \(8R\le U\) eventually.
The local addition identities thus equate the two paths around each square, and summation leaves only the original loop since both endpoints are fixed and \(F_0=0\).
This covers all signed additive relations on \(S\).
The strict contraction by a factor less than \(5/6\) for each piece above \(3R\) proves agreement throughout the ball.
Extension followed by restriction gives \(\|T\|\le e^{\rho_N}\le2\) in the Euclidean metric eventually.
Consequently \(6\sqrt N R=o(U)\) puts \(TS\) in the ball.
Commutation on \(S\) extends by additivity, and the last relations in (7) give the inverse on every free generator, including any with zero image.

The word with numerator one has unimodular Hankel matrix, hence identifies the target with \(\mathbb Z[z]/(P)\).
Modulo \(P\), the congruences \(fC_0=0\) and \(fh=1\) force every maximal minor to vanish by the adjugate identity.
Conversely the generated ideal contains \(1-fh=Pb\) and every \(Ph_i\), as is seen by expanding the indicated columns and discarding repeated copies of \(h\).
Multiplying the first determinant by \(P\) and combining the others with the entries of \(f\) yields \(P\) itself.
Cancellation in \(\mathbb Z[z]\) gives the unit ideal for the quotients of the nonzero minors.
Expansion gives (8), and bounded \(m\) makes the degree \(O(D)\) and height polynomial in \(d\).
This finishes the equivalence for every allowed \(D\), including \(D=N\).

For (9) a nonassociate irreducible \(Q\) cannot divide every quotient.
For a selected quotient \(g\) prime to \(Q\) over the rationals, the integral resultant is nonzero, including when \(g\) is constant.
The root product for \(G=Pg\) retains the factor \(|\operatorname{lc} Q|^{\deg G}\), so the estimate uses total \(M(Q)\ge1\) even for nonmonic \(Q\).
The associate case has zero resultant, and \(Q=z\pm1\) gives both stated evaluations.

### The matrix criterion

The columns span rank \(m\) over \(\mathbb Q(z)\) since their polynomial span contains every \(Pe_i\).
At fixed degree the real kernel is obtained from the rational kernel by scalar extension because the shift matrix has integral entries in initial coordinates.
After reduction modulo \(\Delta_1\), the term \(C_2 b\) has degree below \(r+\delta_1\), with zero remainder for a constant determinant.
The adjugate adds at most \((m-1)r\) before division by \(\Delta_1\), giving the claimed strict bound for \(\deg a\).
Every shifted column in either group thus fits below \(mr+\max(t,r)\) individually, without relying on cancellations.
Rounding in a basis of at most \(mL'\) such columns gives (10) for every target, using integral generation separately for the starting representative.
Conversely (7) generates the rational kernel by clearing denominators.
With \(m\) at most a fixed power of \(\log d\), both implications preserve the stated classes of bounds for the same lists.
Neither establishes the condition for arbitrary shrinking records or a bound restricted to the first \(d\) shifts.

### Sources and limits

The ideal identity proved directly in v16 is the cyclic case of the zeroth Fitting ideal.
I checked the statement of [The Stacks Project, Lemma 15.8.2](https://stacks.math.columbia.edu/tag/07Z8) and [Lemma 15.8.4(8)](https://stacks.math.columbia.edu/tag/07ZA) for attribution, taking the finite module \(\mathbb Z[z]/(P)\) with presentation (7).
The attribution supplements the local proof and adds no premise.
The recorded JT26 convention and the Task definition supply the matching normalizations in (9).
I found no unresolved source dependency in this scope.
I used the accepted covering and prescribed-sum results at the indicated interfaces without repeating the full Gaussian and sieve proofs, auditing the original external proofs or reviewing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0986_v16.md#statement) | All sequence and polynomial hypotheses, every permitted \(D\), the three conditions, a common list of at most ten generators and uniform prime and determinant constraints. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0986_v16.md#multiples) | Finite hypotheses, (3) and (4), consecutive elimination, both quotient degree cases and independent rounding costs. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0986_v16.md#blocks) | Uniform change of block length through \(N\), (5), both endpoints, splitting and sufficiency. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0986_v16.md#relations) | All representatives in (7), the bounds (6), additive and module isomorphisms and surjectivity. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0986_v16.md#minors) | Integral ideal equality, necessity, (8) and (9) for all stated \(Q\), including the special evaluations. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0986_v16.md#matrix) | Rational and real kernels, individual degree cutoffs, (10), both directions for growing lists and the limits on length. |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_G0986_v1.md#count) | Integral continuation in both directions and the free first \(d\) entries. |
| [Finding](#finding) | [Shift](../../claims/Yin_C_G0986_v2.md#growth) | Extension norm and contraction by dropping the first entry. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0986_v7.md#setting) | Numerators, determinant formula, nonvanishing, unit numerator and estimates (2) and (3). |
| [Finding](#finding) | [Gaussian estimate](../../claims/Yin_C_G0986_v7.md#gaussian) | Isotropic instance of (4) for the full lattice used in covering. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0986_v7.md#covering) | Estimate (6) at index one, Euclidean conversion and subdivision. |
| [Finding](#finding) | [Sampling hypotheses](../../claims/Yin_C_G0986_v9.md#statement) | Length regime (1) and the numerator convention inherited by v10. |
| [Finding](#finding) | [Prime range](../../claims/Yin_C_G0986_v10.md#statement) | Prime budget, cube, determinant maximum and sequence hypotheses. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0986_v10.md#sampling) | Uniformity and degree range of (1) for the prescribed-sum argument. |
| [Finding](#finding) | [Prescribed sums](../../claims/Yin_C_G0986_v10.md#pairs) | Parity subgroup, full permitted size interval, all conditions of (2), index calculation and generation by shifts. |
| [Finding](#finding) | [Product](../../claims/Yin_C_G0986_v10.md#product) | Uniform loss in the translated maximum used for the two summands. |
| [Finding](#finding) | [Right inverse](../../claims/Yin_C_G0986_v13.md#statement) | Original \(d\) shifts, range of \(W\), common real coefficients as linear forms and list size. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0986_v13.md#boundary) | Rank, two approximations, Euclidean errors and power estimates used for the longer blocks. |
| [Finding](#finding) | [Sampling blocks](../../claims/Yin_C_G0986_v13.md#blocks) | Both distinct row selections, telescoping, inverse and coefficient bound in (2). |
| [Finding](#finding) | [Arithmetic refinement](../../claims/Yin_C_G0986_v13.md#pairs) | Removal of zero words, doubling, replacement and halving for a common list. |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_G0986_v14.md#statement) | Comparison only with the coefficient length factor in (3) for the first \(d\) shifts. |
| [Finding](#finding) | [Earlier elimination](../../claims/Yin_C_G0986_v14.md#edges) | Successive elimination modulo \(P\) and at most two incident pairs. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 convention, multiplicativity from the root product and the leading coefficient of the first polynomial. |
| [Finding](#finding) | [Mahler measure](../../tasks/Yin_T_G0002_v1.md#contract) | Total multiplicative normalization with leading coefficient and multiplicities only. |
