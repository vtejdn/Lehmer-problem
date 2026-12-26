---
author: Yin
---

# Mass near a torsion atom and the denominator of a rank-one perturbation

## Finding

At 2026-12-26T20:24 UTC, I independently reviewed the entire mathematical argument of [C904 v291](../../claims/Yin_C_G0904_v291.md#statement) for Sheng Yin.
The working file had SHA-256 `E2AE3E06D5A5A9862B4657126DC7AFDBDCE1ADB1A24A22A3FB286F0802F6A6DC`.
I was the reviewing agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages with assessment histories withheld, without proposer discussion, earlier verdicts or defenses.
I then checked the source evidence and the selection and prior review of the Fourier calculation in C880 v1.

**The proposition, the arc lemma and the full single-prime case follow as stated.**
I found no gap in the argument for the whole reciprocal lift of \(P\) in (1).
The necessary growth of \(q/b\) supplies neither a construction with \(\mu\to0\) nor a gap for unrestricted polynomials.

### Spectrum and denominator

Only terms using zero or one column from the update survive in the determinant, since the columns of \(vv^{\mathsf T}\) are proportional.
The one-column term at \(t\) is \(-w_tQ(T)/(T-t)\), so no simple pole cancels.
The positive derivative and the two infinite limits in each gap give one interior zero there.
Below the first pole the quotient exceeds one, and above \(2\) it increases from negative infinity to one.
This also gives the correct count for \(n=1\) and when the first pole is \(-2\).
The monic quadratic factors of the lift contribute only one root of modulus greater than one, hence \(\mu=\log((L+\sqrt{L^2-4})/2)>0\).
At \(L\), the weights divided by \(L-t\) sum to one, giving (4).

Monic division identifies \(\mathcal O\) with the integer lattice of remainders of degree below \(k\).
Evaluation over \(\mathbb C\) diagonalizes multiplication by \(B\) with nonzero eigenvalues \(B(t)\) for \(t\in\mathcal K\).
For its integral matrix \(D\), the identity \(D\operatorname{adj}(D)=\det(D)I\) puts \(\det(D)\mathcal O\) inside \(B\mathcal O\).
Reduction modulo \(K\) identifies \(\mathbb Z[T]/(K,B)\) with the finite cokernel \(\mathcal O/B\mathcal O\), so \(q\mid |\det D|\) even for constant \(B\).
In the real quotient (5) gives \([P]=-[B][R/b]\).
Inverting the rational multiplication matrix shows that the unique proper representative \(R/b\) is rational even though the weights were initially real.
Consequently \(h[P]\) belongs to \([B]\mathcal O\) exactly when \(-h[R/b]\) belongs to \(\mathcal O\), and the degree bound turns this into coefficientwise integrality of \(hR/b\).
This verifies both directions of (6) without dividing by \(b\) in the integer lattice.
Each \(K/(T-t)\) is monic of degree \(k-1\), so the leading coefficient of \(H\) is the positive integer \(A\).

### Signed grids and the arc estimate

Countability and finite mass give a finite set of roots of unity with complementary mass less than \(1/2\).
For a common order \(N\), the integer \(f(j+N)-f(j)\) has modulus at most twice that complementary mass, hence vanishes.
In particular \(f(N)=f(0)\), and \(1-\operatorname{Re}z^N\ge0\) then forces concentration on \(\Omega_N\).
The characters are \(j\mapsto\zeta^j\), so the normalized transform of \(f\) equals the actual nonnegative point masses, with algebra norm their sum.
Sanders therefore applies with the given \(M\), independently of \(N\).
Splitting the integer coefficients into signed copies gives exactly \(\sum_W |z(W)|\) summands.
For a coset of index \(d\mid N\) at offset \(u\), the transform at \(\zeta\in\Omega_N\) is
\[
  \frac{\zeta^{-u}}{N}\sum_{a=0}^{N/d-1}(\zeta^{-d})^a
    =\frac{\zeta^{-u}}{d}\,\mathbf 1_{\zeta^d=1}.
\]
The right side also vanishes off \(\Omega_N\).
This verifies (9) including \(d=1\), \(d=N\), repeated orders and distinct offsets on the same grid.
Individual terms may be complex and signed.

The bound on the number of copies lets us fix their number and signs along a subsequence.
There are then finitely many integer sequences of orders and reduced numerators and denominators, each of which can be made constant or divergent to infinity.
Compactness of \([0,\infty]\) gives limits for the ratios as well.
After these choices, both reduced entries are bounded exactly for an eventually fixed rational ratio.
Convergence of a varying ratio to one does not merge two classes.
Dividing by the common gcd in each class gives a fixed primitive tuple \((c_s)\), with repetitions retained.
The bounded class, if present, has nonnegative contribution at \(1\) by passage to the limit there.

For a growing class, scale the masses on its common grid by \(m_i\).
Outside orders with \(d_{is}/m_i\to\infty\) contribute uniformly \(o(1)\) after scaling.
For every other outside index, \(d_{is}/m_i\) is bounded.
Write \(g=\gcd(m_i,d_{is})\).
If \(m_i/g\) stayed bounded along a subsequence, so would \(d_{is}/g\), bounding both reduced entries against any \(c_t m_i\) in the class.
This contradicts separation of the classes.
The corresponding term occurs only at multiples of \(m_i/g\), so it removes at most \(\lfloor H_i g/m_i\rfloor\) indices from \(1,\ldots,H_i\).
The total removed is \(o(H_i)\) even for a short growing interval.

Partition the phase torus into \(D\) cells of coordinate diameters at most \(\eta\), independently of the offsets.
Among the \(H_i+1\) simultaneous phase vectors, subtracting the first index in a most populated cell gives at least \((H_i+1)/D-1\) distinct positive differences.
Each phase of a difference is the quotient of two unit phases in that cell and hence lies within \(\eta\) of one.
After exclusions at least \(H_i/(2D)\) differences remain for large \(i\).
The triangle inequality now gives (11) with error \(\eta\sum_{s\in C}1/c_s+o(1)\).
With \(H_i=m_i\) take the limit first for fixed \(\eta\), then let \(\eta\) decrease to zero.
Nonnegativity of the actual masses forces \(\alpha_C\ge0\), without assuming any sign for a partial sum away from \(1\).

At least one fixed class has \(\alpha_C>0\) since the sum at \(1\) is positive.
If \(\nu_i(I_{r_i})/r_i\to0\), the inequality \(0<\alpha_C/(m_i r_i)\le\nu_i(I_{r_i})/r_i\) forces \(m_i r_i\to\infty\).
Thus \(H_i=\lfloor m_i r_i/(2\pi)\rfloor\) tends to infinity and indexes distinct points in the closed arc.
Fixing \(\eta\) as in the proof leaves mass at least \(\alpha_C/(2m_i)\) at each of the retained points.
The lower limit of the mass divided by \(r_i\) is at least \(\alpha_C/(8\pi D)>0\).
Although the class and \(D\) may depend on the subsequence, the contradiction rules out a zero infimum of \(\nu(I_r)/r\) for fixed \(M\).

### Transfer to the pole weights

The lift of \(K\) is monic integral with constant term one, including two copies of the root at each lifted endpoint present.
The coefficients formed from the powered roots are integral polynomials in the elementary symmetric functions of the original roots, which are signed coefficients of the lift.
The binomial bounds give a finite union of possible root sets, so the powers of each nonzero root repeat.
In C880 v1 the denominator, numerator and residues specialize to \(K,H,a_t\), since \(H(t)=a_t K'(t)\).
Multiplying \(T^{-k}H\) by the inverse of \(T^{-k}K\) in \(\mathbb Z[[T^{-1}]]\) gives integral coefficients at every \(T^{-j-1}\), equal by (7) to \(\sum_{t\in\mathcal K}a_t t^j\) for \(j\ge0\).
The recurrence for \(D_{|j|}\) then gives the moments on all of \(\mathbb Z\), with \(D_0=2\).
At \(t=\pm2\) the characters coincide and their weights add.
Thus the total mass is \(2A\), the atom at \(1\) has mass \(2a_2>0\), and the factor \(1/2\) in (12) is exact.

Dropping the complementary terms in (4) after scaling gives (12) in the stated direction.
On \(I_\mu\) the denominator is positive and at most \((2(\cosh 1-1)+1)\mu^2\le3\mu^2\) by the power series and \(2(1-\cos\theta)\le\theta^2\).
Hence \(c(A_0)=\gamma(2A_0)/6\) works.
Any bounded subsequence of \(q/b\) with \(\mu\to0\) would bound \(A\) there by (4), since \(L\to2\).
Applying (2) on that subsequence gives the contradiction required for (3).

### One denominator prime

Any prime dividing the content of \(B_0\) must equal \(p\), since \(b_0\) is a power of \(p\).
But \(B_0\bmod p=\prod_y(-r_y)\) is a nonzero constant.
This proves primitivity and makes multiplication invertible modulo \(p\), regardless of repeated roots of \(K\) after reduction.
Hence \(p\nmid q_0\).
Each \(B_0/(T-y)\) equals \(p^{e_y}\) times the product of the other integral factors.
Since each \(w_y\in\mathbb Z[1/p]\), this places \(U_0\) in \(\mathbb Z[1/p][T]\).
Division of \(b_0P+KU_0\) by \(B_0\) stays in this ring because the leading coefficient is a unit.
The remainder vanishes by (5) over \(\mathbb R\) and uniqueness of division.
It follows that \(R/b_0\) has only powers of \(p\) in its denominators, so (6) forces \(q_0=1\).
This needs no restriction on the weights on \(\mathcal K\) beyond (1) and positivity.

Primitivity forces \(B=cB_0\) with \(c\) a positive integer.
Since \(Q,P,R\) are unchanged, \(cR/b\) is integral and \(q\mid c\).
This includes \(B_0=1\) with \(U_0=0\).
The bound \(q/b\le1/b_0\le1\) contradicts (3) along any alleged sequence of measures tending to zero, even with varying primes.
As a check, take \(K=T-2\), \(B=2(2T-1)\) and \(w_{1/2}=1/2\).
For \(w_2=2,4\) respectively, (1) gives \(T^2-5T+3\) and \(T^2-7T+4\).
The quotient is \(\mathbb Z/6\mathbb Z\) by evaluation at two, where the residues are \(-3,-6\).
The orders are \(2,1\) with the same resultant, illustrating both the normalization issue and the limit of the resultant test.

### Sources and limits

I found the cited source evidence sufficient for the uses above.
I accepted Sanders, Theorem 1.1 at statement level from San20 U001 and its edition locator, using only the uniform bound on the sum of absolute integer coefficients.
Smy08 U001 gives the product convention for Kronecker with multiplicity, and the candidate also proves the needed consequence directly.
I used these recorded source inspections without a new review of the original papers or their proofs.
R1105 v1 covers the earlier Fourier calculation at the indicated binding.
The grouping, arc estimate and application to \(q/b\) were checked here independently.
The other local comparisons supply no additional theorem hypotheses.
This is an intermediate proof review only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposition](../../claims/Yin_C_G0904_v291.md#statement) | All hypotheses, integrality and positivity of \(A\), (2) for bounded \(A\), (3) for arbitrary \(A\) and the one-prime conclusion. |
| [Finding](#finding) | [Reciprocal lift](../../claims/Yin_C_G0904_v291.md#spectrum) | Rank-one determinant, interlacing, total measure and (4). |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0904_v291.md#cut) | The finite quotient and both directions of (6), including the scaling in (5) and (7). |
| [Finding](#finding) | [Arc lemma](../../claims/Yin_C_G0904_v291.md#arc) | Quantifiers of (8), allowing an unbounded set of orders and no uniform lower bound at the atom. |
| [Finding](#finding) | [Fourier representation](../../claims/Yin_C_G0904_v291.md#fourier) | Reduction to a finite group, exact norm, signed multiplicities, offsets and support in (9). |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0904_v291.md#groups) | Subsequence, bounded orders, repeated indices, exclusion of other grids and uniform phase control in (10)–(11). |
| [Finding](#finding) | [Arc conclusion](../../claims/Yin_C_G0904_v291.md#arc-proof) | Positive class, distinct points, choice of radius and contradiction uniform for fixed mass bound. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0904_v291.md#transfer) | Torsion, integer moments, doubled endpoints, (12), constants and the subsequence argument. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0904_v291.md#prime) | All complementary poles and weights, localization, primitive and scaled orders, empty product and uniform gap. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v291.md#scope) | Comparison with deletion of one node, order versus resultant and limits for the whole lift. |
| [Finding](#finding) | [Measure convention](../../tasks/Yin_T_G0002_v1.md#contract) | Leading coefficient, multiplicities and total logarithmic measure only. |
| [Finding](#finding) | [Sanders normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Normalized average on the finite group and counting measure on the dual. |
| [Finding](#finding) | [Sanders Theorem 1.1](../literature/San20/Yin_U001.md#san20-u001) | Finite abelian integer-valued input and the uniform bound on the sum of absolute integer coefficients. |
| [Finding](#finding) | [San20 edition](../literature/San20/readme.md#arxiv-v5) | Identification of arXiv:1610.07092v5, §1, pp. 1–2. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08, arXiv:math/0701397v2, p. 322, with the product and multiplicity convention. |
| [Finding](#finding) | [C880 v1 hypotheses](../../claims/Yin_C_G0880_v1.md#statement) | Simple trace roots, monic denominator and integral proper numerator for the moment calculation. |
| [Finding](#finding) | [C880 v1 moments](../../claims/Yin_C_G0880_v1.md#fourier) | Specialization to \(K\) and \(H\), including coincident reciprocal characters. |
| [Finding](#finding) | [C880 v1 selection](../../claims/Yin_C_G0880_v1.md#decision-whole-residue-gap) | Selection of the fixed Fourier argument and its review only. |
| [Finding](#finding) | [R1105 v1](Yin_R_G1105_v1.md#whole-lift-review) | Earlier check of C880 v1 Fourier moments, endpoint multiplicities and Sanders normalization only. |
| [Finding](#finding) | [C904 v211](../../claims/Yin_C_G0904_v211.md#cut) | Comparison with the additive order for two monic factors. |
| [Finding](#finding) | [C904 v220 quotient](../../claims/Yin_C_G0904_v220.md#delete) | Comparison with a reverse quotient having a linear polynomial part. |
| [Finding](#finding) | [C904 v220 mass](../../claims/Yin_C_G0904_v220.md#mass) | Comparison with clearing a retained numerator. |
| [Finding](#finding) | [C917 v225](../../claims/Yin_C_G0917_v225.md#groups) | Comparison of the two reduced ratios used to group periods. |
| [Finding](#finding) | [C345 v894](../../claims/Yin_C_G0345_v894.md#delete) | Comparison with integrality after deletion of one node. |
