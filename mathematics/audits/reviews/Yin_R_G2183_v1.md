---
author: Yin
---

# Independent review of the dyadic lower bound after deleting large Fourier coefficients

## Finding

At 2026-12-26T15:45 UTC I found no mathematical gap or unresolved source issue in the [statement](../../claims/Yin_C_G0909_v13.md#statement), proof or comparisons of C909 v13.
The example retains squared Fourier mass at least \(k^2\exp(-A\ell)\) on one positive dyadic interval even after deleting every coefficient larger in modulus than \(6/\ell^2\).
It rules out every fixed power saving in (3).
Its total logarithmic Mahler measure tends to infinity, so the question about a prefix for small positive measure remains open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0909_v13.md`, lines 1–253, 12,479 bytes, SHA-256 `562283B160BAEFCAC2A6A08FBDA0374545F8A7DC84F248672F163A2C3460A944`.
I received the fixed input, scope and review instructions without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs, including the stated limitation on the Fejér rate, before comparing the selected decisions and prior project findings at the interfaces below.
This review makes no Claim or Task decision.

The requested `#statement` fragment has both an explicit HTML identifier and the matching Markdown heading in lines 15–16 of the fixed candidate.
Both mark the same statement.
I retained the requested binding and flag the potential duplicate anchor for the separate structural check.

### Construction and coefficient bounds

In (5) the binomial expansion has strictly positive integer coefficients at every exponent from \(-q\) to \(q\) before dilation.
The positive blocks are disjoint by \(q<B\), as are their negatives, and the constant terms add.
The extreme exponents \(\pm qN\) occur once each with coefficient one.
Shifting gives a monic reciprocal polynomial of degree \(2qN\), constant term one and exactly \(2qr+1\) nonzero coefficients.

For \(a=1/\ell\le1/2\), integrating the bounds on \(\sec^2\) gives (4).
Writing \(F(t)=-q h(\min\{a,u_0,\ldots,u_{r-1}\})\) shows continuity even where individual binomial powers vanish.
Each unshifted binomial power on the circle is nonnegative.
The maximum \(M\) before rounding dominates \((4\cos^2(\pi a/2))^q\ge2^q\).
The rounded sum lies between \(M\) and \((r+1)M+1\le(r+2)M\), which proves (6) and excludes circle zeros.

With the last digit fixed at one, choosing the other positions and values gives exactly \(D_\ell\) vectors.
The integral of \(h'\) stops at the smallest of \(a,u_0,\ldots,u_{r-1}\), and \(q h'(a)\) gives an integrable bound at fixed \(\ell\).
Under Haar probability the excluded interval has length \(x\), so a zero digit contributes \(1-x\) and a positive digit \(v_j\) contributes \(-\sin(\pi v_jx)/(\pi v_j)\).
All \(\ell\) sine factors have constant sign since \(v_jx\le1/2\), including at the largest allowed digit.
Thus taking the absolute value in (7) loses nothing.
The upper bound is \(qa^\ell h(a)=h(a)\).
On \([a/2,a]\) each positive sine quotient is at least \(a/\pi\), the zero digits contribute at least \(\exp(-2ar)\), and integrating the lower bound on \(h'\) gives \(3\pi^2a^2/16\ge a^2\).
This gives exactly the lower estimate \(q(a/\pi)^\ell e^{-2\ell}a^2=b_\ell\).

### Simultaneous specialization and deletion

The dimension and tolerance are fixed before choosing the approximation.
The product kernel has integral one and frequencies in \([1-R,R-1]^r\).
Outside the translation cube the union bound gives mass at most \(r/(R\sin^2(\pi\delta))\), since the other factors integrate to one.
After uniform continuity fixes \(\delta\), increasing \(R\ge\ell\) makes the outside contribution at most \(b_\ell/16\), matching the inside bound.
There is no dimension-uniform rate assumption.

One power of two \(B>2\max(q,R)\) works for the whole box.
Successive reductions modulo \(B\) force every digit difference to vanish because its modulus is at most \(2R\).
Thus the finite polynomial has exactly the indicated coefficient after substitution.
Each of the two integrations of the approximation error costs at most \(b_\ell/8\), even though the image measure on the product torus can be singular.
This proves (9) simultaneously without summing a Fourier series of \(F\) on that image.
The top digit contributes \(N=B^{r-1}\), and the rest contribute at most \(\ell(N-1)/(2(B-1))<N\).
Hence all \(D_\ell\) frequencies are distinct in the same \([N,2N)\) with \(N\) a power of two.

Expanding the finite orthogonal projection error gives (10) with no factor of two for the chosen positive frequencies.
The number with \(|\widehat E_B(n)|>b_\ell/2\) is at most \(4\ell^4(\pi e^2)^{2\ell}\log^2(r+2)\).
Each binomial ratio in the proof is at least \((r-1)/(\ell-1)=\ell+1\), so \(D_\ell\ge(\ell^2/2)^{\ell-1}\) and this exceptional count is \(o(D_\ell)\).
The constant in (6) vanishes at every selected frequency.
On the remaining set the total coefficient error is at most \(b_\ell/4+b_\ell/2\).
The lower endpoint is therefore \(b_\ell/4\), and the upper endpoint is at most \((\pi^2/2+3/4)/\ell^2<6/\ell^2\).

Squaring and counting at least \(D_\ell/2\) terms gives \(D_\ell b_\ell^2/32\).
Using \(k\le3\ell^{\ell+2}\) yields
\[
 \log\frac{32k^2}{D_\ell b_\ell^2}
 \le 10\log\ell+(\ell-1)\log 2+2\ell\log(\pi e^2)+\log 288=O(\ell).
\]
Thus an absolute \(A\) works in (2).
For each fixed \(c>0\), \(k^c e^{-A\ell}\to\infty\), and all retained coefficients have modulus below one eventually.
Their squares survive both truncation and the stated deletion in (3).

### Total measure and the two comparisons

The mean in Den09, arXiv:0905.0604v1, §1, pp. 1–2, uses natural logarithms and Haar probability.
Its one-variable root formula includes the leading coefficient and multiplicities, as required by the common contract.
The separate warning about normalized height has no bearing on this use.
Averaging (6) and using \(-qh(a)\le F_B\le0\) gives the stated two bounds on \(m(P)\).
Since \(h(a)=O(\ell^{-2})\) and \(\log(r+2)=o(q)\), the ratio to \(q\log4\) tends to one.

For the comparison in C147 v204, normalize a \(k\)-term polynomial to circle supremum one.
For \(k\ge2\) and a positive sublevel probability \(p\) at \(e^{-t}\), BS13, Theorem 2.1, p. 556, gives \(1\le(A_*/p)^{k-1}e^{-t}\) on \([0,2\pi]\), since the exponents are imaginary.
The bound \(p\le A_*e^{-t/(k-1)}\) also holds when \(p=0\).
Integrating against \(2t\,dt\) bounds the squared logarithmic norm by \(2A_*(k-1)^2\).
Centering contracts the norm and removes the normalization, and a monomial has zero centered logarithm.
This part of (4) uses no small-measure or prime-selection hypothesis.

In C909 v7 the logarithm has Fourier coefficients at positive frequencies equal to \(-c_n/2\), so the full norm of the reflected sequence is \(\sqrt2\) times the centered logarithmic norm.
Taking \(y=0\) on the strict prefix before the first \(|(Kr)_N|\ge1/2\) in v7 (3) and bounding by the full norm gives \(\mu^{-1/2}\ll k(1+\log\log(3+k))^2\) for sufficiently small positive \(\mu\).
Here the double logarithm tolerates an absolute constant factor in its argument.
Below \(\log 2\), removing a monomial and using the root formula in both directions gives extreme coefficients of modulus one for an integer polynomial.
Normalize the sign and take denominator, corrections and presentation denominator all equal to one.
Positive measure then gives a nontorsion root, as required.
Larger measures are covered by reducing the absolute constant, including the positive-measure monomials.
Squaring and inverting gives the stated fourth power.

For any sequence in the last comparison with \(P(0)=1\) and \(0<\mu=m(P)\to0\), take \(Z=P\in1+z\mathbb Z[[z]]\) with exponent one in C917 v104.
The reverse polynomial is monic with roots \(\gamma\) from \(1-\gamma z\), so the sum of exterior depths with multiplicities is \(\delta=m(P)=\mu\).
The list is finite, conjugation invariant and nonempty for \(\mu>0\).
Each occurrence has weight one and repetitions cannot cancel.
For fixed \(0<\eta<1\), eventually \(0<\delta<1\) and the threshold is \(\mu^{-1+\eta}\).
A surviving base gives a pole at \(1/\gamma\) in the generating function of \(nr_n\), whereas bounded \(B_m(r)\) would bound every \(r_m\) and preclude such a pole.
This ensures the first crossing \(H\) exists.
Taking \(A=B=1\) in v104 (6) gives \(x_n=-2\widehat{f_P}(n)\) under the same probability convention.
Its \(A_H(x)\) dominates the infimum \((1+o_\eta(1))\mu^{-1+\eta}\) over corrections, giving the asserted one-sided bound.
The maximum runs over all integer cutoffs through \(H\).
There is no assertion that it occurs at \(H\), survives deletion, or uses the interval constructed in v13.

### Source evidence and review limits

I used the recorded source inspections at statement and applicability depth, without a new audit of the originals.
I accept the Den09 measure formula and the BS13 estimate at the scopes above.
C933 v77 and R2023 identify the qualitative approximation in Tao09, Exercise 26, and Tao10, proofs of Propositions 1 and 9.
The disputed Lipschitz rate in the Tao10 unit is unnecessary.
C174 v1 records Tao09, §2, Corollary 22, with the required circle normalization.
R434 records an unknown review relationship, which I retain as such.
The finite projection and kernel estimates are both proved in v13 and checked above.
I checked the cited comparison statements against their arguments and the relevant prior bindings in R1481, R1483 and R1686.
I relied on their existing coverage for the earlier results beyond these interfaces.
Neither comparison is needed to prove (1)–(3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C909 v13 question](../../claims/Yin_C_G0909_v13.md#origin) | Meaning of a power saving after removal of large coefficients. The historical links serve only as provenance. |
| [Finding](#finding) | [C909 v13 statement](../../claims/Yin_C_G0909_v13.md#statement) | All quantifiers, normalizations, polynomial restrictions, (1)–(3) and mean asymptotic. |
| [Finding](#finding) | [C909 v13 construction](../../claims/Yin_C_G0909_v13.md#construction) | Equations (4)–(6), support, symmetry, positivity, clipping and rounding. |
| [Finding](#finding) | [C909 v13 mixed coefficients](../../claims/Yin_C_G0909_v13.md#mixed) | Count, integral interchange, signs and both estimates in (7)–(8). |
| [Finding](#finding) | [C909 v13 specialization](../../claims/Yin_C_G0909_v13.md#transfer) | Fixed dimension, uniform approximation, injectivity on the signed box, (9) and one dyadic interval. |
| [Finding](#finding) | [C909 v13 exceptional set](../../claims/Yin_C_G0909_v13.md#mass) | Finite projection (10), simultaneous two-sided bounds, loss in (2) and deletion in (3). |
| [Finding](#finding) | [C909 v13 comparisons](../../claims/Yin_C_G0909_v13.md#scope) | Total mean, sparse upper estimate, integer support consequence and uncorrected prefix with small positive measure. |
| [Finding](#finding) | [G0002 v1 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure of the full polynomial with the leading coefficient and no degree normalization. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#den09-u001) | Edition, inspection of §1 and separate height limitation. |
| [Finding](#finding) | [Den09 measure formula](../literature/Den09/Yin_U001.md#mahler-measure) | Haar logarithmic integral, Laurent monomials, zeros and one-variable root formula. |
| [Finding](#finding) | [C933 v77 product argument](../../claims/Yin_C_G0933_v77.md#proof) | Uniform approximation by convolution on a fixed torus. |
| [Finding](#finding) | [C933 v77 decision](../../claims/Yin_C_G0933_v77.md#decision-polynomial-parameter-information) | Approximation and attribution scope for the product kernels only. |
| [Finding](#finding) | [R2023 v1](Yin_R_G2023_v1.md#finding) | Qualitative density, kernel normalization and exact Tao09 and Tao10 passages. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#tao10-u001) | Proposition 1 locator for the qualitative density passage checked in R2023. |
| [Finding](#finding) | [Tao10 rate limitation](../literature/Tao10/Yin_U001.md#fejer-rate) | Proposition 9 product formula and exclusion of the claimed Lipschitz rate. |
| [Finding](#finding) | [C174 v1 source interface](../../claims/Yin_C_G0174_v1.md#narrow-contact-source-interface) | Tao09 §2, Corollary 22, probability Haar normalization. |
| [Finding](#finding) | [C174 v1 decision](../../claims/Yin_C_G0174_v1.md#decision-current-complete-moving-family-home) | Source scope and recorded relationship of R434 only. |
| [Finding](#finding) | [R434 v1](Yin_R_G0434_v1.md#narrow-contact-whole-independent-finding) | Recorded reading of circle Parseval, with unknown relationship. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable subsets of positive measure and imaginary frequencies. |
| [Finding](#finding) | [C147 v204 setting](../../claims/Yin_C_G0147_v204.md#separation) | Presentation and hypotheses distinguished from the single-polynomial norm estimate. |
| [Finding](#finding) | [C147 v204 sublevel estimate](../../claims/Yin_C_G0147_v204.md#blocks) | Part of (4) through the centered second moment, including a single term. |
| [Finding](#finding) | [C147 v204 decision](../../claims/Yin_C_G0147_v204.md#decision-quantitative-separation) | Selected second-moment argument and review. |
| [Finding](#finding) | [R1481 v1](Yin_R_G1481_v1.md#finding) | Sublevel integration, centering and BS13 applicability. |
| [Finding](#finding) | [C909 v7 support](../../claims/Yin_C_G0909_v7.md#support) | Positive-measure integer specialization of (1), including endpoint and large-measure cases. |
| [Finding](#finding) | [C909 v7 reflected coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | First Euler threshold, strict prefix in (3), reflection normalization and (4). |
| [Finding](#finding) | [C909 v7 crossing](../../claims/Yin_C_G0909_v7.md#crossing) | First large coordinate and strict prefix in (8) for small positive measure. |
| [Finding](#finding) | [C909 v7 integral corrections](../../claims/Yin_C_G0909_v7.md#integers) | Passage to (3) at the zero-error choice. |
| [Finding](#finding) | [C909 v7 decision](../../claims/Yin_C_G0909_v7.md#decision-polynomial-support) | Selected reflection argument, centered logarithm input and supporting review. |
| [Finding](#finding) | [R1483 v1](Yin_R_G1483_v1.md#finding) | Small-measure range, reflection, support estimate and single-polynomial consequence. |
| [Finding](#finding) | [C917 v104 statement](../../claims/Yin_C_G0917_v104.md#statement) | Initial segment and scope of the exterior-list comparison. |
| [Finding](#finding) | [C917 v104 scale](../../claims/Yin_C_G0917_v104.md#scale) | Conjugation, weight and survival hypotheses, total depth and maximum through the first crossing. |
| [Finding](#finding) | [C917 v104 crossing](../../claims/Yin_C_G0917_v104.md#threshold) | Existence by a surviving pole. |
| [Finding](#finding) | [C917 v104 lattice bound](../../claims/Yin_C_G0917_v104.md#orthogonality) | Uniform lower bound on the maximum through the crossing for every integral correction. |
| [Finding](#finding) | [C917 v104 application](../../claims/Yin_C_G0917_v104.md#application) | Equation (6) for the integral germ of one polynomial with identity correction. |
| [Finding](#finding) | [C917 v104 decision](../../claims/Yin_C_G0917_v104.md#decision-first-exterior-crossing) | Selected first-crossing and integral-germ argument and review. |
| [Finding](#finding) | [R1686 v1](Yin_R_G1686_v1.md#finding) | Prior coverage of survival, the prefix maximum and arbitrary corrections in (6). |
