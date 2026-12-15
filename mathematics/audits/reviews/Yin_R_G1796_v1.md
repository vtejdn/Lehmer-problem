---
author: Yin
---

# Independent review of reduction ranks and sampled power differences on a Frobenius lattice

<a id="finding"></a>
## Whole-proof finding for C926 v26

**I support the whole [C926 v26 argument](../../claims/Yin_C_G0926_v26.md#statement) at its stated scope.**
I found no blocking mathematical defect or unresolved necessary premise in (1)–(13), the two shrinking regimes or the fixed-precision Salem example.
Counting the available carries alone loses the squared deviations in (6).
Using all signed shifts of the specified powers of either sample adds at most \(2^{-d+o(d)}\) times the diagonal mass in either shrinking regime.
The probability in (13) remains undetermined.
These conclusions leave the proposed entropy lower bound and both alternatives of the unrestricted Lehmer problem open.

I reached this finding for Yin at 2026-12-15T05:24 UTC as a separate reviewing agent with no role in proof development or repair.
Before inspection I verified the SHA-256 `54F1258DA640F7E036DD83BA7E599F1F11340317D750C443A18CEEEE3C06C2CD` of the complete working file (lines 1–460) preceding any assessment append.
I received the assignment and fixed input without collaborator dialogue, development account or defense.
I read the applicable rules, Task and allocation constraints, the candidate, mathematical dependencies and source records, and formed my first findings before consulting the prior project reviews.
I then compared the applicable findings and bindings and checked the cited survey and comparison passages against the retained editions.
The v24 and v25 bodies through lines 396 and 239 respectively match the candidate hashes in R1658 and R1659.
The review covers the specified mathematics only, with no adoption, completion decision or proof-assistant verification.

### Arithmetic and the collision law

The conjugates of \(\alpha\) occur in distinct inverse pairs, since either fixed point would force torsion.
Full degree identifies each powered list with the conjugates of its generator, giving measures \(\nu\) and \(2\nu\) and distinct irreducible characteristic polynomials.
In C911 (3) the coefficient map for squaring has entries \(c_i^2+2H_i(c)\) with integral \(H_i\).
Congruent inputs modulo \(2^j\) for \(j\ge1\) have corresponding entries with even sum, so each iteration gains a digit.
The first congruence and \(k-1\) gains give modulus \(q\), even with repeated residue roots.
Thus substitution kills the relation of \(\beta\) modulo \(qO\) and descends on the same order to all divisors.
It intertwines \(T\) with \(T^2\) also for inverse powers because \(\beta\) is a unit of \(O\).
Dividing the discrepancy in \(mO/qO\) by \(m\) gives the asserted additive map to \(O/cO\), with kernel \(H\) and all values realized by \((0,mz)\).

Independence gives \(p_0=\sum_w\Pr(W_1=w)^2\) and \(p_0R_U=\sum_z\pi_z^2\).
This gives both the conditional distribution of the common carry and the entropy identity with the stated sign.
Symmetry of the second sample gives the sum version in v25.
At \(D=h\) the variable \(W_1-h/2\) ranges over the full translate \(L-h/2\) at width \(t=\tau/\sqrt2\).
The residual squared norm in the joint exponent is \(\|h\|^2/2\), giving (3) including its normalization at zero.
Pairing opposite lattice points bounds the translate ratio below by \(e^{-\pi\|h\|^2/(4t^2)}\).
Unfolding the Gaussian in rank \(b\) gives Fourier coefficients \(t^b e^{-\pi t^2\|y\|^2}/\operatorname{vol}J\) on the dual in the span.
Their positivity gives the centered maximum, with a further factor at most one for a perpendicular shift.
This proves both widths in (4).
Polynomial lattice point growth ensures convergence, and the probability sums over cosets are nonnegative.

### Reduction, volumes and Gaussian mass

Each \(\Lambda_j\) has rank \(r\) by finite index.
Compatibility and division by two give kernel \(2\Lambda_{j-1}\), since \(V\) is rational and the same \(V\) is used at both levels.
Its indices in \(\Lambda_j\) and \(\Lambda_{j-1}\) are \(2^{\rho_j(V)}\) and \(2^r\), giving (5) without any inverse substitution.
Every first coordinate lifts on the full graph, giving \(\rho_j(U)=d\) and \(N_U=c^d\).
Within each \(L_V\)-coset equality of carries is precisely equality modulo \(H_V\).
Expanding the squares about the coset mean gives (6) exactly.
The zero difference gives \(R_V\ge1\).

The discrepancy map on \(B\) is onto at level \(l\), so the total covolume is \(l^d\).
Coprimality gives rational polynomial projections onto the two simple summands of \(S\).
The only proper nonzero invariant spaces are the axes.
The first intersection has index at least \(l^{d/2}\) by the independent even power-basis coordinates, and the second is \(lO\) of index \(l^d\).
A strict interior vertex has average slope from the origin below the mean \(\frac12\log l\), excluding both axes.
In v1 the unique maximal increase in the exterior degree counting all upward permutation positions sums the jumps with their crossing ranks.
Triangular changes to orthogonal lifts preserve this block, and integrality in the original lifts gives a nonzero integral scalar on the primitive decomposable factors.
Semistability of the graded lattices and the dual quotient bounds give the required lower bound on its norm.
Every proper cut here has positive crossing rank, so the entire range is at most \(E(S)=3\nu\), including the single-segment case.

For (7) division by \(\gamma\) gives every rank-\(i\) sublattice volume at least one.
The Gaussian width becomes \(s/\gamma\) in the span, giving the factor \(\gamma^2/(2es^2)\).
In rank one the orthogonal square has minimum spacing and area at least one, so taking the square root of its mass handles the dimension restriction.
Rank zero has mass one.

All slopes of \(L_V\) are at least \(x\).
For its initial segments strictly below \(y\), the log volume deficit is \(by-\log\operatorname{vol}J\).
The full-rank intersection in \(J\) with \(H\) has log volume at least \(by\), and the quotient injects into \(L_V/H_V\).
This proves (8), including the empty and whole initial lattices.
At each primitive projection the parallel components in a fibre form a translate, giving the product upper bound for the masses of the semistable quotients.
At width \(\sqrt2\tau\) the summand in log mass is therefore at most \(\phi(s_i)\).
The derivative \(-2z/(e^z-1)\) increases for \(z>0\) because \(1+(z-1)e^z\) starts at zero and has derivative \(ze^z\).
The chord has slope \(-\eta\) since \(y-x=\frac12\log c\) and \(\tau^2=4m\).
Monotonicity above \(y\) then yields (1) after subtracting \(\log N_V\).

Division by \(c\) gives \(H_V\cap cB=cL_V\), of index \(c^r/N_V\) in \(H_V\).
Here \(c\) is even already for \(k=2\), so the half-shift lies in \(L\) on that kernel.
Summing (3) there gives exactly the mass at width \(\sqrt2\tau/c\) on \(L_V\).
Using \(\gamma=\sqrt m\,e^{-M}\) in (7) gives the exponent \(c^2e^{-2M}/(16e)\) in (9).
For \(V=0\) all three ratios \(N_V,S_V,R_V\) equal one and the zero residue is certain.

### Conditioning and all integral shifts

For each possible centered realization \(z=w-h/2\), the normalizer of its translate is at least \(e^{-\pi\|z\|^2/t^2}\Theta_t(L)\).
Thus each atom costs at most \(1/\Theta_t(L)\le m^d/t^{2d}=2^{-d}\) since \(t^2=2m\).
The second sample differs by a fixed vector.
For the tail conditioned on \(D\in H_V\), the other sample contributes a translated mass at most \(\Theta_\tau(H_V)\le R_V\).
This cancels the ratio in the denominator of the upper bound.
Splitting the remaining weight at \(T_0\) gives \(e^{-2\pi d}\), and duality bounds \(\Theta_{2t}(L)/\Theta_t(L)\) by \(2^{2d}\) since the dual width halves.
This proves (10)–(11) with the tail averaged over the permitted differences.

The product correction in v25 vanishes modulo \(c\) because \(c\mid m\), and the factor \(c\) in the power rule kills the carry.
Thus every candidate lies in \(H\), though membership in \(V\) still restricts the difference.
Fix \(h\), a sign and a sample index.
Writing \(\ell=b+cj\) covers negative as well as positive shifts.
For each of the \(c\) choices of \(b\), each coordinate of \(S^jw\) has at most \(c\) choices over the field, including a unique choice for a zero right side.
A zero vector yields one point for all shifts.

For a nonzero vector, compare two admissible shifts using any nonzero coordinate \(z\) at the first shift.
It is integral, with absolute norm at least one.
The real Gram determinant in the power basis is \(\lvert\operatorname{disc}Q\rvert\prod_\sigma w_\sigma=1\), counting both conjugate embeddings.
The geometric mean of the \(d\) summands for the two squared norms therefore gives
\[
  2T_0^2\ge (d/\rho)\exp(2b'\lvert j-j'\rvert\nu/d).
\]
The product of all conjugate moduli is one, so either sign of the shift difference gives the same positive logarithmic sum.
The Vandermonde row estimate gives \(\rho\le d e^{(2-2/d)\nu}\).
Since \(b'\ge1\), the integer set has cardinality at most one plus the diameter bound in v26, even if it is disconnected.
For each of at most \(c^3\) combinations of residue and roots, multiply the point count by the uniform atom bound and sum over two signs and two indices.
The count includes \(h=0\), and the union permits the choices to depend on the pair.
Averaging and adding both tails proves (2).

### Shrinking measures and the relative cost

Maximal dyadic \(q\) gives \(1/(4q^2)<\mu\le1/q^2\), hence \(1/(8q)<\nu\le1/(2q)\).
At first entry the previous power has measure below \(u\), so \(u\le\nu<2u\) eventually.
In both regimes \(M\) is bounded, \(c\in[\sqrt{q/2},\sqrt q]\), \(b_m\) is bounded and \(b_q\) decays exponentially in \(c\).
Thus \(\eta<1\) eventually.
After truncation at one, the normalized log of the counting term is at most \(2b_q\), and summation with the vertex jumps costs at most \(2M b_q\).
On \(U\) the untruncated bound retains \(-(1-\eta)\log c\).
This only controls the part of (6) obtained by dropping the deviations.

For C219 v10 the parameter \(D_\alpha=d/\lvert\operatorname{disc}(\min\alpha)\rvert^{1/d}\) satisfies \(D_\alpha\le d\).
The bounded-parameter gap applies, and the large-parameter argument here uses only the full-degree branch since every positive power preserves degree.
In the notation of its overshoot proof there are no primes to clear.
With \(k'=\lceil2L/x\rceil\) and \((k')^2\) distinct primes in the stated interval, Mat96 (7) has numerator at least \(2(k')^2(k'x-L-\log(k'+(k')^2))\) and denominator \(O(e^x(k')^4)\).
The interval contains enough primes, the degree and nontorsion hypotheses hold, and \(L/(k')^2\) tends to a positive constant.
This yields the stated lower bound of order \(e^{-x}\), whence \(\log d\gg\log^2(1/\mu)\).
Consequently \(\log q,\log^+(1/\nu),\log d=o(d)\) and \(T_0^2=16md\) gives a subexponential multiplier in (2).
The tail exponent is strictly below \(-\log2\).
By (4) and (7) on \(H\), equivalently the upper side of v25 at \(N=2\), \(1\le R_V\le R_U\le e^{2db_q}\).
This justifies (12) and the negligible addition to the diagonal even compared with any fixed inverse power of \(q\).
Dividing by the off-diagonal mass would require control of \(R_V-1\), which can even vanish.

In v24 the last coordinate survives the largest maximizing projection because every omitted terminal interval has average log modulus at least the overall mean including level zero.
Deleting coordinates bounds each invariant coordinate intersection from below in slope by that mean.
The first invariant vertex and the preceding crossings thus give the least slope bound \(\log\gamma_n\).
The induced weights have the required product by the unit norm, and splitting a representative polynomial by exponent modulo \(B_n\) supplies feasible chains.
Discreteness gives minima and the retained last coordinates distinguish different sums.
Projecting one minimizing tuple per sum cannot increase the cost, giving v24 (3) by the product mass estimate.
For v24 (7), the split \(2\|(u,v)\|^2\ge J(u)/K+\|v\|^2\) leaves the second coordinate in a translate of \(qO\) of least lattice slope at least \(\log q-\nu\).
These deterministic estimates hold for every positive width.

The zero chains give \(R_V P_{V,K}\ge1\).
Reflection of the second coordinate is injective and norm preserving into the plus-sign set \(S_K\).
Using (4) pointwise and setting \(2s=\sqrt2\tau\) in v24 (7) gives the two denominators \(8eK\tau^2\) and \(8e\tau^2\) in (13).
No Shannon conditioning or change of sampling law enters.
Only in the specified growing window do we use \(n=\lceil\sqrt k\rceil\), \(2\le n\le k\), \(M_n=o(1)\), \(B_n n=q^{o(1)}\) and \(\gamma_n^2=q^{2-o(1)}\).
With \(K=q^{1-\delta}\) and \(\tau^2\asymp\sqrt q\), the arguments have exponents \(1/2+\delta-o(1)\) and \(3/2-o(1)\).
Exponential decay absorbs the prefactor with any fixed loss \(0<\epsilon<\delta<1\).
Thus \(-d^{-1}\log P_{V,K}\) bounds \(d^{-1}\log R_V\) from below with error eventually below \(q^{-A}/2\) for each fixed \(A>0\).
If the latter quantity reaches \(q^{-A}\), then \(P_{V,K}\le e^{-dq^{-A}/2}\) eventually along that subsequence.
The per-degree error gives no dimension-independent bound on the unnormalized error.
All estimates above use the prescribed metric only through normality, covolume one and the common orthogonal sum, and use no choice of \(V\) depending on the realized samples.

### Fixed precision and the extent of the obstruction

For \(N=60h+2\) the cubic has one exterior root \(\theta\) and an interior conjugate pair.
Strict Rouché comparison with \(t f^*\) for \(0<t<1\) gives \(N+2\) interior roots before taking \(t\) to one.
Continuity, the derivative \(7-N<0\) at one and positivity at \(\theta\) force a unique simple exterior root at the limit.
Anti-reciprocity supplies its inverse, and the product of moduli in each irreducible monic unit factor forces the two into the same factor.
Kronecker accounts for the remaining factors.
I checked the three eliminant identities and four nontrivial residue tests of C345 v131 by exact polynomial multiplication and division.
The three primitive substitutions exhaust the order classes, and this progression retains just orders one and five.
The quotient takes values \(1-12h\) and \(1+12h(3\pm\sqrt5)/2\) there, so division removes them with their full multiplicities.
The next numerator is negative at the previous exterior root and the root equation gives the increasing limit \(\theta\).
Transitivity would transport any coincidence of powered conjugates to a coincidence involving the unique largest modulus, which is impossible.

Here \(d=60h\), \(q=4\), \(m=c=a=2\), and \(\nu=2\log\alpha_h\) stays bounded above and away from zero.
The count in (2) is polynomial in \(d\) apart from the exponential factors.
At \(\tau^2=8\), (4) and the zero dual term give \(R_U\ge8^d/4^d=2^d\), so conditioning further on a nonzero difference costs at most the factor \(1/(1-2^{-d})\).
This example gives a small conditional fraction with abundant collisions.
It supplies neither (12) in this regime nor vanishing positive total measure.

The hypotheses use both complete powered minima, the full integral substitution and all embeddings in the norm argument.
C910 v16 concerns observations factoring through a rational affine map of rank below \(d/2\) on reciprocal perturbations.
The use of the full order here does not identify a vertex dimension with such a rank.
The estimates exclude obtaining the proposed polynomial lower bound from the truncated count or the diagonal augmented solely by these sampled powers in the stated shrinking regimes.
They do not exclude an argument using the deviations in (6), separate witnesses, correlated sums or other properties of the actual collision law.

### Source completeness and review limits

I found no missing source support at the uses checked.
I accept [LRR26 v2, Corollary 4.4 (4.6), pp. 19–20](https://arxiv.org/pdf/2610.29238v2#page=19) from the recorded primary-source checks in v9, R1606, R1658 and R1659.
Their time \(1/(4\pi r^2)\) converts the torus eigenvalues \(4\pi^2\|v\|^2\) to the required Gaussian weights and spacing \(2\pi/e\) to exponent \(1/(2er^2)\).
Weak stability applies to the lattice being summed.
I checked the applications here without a fresh inspection of that PDF or an audit of the underlying spectral theorem.
The Grayson source correction concerns finite fibres, and the crossing argument needs only primitive minima.
I used the cited source units at the indicated statement and normalization scopes, including the corrected nontorsion condition in Mat96.
I checked Smy08 (33) against the retained preprint and the determinant calculation directly.
GR13 compares absolute minima and slopes with the opposite slope sign and gives a tensor result under an isometric geometrically irreducible action.
It supplies no premise in (8) or (10).
I checked the pending entry on torsion averages in `mathematics/erratum.md`.
Its DH24b applications and S18 padding question are outside this chain.
No comparison here adopts an earlier verdict for v26 or extends an earlier review to changed mathematics.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C926 v26 statement](../../claims/Yin_C_G0926_v26.md#statement) | Full hypotheses, powered order, laws, entropy, (1)–(2), both windows, relative cost and uniformity. |
| [Finding](#finding) | [Fixed difference](../../claims/Yin_C_G0926_v26.md#difference) | Joint normalization, conditional translate, rank and both Gaussian bounds (3)–(4). |
| [Finding](#finding) | [Carries](../../claims/Yin_C_G0926_v26.md#ranks) | All ranks and indices in (5), fixed subspace and exact variance decomposition (6). |
| [Finding](#finding) | [Slope cost](../../claims/Yin_C_G0926_v26.md#slopes) | Axis indices, crossings, (7) in every rank, (8), primitive quotients and chord in (1). |
| [Finding](#finding) | [Zero residue](../../claims/Yin_C_G0926_v26.md#residue) | Kernel, image size, centered half-shifts, both sides and width in (9). |
| [Finding](#finding) | [Conditional law](../../claims/Yin_C_G0926_v26.md#posterior) | Atom at fixed difference, averaged tail, both indices and constants in (10)–(11). |
| [Finding](#finding) | [Power equations](../../claims/Yin_C_G0926_v26.md#powers) | Derivation, signs, all shift residues, field roots and zero vector. |
| [Finding](#finding) | [Orbit length](../../claims/Yin_C_G0926_v26.md#orbit) | Normal metrics, unit norm, discriminant, diameter and summation proving (2). |
| [Finding](#finding) | [Two shrinking regimes](../../claims/Yin_C_G0926_v26.md#windows) | Endpoints, weighted vertex bound, degree growth, (12), diagonal and off-diagonal limits. |
| [Finding](#finding) | [Relative lifting cost](../../claims/Yin_C_G0926_v26.md#cancellation) | Feasibility, reflection, change of width, uniform error and conditional implication in (13). |
| [Finding](#finding) | [Fixed precision](../../claims/Yin_C_G0926_v26.md#salem) | All delays, full power degree, positive measure limit, collision mass and off-diagonal fraction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v26.md#limits) | Exact excluded contributions, remaining witnesses, arithmetic scope and comparisons. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at \(p=2\) and \(v_2(a)=k-1\) on the full powered lists. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient congruence and one-digit gain for repeated residues. |
| [Finding](#finding) | [C926 v1 conventions](../../claims/Yin_C_G0926_v1.md#statement) | Normality, singular expansion, slopes and irreducible range estimate. |
| [Finding](#finding) | [Canonical filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitivity, submodularity, semistable quotient metrics and wedge bounds. |
| [Finding](#finding) | [Simultaneous crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Extremal exterior block, integrality, orthogonal lifts and positive crossing ranks. |
| [Finding](#finding) | [C926 v3 ranks](../../claims/Yin_C_G0926_v3.md#filtration) | Index argument of (2) as provenance for the extension to singular substitutions. |
| [Finding](#finding) | [Weighted statistic](../../claims/Yin_C_G0926_v3.md#instability) | Comparison with (16) and its squarefree reduction restriction only. |
| [Finding](#finding) | [Powered Salem roots](../../claims/Yin_C_G0926_v3.md#salem) | Transport of a powered coincidence to the exterior root only. |
| [Finding](#finding) | [C926 v5 Gaussian law](../../claims/Yin_C_G0926_v5.md#gaussians) | Exponential weights, translates, dual in the span and rank zero. |
| [Finding](#finding) | [Gaussian duality](../../claims/Yin_C_G0926_v5.md#duality) | Unfolded Fourier series, centered maximum with perpendicular shifts, zero frequency and dual widths. |
| [Finding](#finding) | [C589 v1](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | One-dimensional normalized Gaussian transform at inverse squared width. |
| [Finding](#finding) | [C914 v26](../../claims/Yin_C_G0914_v26.md#uniform) | Periodization and convergence only. |
| [Finding](#finding) | [C926 v8](../../claims/Yin_C_G0926_v8.md#graded) | Mass bound over primitive projection fibres, iterated on the graded pieces. |
| [Finding](#finding) | [C926 v9 substitution](../../claims/Yin_C_G0926_v9.md#substitution) | Presentation, compatibility, intertwining, possible singularity and free image coordinates. |
| [Finding](#finding) | [Weak stability](../../claims/Yin_C_G0926_v9.md#weak-stability) | Volume threshold on every nonzero sublattice in its own span. |
| [Finding](#finding) | [External Gaussian bound](../../claims/Yin_C_G0926_v9.md#external) | LRR26 v2 (4.6), all widths, normalization, scaling and depth of source inspection. |
| [Finding](#finding) | [C926 v10 coordinates](../../claims/Yin_C_G0926_v10.md#metrics) | Both members of a complex pair in the real metric convention. |
| [Finding](#finding) | [Normal rescaling](../../claims/Yin_C_G0926_v10.md#trace) | Complexification, Vandermonde volume and diagonal rescalings only. |
| [Finding](#finding) | [C926 v24 experiment](../../claims/Yin_C_G0926_v24.md#statement) | Order, common normal metric, measure and widths for the use of (7). |
| [Finding](#finding) | [Congruence chains](../../claims/Yin_C_G0926_v24.md#chains) | Admissible lengths, level zero, moduli, number of chains and expansion parameters. |
| [Finding](#finding) | [Last coordinate](../../claims/Yin_C_G0926_v24.md#projection) | Maximal projection, terminal interval and invariant vertex estimate. |
| [Finding](#finding) | [Projected mass](../../claims/Yin_C_G0926_v24.md#gaussian) | Projected rank and Gaussian scaling in (1). |
| [Finding](#finding) | [Minimum cost](../../claims/Yin_C_G0926_v24.md#cost) | Product of weights, induced metrics, polynomial splitting, attainment and (2) at zero centers. |
| [Finding](#finding) | [Distinct sums](../../claims/Yin_C_G0926_v24.md#count) | Injection into the product after projection and uncentered instance of (3). |
| [Finding](#finding) | [Single order](../../claims/Yin_C_G0926_v24.md#typical) | Only the least slope of \(O\) from normal irreducible expansion. |
| [Finding](#finding) | [Deterministic set](../../claims/Yin_C_G0926_v24.md#posterior) | Plus-sign kernel, \(S_K\), fibre bound and (7) at arbitrary \(s>0\). |
| [Finding](#finding) | [C926 v25 experiment](../../claims/Yin_C_G0926_v25.md#statement) | Full-degree assumptions and one common powered order at both precisions. |
| [Finding](#finding) | [Graph and carry](../../claims/Yin_C_G0926_v25.md#carry) | Sign convention, quotient, arbitrary lift, kernel and surjectivity. |
| [Finding](#finding) | [Product and power rule](../../claims/Yin_C_G0926_v25.md#derivation) | Equation (10) for \(c\mid m\), applied at exponent \(c\). |
| [Finding](#finding) | [Two samples](../../claims/Yin_C_G0926_v25.md#comparison) | Definition and separate upper bound for \(R_2\) with the actual width. |
| [Finding](#finding) | [Graph lattices](../../claims/Yin_C_G0926_v25.md#slopes) | Covolumes, invariant axes, slope range, primal least slope and Gaussian bound. |
| [Finding](#finding) | [Projection of sums](../../claims/Yin_C_G0926_v25.md#sum) | Upper bound by the projected mass at \(N=2\). |
| [Finding](#finding) | [Collision test](../../claims/Yin_C_G0926_v25.md#test) | Entropy identity, dyadic window, precision split and proposed lower bound only. |
| [Finding](#finding) | [C219 v10](../../claims/Yin_C_G0219_v10.md#bound) | Discriminant bound on the original minimum and its consequence for degree. |
| [Finding](#finding) | [Degree-preserving branch](../../claims/Yin_C_G0219_v10.md#overshoot) | Bounded parameters and the determinant case when all prime powers preserve degree. |
| [Finding](#finding) | [C219 v9 interval](../../claims/Yin_C_G0219_v9.md#selection) | Elementary supply of enough distinct primes, with no clearing required. |
| [Finding](#finding) | [Full-degree determinant](../../claims/Yin_C_G0219_v9.md#determinant) | Numerator and denominator at a square number of primes. |
| [Finding](#finding) | [C219 v2](../../claims/Yin_C_G0219_v2.md#gap) | Positive bound at bounded normalized discriminant. |
| [Finding](#finding) | [Prime choice](../../claims/Yin_C_G0219_v2.md#partial) | First case of (5) and the bounded-parameter prime interval only. |
| [Finding](#finding) | [C219 v1](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Single good prime, resultant, discriminant and Vandermonde inequality. |
| [Finding](#finding) | [C345 v286](../../claims/Yin_C_G0345_v286.md#statement) | Exact polynomial (1), degree, Salem property and limiting root. |
| [Finding](#finding) | [Irreducible factor](../../claims/Yin_C_G0345_v286.md#salem) | Cyclotomic removal and multiplicities at \(60h+2\). |
| [Finding](#finding) | [C345 v131](../../claims/Yin_C_G0345_v131.md#minus) | Root count, inverse pair, monotonicity and limit. |
| [Finding](#finding) | [Even delays](../../claims/Yin_C_G0345_v131.md#torsion) | Three eliminants and all possible orders and residues. |
| [Finding](#finding) | [C222 v1](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Cubic seed, discriminant and root moduli only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Rank threshold on the original reciprocal perturbation space for comparison. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | Combined rank and dependence on the supplied data. |
| [Finding](#finding) | [Observation limits](../../claims/Yin_C_G0910_v16.md#filters) | Scope of nonlinear post-processing, without using any padding claim. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Euclidean quotient, log-volume sign, lower polygon and semistability. |
| [Finding](#finding) | [Gra84 Lemma 1.15](../literature/Gra84/Yin_U001.md#finite-fibres) | Finiteness and saturation at fixed rank. |
| [Finding](#finding) | [Mat96 normalization](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Divided derivatives and multiplicities in the finite formula. |
| [Finding](#finding) | [Mat96 (7)](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | Distinct full-degree primes, determinant divisibility and total logarithmic measure. |
| [Finding](#finding) | [Mat96 domain](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Exclusion of torsion for nonvanishing. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | Prime interval at the integer part of \(4\max(1,D_\alpha)\). |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Disk zero count with multiplicity under strict boundary domination. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Kronecker criterion for the remaining monic unit-circle factors. |
| [Finding](#finding) | [Measure normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Positive total logarithmic measure for a nontorsion unit. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Mahler's discriminant inequality and local row-norm calculation. |
| [Finding](#finding) | [Smy08 p. 336](../../literature/pdf/Smy08.pdf#page=15) | Checked the v2 survey attribution and (33) for degree at least two. |
| [Finding](#finding) | [GR13 U001](../literature/GR13/Yin_U001.md#gr13-u001) | Comparison of absolute minimum, slope convention and group-action hypotheses only. |
| [Finding](#finding) | [GR13 v1](../../literature/pdf/GR13.pdf#page=2) | Theorems 1.1 and 3.3 on pp. 2 and 7, with the comparison on p. 6. |
| [Finding](#finding) | [GR13 §2.3](../../literature/pdf/GR13.pdf#page=4) | Negative normalized logarithmic determinant. |
| [Finding](#finding) | [GR13 Proposition 5.1](../../literature/pdf/GR13.pdf#page=9) | Isometries, geometric irreducibility and tensor conclusion on pp. 9–10. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total measure, primitive reduction and limits of a failed sufficient mechanism. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, unbounded degree and both alternatives, without completion review. |
| [Finding](#finding) | [S1 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC scope of S16 and arithmetic observation requirement only. |
| [Finding](#finding) | [S16 question](../../strategies/Yin_S_G0016.md#threshold) | First entry and the two proposed mechanisms as context only. |
| [Finding](#finding) | [R1659](Yin_R_G1659_v1.md#finding) | Independent v25 coverage of the graph, carry, power rule, projection and collision bound. |
| [Finding](#finding) | [R1659 source passage](Yin_R_G1659_v1.md#graph-slopes-and-the-gaussian-input) | LRR26 v2 (4.6), all ranks, Gaussian exponent and range of the source check. |
| [Finding](#finding) | [R1658](Yin_R_G1658_v1.md#finding) | Independent v24 coverage of projection, metrics, costs and the deterministic bound (7). |
| [Finding](#finding) | [R1658 source passage](Yin_R_G1658_v1.md#external-estimates-and-their-normalization) | Primal weak stability, heat normalization and rank-one extension for (4.6). |
| [Finding](#finding) | [R1606](Yin_R_G1606_v1.md#finding) | Independent v9 substitution, external estimate, spectral comparison interface and dimension. |
| [Finding](#finding) | [R1605](Yin_R_G1605_v1.md#finding) | Independent v8 projection and quotient-fibre check. |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Independent v5 normalization, periodization and centered maximum. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent v1 filtration and simultaneous jumps, subject to the source correction below. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Independent correction limited to the finite-to-one statement in Gra84. |
| [Finding](#finding) | [R1495](Yin_R_G1495_v1.md#finding) | Independent v3 rank argument, scope of (16) and full degree of Salem powers. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent C911 full-list powering congruence and degree identification. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Independent C904 v244 coefficient contraction at two. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | Independent v10 real embedding and normal metric calculation only. |
| [Finding](#finding) | [R1463](Yin_R_G1463_v1.md#finding) | Independent C219 v10 bound and full-degree determinant branch. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Independent C219 v9 interval and determinant constants. |
| [Finding](#finding) | [R1438](Yin_R_G1438_v1.md#finding) | Independent bounded-parameter and single-prime checks for C219. |
| [Finding](#finding) | [R0509](Yin_R_G0509_v1.md#current-finite-prime-finding) | Self-review of the finite single-prime determinant only. |
| [Finding](#finding) | [R0562 v286](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | Independent C345 v286 factor, degree and root limit. |
| [Finding](#finding) | [R0562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent C345 v131 negative completions and even-delay torsion classification. |
| [Finding](#finding) | [R0510](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-review of the cubic calculation only. |
| [Finding](#finding) | [R0786](Yin_R_G0786_v1.md#primitive-model-current-independent) | Independent C589 normalized transform within the complete argument. |
| [Finding](#finding) | [R1462](Yin_R_G1462_v1.md#finding) | Independent C914 periodization with the same transform. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent C910 v16 observation restrictions for comparison only. |
