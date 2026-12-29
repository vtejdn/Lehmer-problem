---
author: Yin
---

# Independent review of early changes under a primitive rotation

<a id="finding"></a>
## Signed multiplicities, sparse contact and the first independent rows

At 2026-12-29T14:29 UTC I found the full [statement and argument of C979 v5](../../claims/Yin_C_G0979_v5.md#statement) valid at SHA-256 `67BD90B4D938FB8051D6F88F8804CC73D2A11E3BABD8999B4FDB48656DBED70F`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer with no role in developing or repairing the proof.
I received the unassessed candidate, scope and startup facts without development discussions, defenses or prior verdicts.
I reported my initial findings from the candidate and the necessary mathematical passages before consulting dependency decisions, prior findings and source inspections.
This review covers (1)–(11) and their stated consequences as intermediate results.

### The parameter that tends to zero

The stabilizer injects into the nonempty finite support by evaluation at one base of nonzero signed multiplicity.
For \(k\nmid t\) every primitive rotation changes the multiplicity function, and some prime power \(q=p^a\) dividing \(k\) fails to divide \(t\).
In particular there is a nonconstant nontorsion orbit for each of the groups \(\mu_k,\mu_q\).
Cancellation of the original factors leaves degree sum at most \(2D\), constant over the primitive orbit by normalized reduction over the cyclotomic field.

On each full \(k\)-orbit, including the zero entries of the list, subtracting its lower median changes \(Z\) by a rotation-invariant factor.
Galois automorphisms preserve the list with its orbit partition and hence both new signed parts.
The bases are algebraic integers by reversal and rotation, so the two new constant-one polynomials have rational algebraic integer coefficients.
The weight \(\log^+|\gamma|\) is constant on an orbit.
Comparing its median cost with the cost at a uniformly sampled entry gives \(\mu\le\mathbb E_{\mu_k} b\), and the triangle inequality gives \(b\le2\mu\) as well as the bound by twice the original measure sum.
Some nonzero nontorsion entry survives and has a conjugate outside the unit circle, so \(\mu>0\).

For (3) the two-summand choice avoids at most two classes at each odd prime and works at two exactly for even targets.
Subtracting one first handles an odd target at even \(k\), including \(k=2\).
After combining the local choices, random common multiplication by a unit leaves the target uniform and makes each selected summand uniform on the units conditional on the original decomposition.
The triangle inequality and rotation invariance give subadditivity for both \(b\) and \(d\).
Thus \(M_k/2\le\mu\le3M_k\), and applying \(I-A_q\) to \(f-A_k f\) proves (4).
All smallness estimates here use \(M_k\to0^+\) uniformly in \(k,F,G\), even if the original measure sum stays large.

### The deleted columns and the first crossing

With the specified Fourier sign, a linear factor contributes \(\gamma^n/n\) to the negative formal logarithm and \((\gamma/\max(1,|\gamma|)^2)^n/n\) to twice the negative boundary coefficient.
At unit modulus the radial series converges in square mean by summability of the squared coefficients.
The difference gives \(x+r=Jc\) with the signs in the candidate.
Every divisor of a retained index is retained, including \(n/p\) when integral.
On a deleted index \(K_pJe\) retains only divisors \(l\) prime to \(p\), so \(q\mid n/l\) and every surviving term is zero.
This proves (5) also when the retained list contains multiples of \(p\).

The subtraction on \(k\)-orbits preserves every difference on a \(q\)-orbit.
A Galois automorphism carrying one base of a nonconstant nontorsion \(q\)-orbit outside the circle carries the entire orbit there and preserves nonconstancy.
In the generating function for \(n\rho_n\) each such exterior weight is the value minus its orbit mean.
Some weight survives at a distinct exterior base, whose pole inside the disk cannot meet a reflected pole.
Boundedness of \(\rho\) would give radius at least one.
Since \(X\) is bounded for each input, \(Y\) is unbounded, whereas uniformly bounded masses on halving intervals would bound \(Y\) by twice their supremum on grouping the divisors by powers of two.
This proves existence of \(H\) without a quantitative separation of poles.

Multiplying by \(1-\omega^n\) uses only two copies of the exterior list, of depth \(2\mu=\delta\) in total before cancellation, even at coincident bases.
In the multiplier proof each copy has unit absolute weights after splitting multiplicities.
The factors with \(m\log|\gamma|\ge1\) cost \(O(\delta)\) by their number divided by \(m\), and the others cost \(O(\delta)\) by the modulated Poisson measures.
The clearing product has squared distance from one at most \(e^{2\delta}-1\) in \(L^2\).
The analytic extension for \(X\) has zero constant and cost \(O(C)\) using separate measures at the successive scales, so multiplying its rotation difference by this product proves (7).
No conjugation symmetry of the rotated copies is required.

For \(m\le H\) truncation to \(i<m\) leaves mass at most \(B\) on every halving interval by restriction to the endpoint \(m-1\) if needed, with an empty list for \(m=1\).
On the output interval ending at \(T\), the column bound gives a sum \(O(B\sum_{j\ge0}2^{-j/2})\) over the input intervals.
The output weights \(T/m\) also sum geometrically.
At the crossing, a nonzero \(e_H\) is necessary, hence \(q\nmid H\).
Taking the last coefficient of (7) costs \(O(C+B)\) after bounding the earlier part times \(L\) by Cauchy–Schwarz.
Averaging isolates \(e_H\) because \(L(0)=1\) and \(\mathbb E h_\omega(H)=1\).
This controls the whole weighted polynomial by \(O(B)\) in \(L^2\) in the branch \(C\le B\).
Removing \(L\) costs \(O(\sqrt\delta B)=O(1)\), and averaging now recovers \(Y\) including its prescribed zeros.

For \(m\ge p\) the lift at \(\lfloor m/p\rfloor\) annihilates nonmultiples and its scaling restores \(n/m\) at each multiple.
For \(m<p\) the zero measure suffices, so \(D_p\) contracts the local norm.
Thus \(K_p^{-1}\) costs at most two and \(R_q\) costs at most two by rotation averaging.
Equation (5) transfers the bound to \(Je\) through \(H\).
For the maximum mass \(A_*\) there, \(\log(2+A_*)=\tfrac12\log(1/\delta)+O(1)\).
The finite signed integer estimate of C917 v109 (1) therefore gives (6) after absorbing one, while \(C>B\) already suffices.
The complementary Fejér convolution multiplies the required coefficients by \(n/m\) through \(m\), including at \(m=1\), at variation cost at most two.
With (4) this gives \(W_\infty(X)\le24\mathbb E_{E_k}d\), hence (8) since the two logarithmic parameters differ by \(O(1)\).

### Sparse equations and the number of indices

The original pair in C917 v238 (1) is coprime with weights \(1,-1\), degree sum \(D_k\), occurrence depth at most \(2\mu\) and distinct depth bounded by that same sum.
The joint correction height is finite and nonnegative by the constant terms, even at common zeros.
The reduced factors retain algebraic integer bases, so the Sylvester determinant at their actual degrees is a nonzero algebraic integer.
The product of these resultants over \(E_k\) is a nonzero integer, and \(N+D_k\) is common to the entire orbit.
On \(|R_\zeta|\ge1\) the sparse bound incurs zero loss, and the mean log Euclidean norm of the pair is at most \((2\mu+T_\zeta+\log 2)/2\).
The energy estimate then bounds the positive log divided by \(N+D_k\) by \(O_{r,S}((1+h_\zeta)(1+D_k/N))\), since \(D_k/(N+D_k)\le1\).
The positive log vanishes elsewhere, so its average pays for all negative parts without any compatibility requirement on the corrections.
This proves (9) by (8).

For trivial corrections, fixing a nonzero coefficient at \(z\)-degree zero to one gives a consistent affine system over \(\mathbb Q(\zeta)\) on the original support.
Row reduction gives a solution there, and conjugation preserves this normalization and the bounds on the number of terms and the \(w\)-degree.
Thus one primitive root suffices, with fixed \(r,S\) and no restriction on the \(z\)-degree.
Absorbing one in (9) gives the bound on \(N\).
The changed multiplicities exclude an identically invariant germ, and subtraction of the rotated Taylor series multiplies its \(j\)-th coefficient by \(1-\zeta^j\).
Division by the rotated unit preserves the first nonzero order, giving (1).
For \(G=1\), uniformity, \(D_k\le2D\) and \(M_k\le2m(F)\) allow first \(k=t+1\) and then any offending prefix gcd as \(k\).

Removing the indicated Euler factors of either sign preserves the nontorsion function and every rotation measure, adding at most twice their weighted cost to \(D_k\).
Only multiples of \(k\) remain below \(N\), so the new first index is at least \(N\), including the empty removal at \(N=1\).
This proves (2).
Before removing an occupied \(j\), a primitive conjugate has \(|1-\zeta^j|\ge1\) by the nonzero norm.
The first nonzero term of \(V\theta U-U\theta V\) is then \(-j(1-\zeta^j)a_jz^j\), with coefficient of modulus at least \(j|a_j|\).
After removing \(z^j\), Jensen and the signed derivative estimate at scale \(d'>0\) bound its logarithm by \(2\mu+\log d'+O(1)\).
Hence \(D_k+2W'\) grows by at most an absolute factor per occupied index, proving (10) with no bound on their count.
Taking \(N\) the ceiling of a fixed positive multiple of \(D_k\) proves divergence of the count.

### The determinant at fixed rank

Constant terms force equality in a two-column dependence, which the specified changed pair excludes.
Minimality gives rank \(r\) and a relation with every component nonzero, unchanged in rank under every cyclotomic automorphism.
Dividing the retained rows by their nonzero integer coefficients leaves signed minors that are algebraic integers bounded in every embedding by \(r!\).
For every omitted column, a nonzero coefficient minor must use increasing row indices dominating the pivot tuple coordinatewise.
Equality of the sums forces equality of the tuples.
The unique leading term therefore has the stated Vandermonde factor, and the derivative matrix has rank \(r\) over the rational function field.
The vector of signed minors spans the same kernel as the conjugated relation.
Dividing the \(j\)-th signed determinant by \(\sigma(c_j)\) leaves leading coefficient \(A\prod_i[z^{n_i}]F\) of modulus at least \(A\), giving the Jensen lower bound after removing the initial monomial.

Omitting a maximizing column costs \(D^{\binom r2}\) in derivative scales.
Each full-circle integral of \(\log L_l\) is \(O_r(1)\), and the logarithm of the largest inverse minor is bounded above by the sum of the negative log parts.
The field norm of each nonzero minor and its bound in every embedding give \(\mathbb E_\sigma\log^-|\sigma(c_j)|\le\log(r!)\).
Restriction of the cyclotomic automorphisms samples the primitive ratio uniformly.
Using the two corresponding columns for the lower bound and the determinant estimate for the upper bound gives
\[
 m(F)+\tfrac12\mathbb E_{E_k}d
 \le\mathbb E_\sigma\int\log\max_j |f_j|\,d\nu
 \le \log(D^{\binom r2}/A)+(r+1)m(F)+O_r(1).
\]
The parameter \(\Psi\) is eventually increasing and \(\log(1/M_k)\ge\log(1/m(F))-\log2\).
Thus (8) absorbs all bounded terms and yields (11) for fixed \(r\).
At rank three the spacing hypothesis gives \(A\ge\epsilon^2 n_3^3\).
When \(k\mid t\), multiplying \(1-z^j\) by a constant-one polynomial in \(z^k\) preserves the first change at \(j\) for \(k\nmid j\), including with a nontorsion factor such as \(1-2z^k\).

### Dependency evidence and limits

I checked the selected decisions and the relevant independent findings for the thirteen cited C inputs.
For the two principal quantitative inputs I used [R1691](Yin_R_G1691_v1.md#finding) for the finite integer bound and [R2176](Yin_R_G2176_v1.md#finding) for the sparse estimate.
Their reviewed mathematical texts match the present prefixes before assessment with LF endings and a single final LF.
I checked the complex multiplier and extension against [R1705](Yin_R_G1705_v1.md#finding) and [R1689](Yin_R_G1689_v1.md#finding), and the boundary derivative estimate against [R1493](Yin_R_G1493_v1.md#finding).
The proof adapts the crossing argument directly and imposes none of the earlier irreducibility or power-degree hypotheses on the signed input.

The current mathematical prefixes of C917 v87 and v94 differ in digest from the working inputs of [R1628](Yin_R_G1628_v1.md#finding) and [R1647](Yin_R_G1647_v1.md#finding).
I checked the needed inequalities in the current texts directly.
For v87 the normalized analytic row is contractive, so each positive compression has nonpositive log determinant.
The commutator entries decay exponentially in the sum of the indices.
Extending the compressions by the identity on the complement therefore gives uniform convergence of their inverses along the path.
Integration of the trace in (8) gives the limit \(2[p_s-F_s,q_s-F_s]\) of the real log determinants.
This pairing is therefore nonpositive.
The two radial factors in the crossed Poisson evaluation give damping \(e^{-2s}\), costing at most \(s\) per pair by the reflected distance inequality.
In (11) of v87 the term \(V_P\bar q\) cancels the opposite term in (10), leaving \(2\mathcal D(F_s)+\mathcal R\le V\overline{F_s}+sV_PV_Q\).
Coprimality gives uniform convergence of the log Euclidean norm and lower semicontinuity of the Fourier energy gives (3).
For v94 the four groups by sign and side of the circle and the constant group have nonnegative real parts after separating signs and conjugations.
Their center values sum to at most one at scale \(d'\).
Applying Jensen to each \(1+\sqrt5 Z_l\) gives the bounded positive logarithmic integral in (7) with no contact assumption.
C917 v96 formulates its coefficient comparison for integral polynomials, and the preceding direct argument verifies the complex version needed here.

I found no unresolved source issue in the stated uses.
I accepted the recorded checks of Den09 §1 for total logarithmic measure, Mil22 Lemma 5.9 and Theorem 5.10 for cyclotomic conjugacy, Smy08 p. 322 for Kronecker on nonzero algebraic integers, and Hay59 Part I §1.2 (1.2) for centered Jensen including boundary zeros.
I did not reopen the external originals, re-audit all transitive proofs or perform formal verification.
This finding gives no Task completion verdict and leaves the unrestricted rank-three question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C979 v5 statement](../../claims/Yin_C_G0979_v5.md#statement) | All hypotheses, uniformity, (1)–(2), prefix gcd, sparse test and comparisons. |
| [Finding](#finding) | [Primitive rotations](../../claims/Yin_C_G0979_v5.md#primitive) | (3)–(4), medians, integrality, positivity, degrees and two-sided measure costs. |
| [Finding](#finding) | [Projected columns](../../claims/Yin_C_G0979_v5.md#projection) | (5)–(8), surviving pole, first crossing, multipliers, norm recovery and uniform rate. |
| [Finding](#finding) | [Sparse equations](../../claims/Yin_C_G0979_v5.md#sparse) | (9), heights, resultant signs, one-root descent, Taylor order and deletion proving (1)–(2). |
| [Finding](#finding) | [Euler indices](../../claims/Yin_C_G0979_v5.md#indices) | Coefficient estimate, growth factor, (10) and divergence at fixed fractions. |
| [Finding](#finding) | [Pivot rows](../../claims/Yin_C_G0979_v5.md#pivots) | Minimality, leading term, minors, averaging, (11), spacings and the invariant case. |
| [Finding](#finding) | [C979 v2](../../claims/Yin_C_G0979_v2.md#statement) | Finite stabilizer by evaluation, extended here to signed multiplicities. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral formal recursion and signs for unit series. |
| [Finding](#finding) | [C345 v962 test](../../claims/Yin_C_G0345_v962.md#statement) | Comparison with full power-degree preservation and cyclotomic padding. |
| [Finding](#finding) | [C345 v962 convolution](../../claims/Yin_C_G0345_v962.md#average) | Rotation projection and derivative weights through the endpoint. |
| [Finding](#finding) | [C933 v210](../../claims/Yin_C_G0933_v210.md#substitution) | Comparison with the degree condition at the deletion order. |
| [Finding](#finding) | [C917 v116 multiplier](../../claims/Yin_C_G0917_v116.md#rotations) | (6) for the two complex rotated copies, total depth and no symmetry condition. |
| [Finding](#finding) | [C917 v116 crossing](../../claims/Yin_C_G0917_v116.md#weighted) | Earlier columns, last coefficient and removal of the clearing product. |
| [Finding](#finding) | [C917 v96 reflection](../../claims/Yin_C_G0917_v96.md#boundary) | Single-factor identity including the unit circle. |
| [Finding](#finding) | [C917 v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate complex measures at each cutoff. |
| [Finding](#finding) | [C917 v105 extension](../../claims/Yin_C_G0917_v105.md#bands) | (3) with zero constant and free higher coefficients. |
| [Finding](#finding) | [C917 v109](../../claims/Yin_C_G0917_v109.md#statement) | (1) for finite signed integer lists with absolute threshold. |
| [Finding](#finding) | [C917 v238 estimate](../../claims/Yin_C_G0917_v238.md#statement) | (1) for normalized complex coprime entries, arbitrary corrections, fixed sparsity and degree in the germ. |
| [Finding](#finding) | [C917 v238 compensation](../../claims/Yin_C_G0917_v238.md#rotations) | Actual degrees and both signs of the resultant logarithm on one primitive orbit. |
| [Finding](#finding) | [C917 v238 cost](../../claims/Yin_C_G0917_v238.md#cost) | Comparison with the earlier irreducible case and strict cutoff. |
| [Finding](#finding) | [C917 v87 entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Unit weights, means and actual-degree resultants. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | (3) for complex entries with disjoint zero sets. |
| [Finding](#finding) | [C917 v87 normalization](../../claims/Yin_C_G0917_v87.md#smooth) | Contractive normalized row and factorization (7). |
| [Finding](#finding) | [C917 v87 limit](../../claims/Yin_C_G0917_v87.md#commutator) | Summability, trace limit and sign of the pairing. |
| [Finding](#finding) | [C917 v87 evaluations](../../claims/Yin_C_G0917_v87.md#arithmetic) | (9)–(11), scalar terms, damping and passage to the boundary. |
| [Finding](#finding) | [C917 v94 weights](../../claims/Yin_C_G0917_v94.md#real-weights) | Signed complex-base logarithmic derivative and normalization. |
| [Finding](#finding) | [C917 v94 derivative](../../claims/Yin_C_G0917_v94.md#green) | (7) at the degree sum, independently of contact. |
| [Finding](#finding) | [C917 v96 hypotheses](../../claims/Yin_C_G0917_v96.md#contact) | Integral entries in the earlier finite comparison. |
| [Finding](#finding) | [C917 v96 coefficients](../../claims/Yin_C_G0917_v96.md#ranks) | Comparison with (7) and successive binomial removal. |
| [Finding](#finding) | [C974 v1](../../claims/Yin_C_G0974_v1.md#determinant) | Euler determinant expansion and omission of a maximizing column, extended to fixed rank. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) | (6) on the full circle at order below the rank. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | §1, probability normalization and one-variable root formula. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Chapter 5, pp. 83–84, primitive conjugates over the rationals. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded edition and Kronecker input only. |
| [Finding](#finding) | [Smy08 precision](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Page 322 characterization applied to irreducible monic minima. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen after removing leading powers at zero. |
