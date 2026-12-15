---
author: Yin
---

# Pairing residues and the degree threshold in C917 v226

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T20:09 UTC I found the [two estimates](../../claims/Yin_C_G0917_v226.md#statement), the [conditional implication](../../claims/Yin_C_G0917_v226.md#criterion) and both [grid examples](../../claims/Yin_C_G0917_v226.md#grids), including the uniform limit after (9), supported as stated.
The degree threshold concerns the normalized sum of absolute residues.
The arithmetic upper bound (6) remains open, and the examples have zero logarithmic measure.
This finding makes no Claim or Task decision.

I reviewed for Sheng Yin as a separate Codex agent outside the proposal, development and repair of the proof.
I received the fixed input, scope and requested checks without collaborator dialogue, development notes, an author defense or a prior verdict on this candidate.
Before opening the working file I verified SHA-256 `647E01B3014D05ABF47DC89C5EFEF39B5B76BD3633134EF850D7B7D616015CEE`.
My input was all 488 lines, 28,470 bytes, before any assessment append.
I read the applicable rules and Task context, examined the candidate and the necessary arguments and source statements, and formed my first findings before reading prior project verdicts.
The candidate itself points to earlier reviews.
I then compared the relevant decisions, findings and bindings with the versions and uses below.
There was no local `mathematics/erratum.md`.

### The two estimates and the constants

The array has one free complex coordinate per unordered pair, and every chord is positive.
Thus bounded cost bounds each coordinate, so closed sublevel sets are compact.
For \(d=1\) only the zero array exists.
The signed pair in (4) has residues \(f_{xy},-f_{xy}\) in that order.
Adding the remainders recovers \(Q/P\) by the value one at infinity, including at a removable common root.
In the quadratic example the residues are \(w,-w\), and the triangle inequality gives the lower bound \(\min(2,|x-y|)|w|\), attained at \(0\) or \(w\).

In (5) reflection outside the circle replaces \(a\) by \(a/|x|^2\).
Inside or on the circle the denominator has mean logarithm zero, and \(C>1\) for \(a>0\) makes the numerator's mean logarithm \(\log C\) by the stated factorization.
Indeed \(C+1/C-2=a-(1-r^2)(1-1/C)\le a\).
The hyperbolic sine bound follows, including \(r=1\), and \(a=0\) is immediate almost everywhere.
For the mixed denominator the difference between the right and left products in the squared inequality is \(a(1/u-1/v)^2\).
Thus \(\log(1+a/(uv))\) is at most the average of \(\log(1+a/u^2)\) and \(\log(1+a/v^2)\), giving the same integral bound \(\sqrt a\).

The two simple-pole groups use the common phase \(\bar z\) on the inside and the coefficient factor \(-1/x\) outside.
The latter has modulus below one.
Splitting real and imaginary parts gives at most eight pieces of total weight at most \(\sqrt2 T\).
Each normalized transform has real part at least \(1/2\), value one at zero and mean log modulus zero by the root formula for the numerator and denominator.
Boundary poles are allowed, and the negative log part costs at most \(\log2\) per piece.
Thus the product \(J\) costs at most \(8\log2\), also for reflected arguments or an empty product.

With \(L=1+\sqrt2 T+S^2\), the constant term of the product after multiplication by \(LJ\) dominates one plus the modulus of the simple-pole sum in (4).
Its linear terms dominate the sum of the moduli of the pair terms since \(J\ge1\).
The pair factors contribute at most \(S/\sqrt L\le1\) to the mean logarithm.
Subtracting \(m(P)\) from \(H\) is legitimate even at common circle zeros since the two polynomial logarithms are integrable and the identity holds almost everywhere.
At the minimum \(L\le1+\sqrt2 B\), giving (2) also for \(P=Q\).
In (3) the two endpoints cost at most \(2\sqrt{|x-y||f_{xy}|}\) together since each nearest distance is at most the chord.
The remainder costs \(\sqrt{\sum_x\delta_x}\sqrt T\), so the last Cauchy–Schwarz step gives exactly \(4+\sum_x\delta_x\) after squaring.

### Strict records and the moving prime

At each bounded degree the coefficient bounds \(2\binom ji\) at \(M\le2\) give finiteness, and the constant two is a competitor.
Failure of the full gap therefore forces strict decreases to zero.
Below \(\log\theta<\log2\), the leading coefficient and content have modulus one, a zero root is removable and the nonzero constant coefficient has modulus less than two.
A proper factorization would give a lower-degree positive competitor by additivity.
Smyth's strict inequality applies to the monic irreducible minimizer, and inversion has no fixed point, giving even degree and constant one.
For \(K=\mathbb Q(\alpha)\) and \(L=\mathbb Q(\alpha^n)\), all extensions of an embedding of \(L\) agree on the modulus of \(\alpha\).
For \(\gamma=N_{K/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) by summing the positive logarithms over each fiber.
A proper subfield would give a lower-degree unit with \(0<m(\gamma)\le\mu\), impossible even at equality.

Thus \(P_{[p]}\) has the full \(d\) distinct conjugates of an integral unit and is irreducible.
Its logarithmic measure \(p\mu\) distinguishes it from \(P\).
Inversion, product one and even degree give exactly \(F_p=P_{[p]}\) and \(F_1=P\) in v111.
The full input retains all \(d/2\) reciprocal coordinates of C910 v16.
No denominator information has to be inferred from \(B\) or imposed on each complex weight.

At modulus one the prime count in \((t,(1+\varepsilon)t]\) has main term asymptotic to \(\varepsilon t/\log t\) for fixed \(\varepsilon>0\), with smaller error by taking \(A=2\) in Ked07.
Hence \(p_0\mu\to u\) for \(t=u/\mu\).
Every prime in the window tends to infinity along shrinking records and satisfies \((p+1)\mu\le 2p_0\mu+\mu=2u+o(1)<4u=(\log2)/16\) eventually.
This verifies the depth cap in v111 (1) without imposing \(p\mu\le2u\) on the chosen prime.

I checked the difference limit in v111 with \(j=b=R=p\), \(\mathcal Q=\mathcal L=\{p\}\), \(h=1\), \(A_0=1\) and both corrections one.
The signed exterior list pairs each negative occurrence with its positive \(p\)-th power and has unweighted depth \((p+1)\mu<(\log2)/8\).
The signed depth \((p-1)\mu>0\) leaves a pole inside the disk in the series of \(nr_n\).
For Euler exponents \(f_i\) of \(F_1\), the trace difference divided by \(pn\) is \(\sum_{l\mid n,\,p\nmid l} f_{pn/l}/l\).
Thus the integral list is \(a_i=f_{pi}\) and the quotient exponents are \(pa-D_pa\).
The pole and bounded reflected coefficients for each input force infinitely many occupied indices.

If \(m(F_p-F_1)/p\) stayed bounded on a subsequence, at the \(T\)-th occupied index \(N\) there would be at most \(2T\) occupied quotient exponents through \(N\).
The radial error after division is \(O((1+2T)^2/p)\), so reflection gives one even interpolant through \(2N\) with a common variation bound eventually for each fixed \(T\).
For \(p>2\) the omitted columns through \(2N\) use only \(i<N\) and cost \(O(p^{-1/2}\sum_{i<N}|a_i|)\) by v111 (8).
After deletion of the earlier columns the lower coefficients vanish and the multiplier in v95 (4) has constant one, leaving coefficient \(a_N\).
Its bound by a constant times one plus the earlier mass proves bounded mass by induction at each fixed rank.
Only then is the omission negligible.
The single-measure estimate v110 (2) now has one rank-independent bound and reaches \(N\) from \(2N\) once \(\log p\ge2A\) in that estimate.
Taking \(T\) above the resulting uniform mass bound and then \(p\) large contradicts integrality.

Consequently \(m(P_{[p]}-P)/p\to\infty\).
The triangle inequality adds exactly \(\log2\) to (2) as an upper allowance, while \(\log(1+\sqrt2 B)\le\log(1+B)+\tfrac12\log2\).
Choosing a minimizing prime in each nonempty finite window proves that the minimum of \(\log(1+B(P,P_{[p]}))/p\) tends to infinity along every shrinking sequence.
Even a subsequence bound depending on that sequence would contradict this limit.
Condition (6) would give an upper bound \(Cp+O(1)\) on the difference measure and hence the unrestricted gap.
Its exact negation requires, for every \(C>0\), one record on which **every** window prime and **every** array have cost strictly above \(e^{Cp}\), using attainment in (1).
That quantifier statement supplies no convergence of positive measures to zero and does not refute G0001.
For the additional obstruction the successive arcs sum to \(2\pi\) even with ties, and each radial displacement is charged twice.
The product of the moduli is one, so \(\sum_x|\log|x||=2\mu\) and each displacement is at most \(e^\mu|\log|x||\), giving the stated \(4e^\mu\mu\) allowance.

### Squaring and matching on the two grids

Squaring maps \(X_n\) two-to-one onto \(w^n=-1\), so the factors are \((z^n+1)^2\) for \(n=a,b\).
The derivative \(2nz^{2n-1}\) is nonzero at every grid node.
The grids are disjoint since the 2-adic valuations of the orders are \(2+v_2(a)\) and \(2\).
For \(Q\) the corresponding valuations are \(1+v_2(a)\) and \(1\).
Here \(v_2(a)=2,1\) for \(s=1,2\) respectively and \(\gcd(a,b)=1\).
Only the second case permits overlap, between \(X_b\) and \(z^a=-1\), with order dividing \(\gcd(4b,2a)=4\) and divisible by four.
Both \(i\) and \(-i\) occur, with zero residue.
The two pairs are reciprocal and integral, with \(m(P)=m(Q)=0\) in each case.
Neither pair has the irreducibility, positive measure and distinct powered roots required on records.

The individual factors of \(Q/P\) have a **plus** sign before \(2z^n/(z^{2n}+1)\).
The residues of these factors are \(-ix\epsilon_x/a\) and \(-iy\eta_y/b\).
At the respective poles the other factors are \(1-\epsilon_x\csc(c\theta)\) and \(1+\eta_y\csc(c\phi)\), giving both signs in (10).
A vanishing sine would put the pole on both grids.

The parity obstruction excludes ties on \(X_a\).
The shift \(-t/b\) gives \(b\phi=a\theta+\ell\pi\) and residual angle \(\lambda t\) at \(y\).
The open arcs of radius \(\pi/(2b)\) around the \(X_a\) nodes are disjoint.
The inverse shift \(t'/a\) covers \(|t'|<\lambda\pi/2\), leaving exactly \(2c\) nodes with sine modulus at least \(1/\sqrt2\).
Taking \(f_{xy}=r_x\) leaves zero at \(x\) and \(r_x+r_y\) at \(y\).
Since \(|x-y|\le|t|/b\) and \(|t|/|\sin t|\le\pi/2\), we have \(|r_x||x-y|\le(\pi/2+|t|)/(ab)\le\pi/(ab)\).
Summing the square roots over \(2a\) pairs gives \(S^2\le4\pi a/b\).
In the remainder both cosecants have the same sign factor \((-1)^\ell\), and \(\csc t-\lambda\csc(\lambda t)\) cancels the \(1/t\) terms.
Its modulus is at most two by \(|\csc t-1/t|\le\pi|t|/12\le1\) and the same estimate at \(\lambda t\).
The phase discrepancy costs at most \(\pi/(2ab)\), hence the remainder is at most \(5/a\).
Thus \(T\le10+2c(1+\sqrt2)/b<15\) and \(B\le15+4\pi\).

Since \(\gcd(c,4a)=1\), a positive fraction of \(X_a\) lies in the prescribed range \(\pi/6\le|t|\le\pi/4\) after taking \(c\)-th powers.
There the matched node is the nearest, \(\delta_x\ge1/(3b)\) and \(|r_x|\ge(\sqrt2-1)/a\).
These nodes give a squared sum in (3) bounded below by an absolute positive multiple of \(a/b>1/2\).
The sum of nearest distances is at most \(2\pi\), proving the lower estimate after optimization.

### Interpolation, the multiplier and the leading term

Reflecting interior roots preserves the circle modulus and gives constant coefficient of modulus \(M(V)\), even for roots at zero.
Interpolation there gives (11) since \(|D_E(0)|=|\xi|=1\) and \(\deg V<|E|\).
No center is a node by parity.
The two directions through \(\lfloor c/4\rfloor\) steps occupy disjoint sets within radius \(\pi/(8c)\) of the centers.
For each fixed direction and step, the rotated reference grid has derivative modulus \(2c\).
Moving each endpoint by at most \(\pi/n\) changes a chord of cyclic offset \(j\) by a relative amount at most \(\pi c/(nj)\).
The sum of absolute logarithmic errors is \(O(\log c/c)\) uniformly since there are at most two chords per offset from any one node.
This uses the chord estimate alone from C147 v72.

For \(M(V)=1\) and \(\deg V<2c\), (11) gives sample mass at least \(2c\exp(-O(\log c/c))\) per set.
The weight \(1/(\pi c h)-1/n\) is positive throughout the chosen range.
Its harmonic part contributes \((2/\pi)\log c-O(1)\) per direction and grid, since the distortion costs \(O(\log^2 c/c)\) and the subtraction costs \(O(c^2/n)\).
This proves (12) simultaneously through \(k=2c-1\).
For \(s=1\) a deletion set \(I\) gives \(M(P_I)=1\) and \(P'(\beta)=P_I(\beta)P_{X\setminus I}'(\beta)\) at each survivor, so its cost is at least \(\sigma_k\).
For \(s=2\) the proof uses the zero weights directly.

At \(2c<d\), the multiplier is \(z^{2c}-1\), with \(M=1\) and modulus \(2|\sin(c\psi)|\).
The products after taking absolute values are \(2(1-\sin(a\theta)\sin(c\theta))/a\) and \(2(1+\sin(b\phi)\sin(c\phi))/b\).
Both brackets are nonnegative, including at the common roots.
The frequencies \(n-c,n+c\) lie strictly between zero and \(2n\), so each grid contributes four.
This gives an upper bound of eight without claiming optimality at the threshold.

For fixed \(k\), the coefficient sum bound \(2^k\) and Lipschitz bound \(k2^k\) are uniform over normalized multipliers.
Dropping the sign terms and replacing the absolute cosecant by the reciprocal distance in the scaled angle cost \(O_k(1)\) in (13).
Freezing the modulus at the center costs \(O_k(1/c)\) because the angular error cancels the reciprocal singularity.
In units \(\pi/n\) the nearest displacement is \(u_\ell>0\) on both grids.
After removing one nearest term, both tails have lengths \(c+O(1)\) and differ from the harmonic sums by \(O(\sum_{j\ge1}j^{-2})\), also for a tie.
This yields the \(1/(\pi c)\) normalization and \(2\log c\) term in (14).

On each grid the regular part is \((4/\pi)\log c\int|V|\,d\nu+O_k(1)\) by the Lipschitz bound.
For the remaining part, \(u_\ell=(2s/c)|\ell-q_j|\) in its assigned cell, with \(\operatorname{dist}(q_j,\mathbb Z)\ge1/(4s)\) by oddness.
Freezing at \(\phi_j\) costs \(O_k(1)\) in total.
Each of the \(4s\) cells contributes \(2\log c+O(1)\) in the reciprocal sum, now including the nearest term.
The coefficient of \(|V(e^{i\phi_j})|\log c\) per grid is \(1/(\pi s)\).
Thus the two grids together give \(8/\pi\) times the sum of the continuous and discrete means as coefficient of \(\log c\).

After reflection and phase normalization, averaging over the \(4s\)-th roots of unity preserves constant term one and leaves a polynomial \(W(z^{4s})\) with \(\deg W\le\lfloor k/(4s)\rfloor\).
Both absolute means can only decrease, and the averaged polynomial has continuous mean modulus \(\int|W|\,d\nu\) and discrete value \(W(-1)\).
Thus the original sum of means is at least \(A_{\lfloor k/(4s)\rfloor}\).
Conversely \(W(0)=1\) implies \(M(W(z^{4s}))\ge1\), so normalization gives the reverse infimum inequality.
This proves (9) with an error uniform at fixed \(k\).
The constant term gives \(A_m\ge1\) and \(A_0=2\).
Adding \(W(-1)z\) forces vanishing at \(-1\) for \(m\ge1\) at no increase of the objective, leaving \(1+z\) at degree one with mean modulus \(4/\pi\).
The proposed higher-degree test has squared norm \(1+1/m\) by orthogonality and vanishes at \(-1\), giving \(A_m\to1\).

For \(k\to\infty\) below \(2c\), (12) gives the lower limit while \(\sigma_k\le\sigma_K\) eventually for every fixed \(K\).
Letting \(K\to\infty\) after taking the upper limit gives \(8/\pi\).
Any sequence violating uniformity admits a subsequence with \(s\) fixed and \(k\) fixed or tending to infinity.
Both cases have just been excluded.
The upper comparison in (8) follows already from \(k=0\) by monotonicity.
The fixed-degree error \(O_k(1)\) is never treated as uniform for growing \(k\).

### Source checks and extent of reuse

I accept the one-variable formula with circle zeros in Den09, the strict reciprocal threshold in Smy71 and the modulus-one prime estimate in Ked07 at the recorded statement and application scopes.
The normalized-height issue in Den09 and the constant-function endpoint in the Smy71 inspection do not enter these uses.
Nat26 identifies the interpolation formula proved locally.
I found no missing source support for these steps.
I did not repeat the literature search, re-audit entire external proofs, determine priority or perform proof-assistant verification.

The proof prefixes of C917 v214 and v219 and C933 v35 reproduce the hashes in R1923, R1926 and R1890 respectively.
I used R515 at its self-reviewed scope and checked the norm argument directly.
C917 v111 through line 283 matches the growing-prime input of R1751 and R1923.
Its line 53 includes the earlier-mass qualification from R1693.
I also verified the reviewed prefixes of v24, v26 and the selected v110 against R1543, R1545 and R1693.
Reversing only the two locator edits at v95 lines 84 and 340 in memory reproduces the R1648 digest.
The current full files for v22 and C147 v199 match the inputs identified by R1544 and R1553.
I checked the Euler recursion and the pair identity directly, without assuming byte identity with the earlier R1522 and R1473 candidates.
The table specifies the underlying results reused at their inspected interfaces.
I did not repeat their entire proofs or extend any earlier finding to the new estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v226 statement](../../claims/Yin_C_G0917_v226.md#statement) | Total logarithms, probability arclength, complex pair, full hypotheses and both conclusions (2)–(3). |
| [Finding](#finding) | [Pairing cost](../../claims/Yin_C_G0917_v226.md#cost) | Residues at common roots, antisymmetry, unordered pairs, compactness, attainment and zero array. |
| [Finding](#finding) | [Pair and remainder estimates](../../claims/Yin_C_G0917_v226.md#proof) | Equations (4)–(5), two-root minimum, reflection, eight groups, boundary integrability, product bound and weighted separation. |
| [Finding](#finding) | [Conditional implication](../../claims/Yin_C_G0917_v226.md#criterion) | Strict records, powered polynomials, choice of prime, difference estimate, minimum, subsequences, exact negation of (6), radial errors and full observation. |
| [Finding](#finding) | [Two grids](../../claims/Yin_C_G0917_v226.md#grids) | Definition of \(\sigma_k\), both cases in (7), all of (8), range of \(k\), asymptotic constants and deletion comparison. |
| [Finding](#finding) | [Optimized leading term](../../claims/Yin_C_G0917_v226.md#optimum) | Definition and values of \(A_m\), fixed-degree formula (9), uniform limit, growing degrees and threshold. |
| [Finding](#finding) | [Power and residue signs](../../claims/Yin_C_G0917_v226.md#squares) | Multiplicity two, both plus signs in (7), order valuations, coprimality, common roots, zero measures and both factors in (10). |
| [Finding](#finding) | [Transport](../../claims/Yin_C_G0917_v226.md#matching) | Disjoint pairs, inverse map, unmatched nodes, cancellation, constants in \(T,S^2\) and lower bound after minimization. |
| [Finding](#finding) | [Degree threshold](../../claims/Yin_C_G0917_v226.md#uniform) | Reflection, (11), disjoint samples, chord errors, four harmonic contributions in (12), multiplier sign and both sums at degree \(2c\). |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0917_v226.md#asymptotic) | Both terms in (13)–(14), ties, uniform errors at fixed degree, rotation average, reverse normalization, values of \(A_m\) and passage to the maximum. |
| [Finding](#finding) | [Scope and sources](../../claims/Yin_C_G0917_v226.md#scope) | Dependencies, method comparisons, zero-measure examples, open arithmetic input and limits of the search claim. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U001.md#den09-u001) | Deninger, arXiv:0905.0604v1, §1, pp. 1–2 and the recorded convention warning. |
| [Finding](#finding) | [Mahler formula](../literature/Den09/Yin_U001.md#mahler-measure) | Natural log, leading coefficient, all roots with multiplicity, integrability and circle zeros. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 MIT lecture, printed and PDF p. 3. |
| [Finding](#finding) | [Ked07 Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime count for modulus one, fixed positive relative interval and asymptotic least prime only. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2), distinct complex nodes and evaluation at zero as attribution for (11). |
| [Finding](#finding) | [C147 v199 pair height](../../claims/Yin_C_G0147_v199.md#height) | Definition and identity (1), including the scaled log maximum, without a presentation theorem. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selected height identity on integer pairs and its scope. |
| [Finding](#finding) | [C917 v214 domain](../../claims/Yin_C_G0917_v214.md#statement) | Original hypotheses for comparison with the complex pair and possible common roots. |
| [Finding](#finding) | [C917 v214 kernels](../../claims/Yin_C_G0917_v214.md#proof) | Residue orientation, splitting at the unit circle, positive real parts and log means, repeated for arbitrary remainders. |
| [Finding](#finding) | [C917 v214 selection](../../claims/Yin_C_G0917_v214.md#decision-corrected-residues) | Selected division argument and evidence for the simple-pole method only. |
| [Finding](#finding) | [C917 v219 setting](../../claims/Yin_C_G0917_v219.md#statement) | Complex height convention and coprimality requirements of the previous estimates. |
| [Finding](#finding) | [C917 v219 costs](../../claims/Yin_C_G0917_v219.md#sum) | Absolute weights, Mahler normalization, multiplier degree and deletion with full numerator. |
| [Finding](#finding) | [C917 v219 height](../../claims/Yin_C_G0917_v219.md#height) | Extension of the kernel argument to complex coefficients and circle zeros, for comparison. |
| [Finding](#finding) | [C917 v219 deletion](../../claims/Yin_C_G0917_v219.md#deletion) | Derivative factorization and multiplier inequality used at \(s=1\). |
| [Finding](#finding) | [C917 v219 implication](../../claims/Yin_C_G0917_v219.md#criterion) | Previous use of the prime contradiction and different upper-test quantifiers, for comparison only. |
| [Finding](#finding) | [C917 v219 selection](../../claims/Yin_C_G0917_v219.md#decision-weighted-deletions) | Scope of the weighted comparison, conditional test and independent evidence. |
| [Finding](#finding) | [C147 v72 chord comparison](../../claims/Yin_C_G0147_v72.md#grid) | Additive chord perturbation and logarithmic product estimate only, with the current grid errors computed separately. |
| [Finding](#finding) | [C147 v72 selection](../../claims/Yin_C_G0147_v72.md#decision-optimal-circle-interpolation) | Selected rounding argument only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree, nontorsion root and preservation of degree on records. |
| [Finding](#finding) | [C910 v16 coordinates](../../claims/Yin_C_G0910_v16.md#observations) | All \(d/2\) free rational coordinates occur in the input, without a rank assertion on the optimized scalar. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the observation comparison. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all integer competitors, attainment, strict decreases, reciprocity and all-power degree preservation. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Only the record reduction and its selected evidence. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175 and the unused constant endpoint qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, \(M(P)<\theta\) for the nonzero irreducible unit minimum and positive reciprocity. |
| [Finding](#finding) | [Smy71 application](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Removal of zero roots and exclusion of nonunit extreme coefficients. |
| [Finding](#finding) | [C231 v1 norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D for degree-lowering powers of a nontorsion unit. |
| [Finding](#finding) | [C231 v1 retained proof](../../claims/Yin_C_G0231_v1.md#argument) | Location of the selected norm argument within the complete proof. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), field degrees, embedding multiplicities, positivity and possible equality. |
| [Finding](#finding) | [C231 v1 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adopted norm proof and actual self-review relationship. |
| [Finding](#finding) | [C917 v111 limit](../../claims/Yin_C_G0917_v111.md#statement) | First divergence of (2) under (1), varying unit minima, growing prime, exponent one and trivial corrections. |
| [Finding](#finding) | [C917 v111 products](../../claims/Yin_C_G0917_v111.md#data) | First assertion of (5) with singleton sets, \(b=R=p\), \(h=1\) and full depth sum. |
| [Finding](#finding) | [C917 v111 integral list](../../claims/Yin_C_G0917_v111.md#identity) | Equation (7), difference of traces, reflection, power correspondence, signed depth and infinite support. |
| [Finding](#finding) | [C917 v111 omission](../../claims/Yin_C_G0917_v111.md#missing) | First estimate in (8) through twice the occupied index with one prime. |
| [Finding](#finding) | [C917 v111 difference](../../claims/Yin_C_G0917_v111.md#radial) | True exponent count, radial and coefficient estimates, earlier mass, uniform interpolation cost and order of limits. |
| [Finding](#finding) | [C917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Growing prime case \(j=p\), comparison index one and normalization by \(p\). |
| [Finding](#finding) | [C917 v111 selection](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected difference argument and earlier-mass qualification. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Existence, sign and uniqueness of the integral Euler exponents by successive removal. |
| [Finding](#finding) | [C917 v22 selection](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Euler argument only. |
| [Finding](#finding) | [C917 v24 radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Integer (1) at the distinct constant-one pair, arbitrary occupied endpoint and absolute constants. |
| [Finding](#finding) | [C917 v24 uniformity](../../claims/Yin_C_G0917_v24.md#conclusion) | Dependence on the occupied count after both absorptions. |
| [Finding](#finding) | [C917 v24 selection](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Integer estimate only. |
| [Finding](#finding) | [C917 v26 interpolation](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(4) for a constant-one integral pair, Fourier sign, radial correction and even measure through \(2N\). |
| [Finding](#finding) | [C917 v26 selection](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | General reflection estimate without a concentration hypothesis. |
| [Finding](#finding) | [C917 v95 exterior list](../../claims/Yin_C_G0917_v95.md#lists) | Conjugation, common prime, unsigned depth cap, signed weights and empty additional list. |
| [Finding](#finding) | [C917 v95 coefficients](../../claims/Yin_C_G0917_v95.md#cutoff) | Equations (3)–(5), shallow terms, removal of earlier columns, multiplier at zero and first surviving coefficient. |
| [Finding](#finding) | [C917 v95 selection](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Initial coefficient estimate and the two locator clarifications. |
| [Finding](#finding) | [C917 v110 signed list](../../claims/Yin_C_G0917_v110.md#statement) | Weights \(\pm1/p\), unweighted depth and conjugation symmetry. |
| [Finding](#finding) | [C917 v110 power condition](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime budget with \(A_0=1\) and single-measure implication (2). |
| [Finding](#finding) | [C917 v110 mass bound](../../claims/Yin_C_G0917_v110.md#single) | Uniform constants and retained range at \(H=2N\). |
| [Finding](#finding) | [C917 v110 separate measures](../../claims/Yin_C_G0917_v110.md#local) | Location of the later clarification only, outside the single-measure inference. |
| [Finding](#finding) | [C917 v110 selection](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selected single-measure result and scope of the clarification. |
| [Finding](#finding) | [R1923](Yin_R_G1923_v1.md#finding) | Independent v214 simple-pole check and matching current v111 difference argument. |
| [Finding](#finding) | [R1926](Yin_R_G1926_v1.md#finding) | Independent v219 definitions, deletion, records and growing-prime check at exponent one. |
| [Finding](#finding) | [R1325](Yin_R_G1325_v1.md#finding) | Independent v72 chord distortion check at its original nodes. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent v16 input rank and observation scope. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 finding and bindings for (9) only. |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment and strict-record reduction through the norm contradiction. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product in C231 v1, checked independently here. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Earlier independent v111 difference proof, fixed-rank qualification and selected v110 input. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | Independent check of the matching v111 proof with growing prime and no corrections. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Earlier independent Euler recursion check, limited to successive integral binomial removal. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | Current v22 file identification and Euler recursion coverage. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Independent integer radial estimate in v24 with absolute constants. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Independent v26 reflection signs, endpoint and variation bound. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Independent v95 cutoff and coefficient argument and both earlier locator qualifications. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Independent v110 single-measure estimate and its fixed-rank inputs. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Earlier independent pair identity check, with no assertion of identical current proof bytes. |
| [Finding](#finding) | [R1553](Yin_R_G1553_v1.md#finding) | Current C147 v199 file identification and scaled log maximum identity only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected G0001 objective and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive gap and distinction from a sufficient condition. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, without a completion review. |
| [Finding](#finding) | [Research scope](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 allocation concerning full arithmetic input and upper estimates, for context only. |
