---
author: Yin
---

# Cancellation and the height of the arithmetic mean in C979 v10

## Finding

At 2026-12-30T07:48 UTC I found the full [C979 v10 argument](../../claims/Yin_C_G0979_v10.md#statement) valid under its stated hypotheses, including (A)–(C), (5)–(7) and the separate family in (11).
I checked the entire working file with SHA-256 `355674734161CA66CC8E4CEFFE043C8FDD525E3C03677E5480901BFFB9F41589`.
Along shrinking strict records the proof forces divergence of the third measure for bounded \(\sigma\) and gives a necessary concentration condition for a bounded subsequence in general.
Divergence for arbitrary placements remains open.
This finding concerns an intermediate Claim and makes no Task or adoption decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in proof development or repair.
I received the fixed input, assignment, objective and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories and the earlier construction verdict withheld.
I then checked the origin, the applicable fixed decisions, review evidence and local source records.
I used C979 v7 for the construction and checked its fixed interval result as context only.

### The pair and the pole grid

The polynomial measure uses natural logarithms and probability arclength, includes the leading coefficient and counts multiplicities.
Each circle zero or pole contributes at most an integrable logarithmic singularity.
Subtracting the polynomial integrals gives a well-defined signed \(m(F/G)\) invariant under common multiplication.
In particular \(m(R)=0\), and the maximum identity gives \(h=\mu+\|\log|R|\|_1/2\).

Positive measure and irreducibility exclude torsion roots, and inversion therefore pairs the roots without fixed points.
The degree is even, so \(P_-\) remains monic and reciprocal.
Distinct embeddings agreeing on any positive power would agree on the whole field, excluding every torsion ratio of distinct roots and separating \(P\) from \(P_-\).
Successive division by unit series determines each integral \(a_j\) by the negative residual coefficient.
For either sign \(\epsilon_j\), divisibility by \(1+\epsilon_j X^j\) follows from \(2j\mid M_j\).
The two leading signs multiply to one in \(D_j\), and reversal changes the signs of both \(1-X^{M_j}\) and \(b_j^{\epsilon_j}\) after accounting for the degree.
Cancelling \(1+X^j\) modulo two gives \(D_j\equiv1+X^{M_j}\), proving integrality of \(C\).
Root orders on the two cofactor sides have 2-adic valuations four and at most three respectively, even across coincident placements.
This gives coprimality of \(A,B\), hence of each with \(C\), and gives the common degree, endpoint coefficients, reciprocity and the two measures in (2).
Dividing the products gives \(R=WU_NE\) with the absolute multiplicities in \(E\).
The indices \(2,4\) ensure \(\mathcal M\ne\varnothing\).

Each distinct placement contributes at most \(2M\) points to the radical, in addition to at most \(2d\) points from the input pair.
Gauss's lemma over \(\mathbb Z\) makes the monic rational factors of the monic product integral by clearing contents and comparing leading coefficients.
Thus \(\Delta\) and its quotient by the monic grid polynomial are integral.
The simple disjoint input roots give \(m(\Delta)=2\mu\), and discarding repeated factors always gives \(m(\Delta)\le2\mu\) here.
In the logarithmic derivative, a pole of order \(a\) of \(R\) contributes \(-aX/(X-\zeta)\).
Consequently \(H_f\) has degree at most \(\delta\), and the simple radical factor on the grid gives
\[
 H_f(\zeta)=-a(\zeta)M_*\zeta^{M_*}\Delta_0(\zeta)
            =a(\zeta)M_*\Delta_0(\zeta)\ne0 .
\]
Extra coincidences only increase \(a(\zeta)\ge u_{M_*}\).
Evaluation at the distinct grid roots diagonalizes multiplication by \(\Delta_0\) in the complexified free integer quotient, giving a nonzero integral determinant.
The grid mean of \(\log|H_f|\) is therefore at least \(\log(M_*u_{M_*})\).
Each root \(\beta\) contributes at most \(\log^+|\beta|+\log(2)/M_*\) by the product \(|1+\beta^{M_*}|\), with the contribution at zero interpreted by continuity.
Including the leading term and subtracting \(m(\Delta)\) proves (B) for the signed measure of the nonzero \(f\).

### The loss and the projection

For each of \(B/A,B/C,C/A\) the weights \(1,-1\) repeated on the roots have absolute sum \(2D\).
The integral step in C917 v96 works at scale \(D>0\) independently of the order of contact.
Indeed the kernel \(J(w)=(1+w)/(1-w)\) gives the summand \((1-J(X/\rho))/2\) for \(|\rho|\ge1\) and \((1+\overline{J(\bar\rho X)})/2\) on the circle for \(|\rho|<1\).
Grouping by sign and range and separating the constant gives five groups of nonnegative real part before the outside signs and conjugations.
Their center values after scaling sum to at most \(2D/D\).
For these groups \(Z_i\), the bound \(1+5\sum_i|Z_i|^2\le\prod_i|1+\sqrt5 Z_i|^2\), Jensen and concavity give \(K_0=5\log(1+2/\sqrt5)\) as the upper bound per integral.
Each factor on the right is free of zeros and poles in the open disk, and boundary poles allow the same logarithmic integration.

Differentiating \(C/A=(1+R)/2\) and \(B/C=2R/(1+R)\) gives \(g_2=Rf/(1+R)\) and \(g_1=f/(1+R)\).
Division by \(f\) is legitimate almost everywhere by the grid calculation.
Since \(\int\log^-|f/D|=\log D-m(f)+\int\log^+|f/D|\), the upper bound for \(\Lambda\) costs at most \(\log D-m(f)+3K_0\).
The numerator in its definition dominates one, and integrating the logarithm before taking its positive part gives \(h-\log2-m(C)\).
These facts and (B) prove (C).

Negation inverts \(U_N\), the shifts by \(1/4\) and \(1/8\) invert \(b_2\) and \(b_4\) respectively, and every eighth rotation fixes \(E\).
Thus the average projects onto \(G\) with \(\|G\|_1\le2(h-\mu)\).
Subtracting the half-period shift of the binomial logarithm doubles just the odd cosine terms in \(L^2\).
Each positive frequency in (9) receives only negative contributions when present, including \(-u_M\) at \(M\).
It follows that \(u_M\le2h\).
Using \(d<M_*\) and \(u_{M_*}\ge1\) gives \(D/(M_*u_{M_*})\le1+2h\sigma\) and \(\delta/M_*\le2+2\sigma\).
Since \(\sigma\ge1\), the logarithm of the first upper bound is at most \(\log\sigma+\log(1+2h)\le\sigma+h/2+O(1)\).
Absorbing \(h/2\) in (C) proves (A) with absolute constants.

### The fourth moment and growth

Reality and both signs of the selected frequencies give \(\|G\|_2^2\ge2\|u\|_2^2\).
For a sum \(a=M+M'\), a larger summand belongs to \([a/2,a)\), which meets at most two half-open dyadic intervals, including at a power of two.
There are at most \(2s\) choices there and two positions, with possible overcount at equality.
Cauchy–Schwarz on at most \(4s\) ordered representations and Parseval for \(p^2\) give \(\|p\|_4^4\le4s\|u\|_2^4\).

The odd dilations through \(K=k^2\) cost \(O(\log(2k))\|p\|_4\) by invariance of probability arclength.
For each placement the block \(Y<n\le2Y\) has bounded supremum and squared \(L^2\) norm \(O(1/Y)\), giving \(L^4\) norm \(O(Y^{-1/4})\).
The dyadic sum converges in \(L^4\) to the same tail as in \(L^2\).
Its weighted cost is \(O(\lambda K^{-1/4})=O(\|u\|_2)\) since \(\lambda\le\sqrt{k}\|u\|_2\), also for \(k=1\).
Hölder gives \(\|G\|_2^3\le\|G\|_1\|G\|_4^2\), so cancellation of \(\|u\|_2^2>0\) gives the upper bound in (5).
Integrality gives \(\sum u_M^2\ge\lambda\).

The records in C933 v35 minimize over all nonzero integer competitors through their degree.
Below \(\log2\), removing zero roots and factoring exclude a vanishing constant and reducibility by strict decrease, and the constant has modulus one.
Smyth's strict threshold gives reciprocity eventually, hence constant one.
For \(L=\mathbb Q(\alpha^n)\) the extensions of any one embedding of \(L\) give equal moduli on \(\alpha\).
Thus the relative norm \(\gamma\) satisfies \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\), where the last measure is that of its monic minimal polynomial.
A degree drop would give a lower-degree positive competitor even at equality.

For \(Z=P/1\) the nonempty list of inverse roots has trivial torsion stabilizer by the embedding argument.
At rotation order two the sole primitive rotation gives the reduced pair \(P,P_-\), so \(D_2=2d\) and \(M_2=2\mu\) in C979 v5.
Equation (2) there is uniform in \(N\) and charges only odd indices strictly below \(N\), unaffected by the subtraction at \(N\).
Its left side is at most \(N(2+\lambda)\), so divergence of \(\Psi(\log(1/(2\mu)))\) forces \(\lambda\to\infty\).

Every primitive sixteenth root \(\xi\) satisfies \(\xi^M=-1\) at all placements.
The factors are simple there before taking powers, \(P(\xi)B(\xi)\ne0\), and the pole order is exactly \(\lambda\).
This pole proves that the integer pair \((B,A)\) has nonconstant quotient, and the identity change of rows gives height \(h\) in C147 v293 and v310.
Their common multiplier \(T\) gives integral products with \(\log(2s_*)\ll e^{8h}\) for the union of the two supports.
Regularity of \(TB\) forces regularity of \(T\) at \(\xi\), so \(TA\) vanishes to order at least \(\lambda\).
The first \(v\) Euler derivatives starting at order zero on distinct exponents \(e_j\) give a Vandermonde matrix times the invertible diagonal matrix with entries \(\xi^{e_j}\).
This gives \(\lambda<s_*\), hence \(h\to\infty\), and (A) yields (6).

On a subsequence with \(m(C)\) bounded, the terms independent of \(\sigma\) in (A) are eventually absorbed using \(h\to\infty\).
Only the onset depends on the subsequence bound.
For \(2^b\le M_*<2^{b+1}\) the last interval contributes at most \(sM_*\), and the earlier ones at most \(s(2^{b+1}-2)\le2sM_*\).
Thus \(h\ll\sigma\le3s\), and (5) with \(k\le\lambda\) gives \(\sqrt\lambda\ll s^{3/2}\log^2(2\lambda)\), exactly (7) after taking the power \(2/3\).

### The separate family and the open estimate

For \(r\ge2\) reflection preserves the odd progression, and the signs at zero and one give an interior positive root with an exterior reciprocal.
Multiplication by \(1-X^2\) telescopes to (12), with last odd exponent \(8r+1\).
The six-term coefficient bound gives \(m(F_r)\le\log6\), and DS17 applies to the actual nonzero integral \(F_r\) of positive measure, giving \(m(P_r)=m(F_r)\ge\eta_6>0\).
The example requires neither irreducibility nor preservation of power degrees.

A common root of \(P_r,P_{r,-}\) would have \(z^{12r}=-1\) and \(z^{4r}=1\), which are incompatible.
At order \(m\) divisible by four, \(1+m/2\) is odd and coprime to every odd divisor of \(m\), so conjugacy would make \(-z\) a root as well.
The values at \(\pm1\) exclude orders one and two.
For the remaining orders \(n,2n\) with \(n>1\) odd, \(w=e(1/n)\) and \(-w\) are primitive of the respective orders.
Substitution of \(\varepsilon w\) into (12) gives the asserted sign and the powers \(3t,t+1,t\) for the centered residue of \(4r\).
The sine bound yields \(4|t|\le8\pi\), hence \(|t|\le6\).
The Laurent polynomials have constant coefficient one for \(t>0\), two for \(t=0\) and lowest coefficient one at \(3t\) for \(t<0\).
Their torsion orders form a finite list independent of \(r,q\).
Taking arbitrarily large common multiples \(r\) forces \(n\mid r\) for any such root, so \(t=0\) would give \(w^2=1\), a contradiction.

The square of the odd sum is even, and \(3(4r+1)>N\) and \(12r+4r+1>N\) exclude every further odd contribution to \(\log P_r\) through \(N\).
The divisor identity then gives precisely the indicated odd \(a_j\) because no proper odd multiple of an occupied index occurs by \(N\).
In particular \(c_N=-1\).
For every positive odd \(q\) the bases before multiplication by \(8q\) are the odd progression from \(4r-1\) through \(8r+1\) and the separate \(N\).
They give distinct placements satisfying (1), including \(2j\mid M_j\) at \(2,4\), and \(k=\lambda=2r+3\), \(M_*=8qN\).
For the selected \(r\) the disjoint input roots avoid all cofactor roots.
The parity, degree and coprimality checks therefore apply directly, and (B) and (C) use only the radical inequality and the integral pair estimates here.

In (13) the geometric sum bound integrates to \(1+\log b\) by splitting at \(1/(2b)\), also for \(b=1\).
The dilation \(nv\) preserves the measure for every positive integer \(nv\).
The truncated harmonic sum costs \(O(\log(2b))\), and the \(b\) tails each have \(L^2\) norm \(O(1/b)\).
The two progressions have lengths \(2r,2r+2\), the isolated factors have bounded cost and \(\|\log|F_r|\|_1\le2\log6\) by its nonnegative mean and pointwise upper bound.
The even multiplier cancels in \(P_{r,-}/P_r\), giving the stated \(4\log6\) bound and then \(h\ll\log^2(2r)\) uniformly in \(q\).

The grids in the radical have total incidence \(8q\sum_{a\in\mathcal I_r}a\gg qr^2\).
Division by a common point bounds each intersection by \(8q\gcd(a,b)\).
Summing all common divisors bounds the second moment by \(8q\sum_{j\le8r}j\lfloor8r/j\rfloor^2\ll qr^2\log(2r)\).
Cauchy–Schwarz and division by \(8qN\) give the last bound of (11).
Thus \(\delta/(M_*(1+h))\gg r/\log^3(2r)\) on this family outside the shrinking test.
The calculation measures the error allowed by the grid bound and leaves the actual size of \(\Lambda\) undetermined.
On shrinking records the proposed uniform saving in \(\log D-m(f)\) would give \(m(C)\ge\varepsilon h-O(1)\) by (C), sufficient by (6).
The proof leaves that saving unresolved for unbounded \(\sigma\).

### Evidence and limits

I checked the selected input decisions and the applicability of the cited mathematical passages.
The pre-assessment texts ending in one LF for C979 v7 and v5, C933 v35, C917 v22 and C147 v293 and v310 match the respective digests in R2825, R2681, R1890, R2518, R2523 and R2554.
I used prior coverage at the indicated input interfaces and checked the deductions in v10 independently.
I checked the five-group estimate and the Fourier, moment and multiplicity arguments directly.
I accept the stated external inputs at the editions and passages in the linked local inspections.
The total measure convention avoids the separate normalized-height issue in Den09.
I found no missing source support for these uses.
This review includes no fresh inspection of the original external proofs or recursive audit of every earlier project theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0979_v10.md#origin) | I checked the scope of the earlier interval conclusion and the new placement condition. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0979_v10.md#statement) | I checked all hypotheses, normalizations, quantifiers, (1)–(7), (A)–(C) and the scope of the example. |
| [Finding](#finding) | [Pole grid](../../claims/Yin_C_G0979_v10.md#grid) | I checked the radical, multiplicities, integrality, determinant and logarithmic average in (B). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0979_v10.md#loss) | The three scaled integrals, signed negative part and exact height identity give (C). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0979_v10.md#projection) | I checked the rotations, Fourier signs, (8)–(9) and the absorption in (A). |
| [Finding](#finding) | [Fourth moment](../../claims/Yin_C_G0979_v10.md#moment) | I checked (10), the representation count, both norms of each block, summation and (5). |
| [Finding](#finding) | [Shrinking records](../../claims/Yin_C_G0979_v10.md#growth) | I checked both growth arguments, the common pole, uniform constants, (6) and (7). |
| [Finding](#finding) | [Dense family](../../claims/Yin_C_G0979_v10.md#family) | I checked the quantifiers, reciprocity, (12) and both measure bounds in (11). |
| [Finding](#finding) | [Exclusion of torsion](../../claims/Yin_C_G0979_v10.md#torsion) | I checked the disjoint roots, conjugacy, centered residue, finite list and common multiples. |
| [Finding](#finding) | [Example placements](../../claims/Yin_C_G0979_v10.md#indices) | I checked the Euler signs, all divisibilities, multiplicities and the reduced hypotheses used for (B) and (C). |
| [Finding](#finding) | [Progressions and grids](../../claims/Yin_C_G0979_v10.md#costs) | I checked (13), the uniform height bound, intersection counts and the radical estimate in (11). |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G0979_v10.md#limits) | I checked the comparison with the error term and the sufficient implication on shrinking records. |
| [Finding](#finding) | [C979 v7 hypotheses](../../claims/Yin_C_G0979_v7.md#statement) | I compared the prescribed odd order and the range of its earlier conclusion (6). |
| [Finding](#finding) | [C979 v7 construction](../../claims/Yin_C_G0979_v7.md#construction) | I checked (7)–(9) for both signs and coincident placements and isolated the algebra used for the example. |
| [Finding](#finding) | [C979 v7 factorization](../../claims/Yin_C_G0979_v7.md#orders) | Equation (10) gives the quotient and the inversion used by the projection. |
| [Finding](#finding) | [C979 v7 interval](../../claims/Yin_C_G0979_v7.md#window) | The earlier divergence result assumes a fixed range for the signed indices. |
| [Finding](#finding) | [C979 v7 unrestricted choices](../../claims/Yin_C_G0979_v7.md#placements) | I checked the range of the earlier test as context for the open case. |
| [Finding](#finding) | [C979 v7 decision](../../claims/Yin_C_G0979_v7.md#decision-arbitrary-contact-and-a-fixed-range) | I checked the scope selected for the fixed construction after forming my findings. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Successive unit division gives the unique integral Euler exponents used in both constructions. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked (1) for the integral pair with both measures equal. |
| [Finding](#finding) | [C917 v96](../../claims/Yin_C_G0917_v96.md#ranks) | I checked the integral within the proof of (7) for arbitrary positive scale and weighted degree twice that scale. |
| [Finding](#finding) | [C917 v94](../../claims/Yin_C_G0917_v94.md#green) | The proof of (7) gives the sharper concavity constant for signed repeated factors. |
| [Finding](#finding) | [C917 v79](../../claims/Yin_C_G0917_v79.md#actual) | I checked both kernel formulas underlying the five groups and the treatment of circle poles. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | I checked the probability normalization and the limiting Fourier coefficients of the single binomial. |
| [Finding](#finding) | [C147 v134](../../claims/Yin_C_G0147_v134.md#scales) | I compared the fourth moment method in (1) with the direct positive multiplicity argument in v10. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality in (9), unit and reciprocity thresholds and descent of every power by the relative norm. |
| [Finding](#finding) | [C979 v5](../../claims/Yin_C_G0979_v5.md#statement) | I checked (2) at rotation order two with the full reduced degrees, two measures and odd indices below the cutoff. |
| [Finding](#finding) | [C979 v5 deletion](../../claims/Yin_C_G0979_v5.md#sparse) | Removing the earlier Euler factors preserves the rotation cost and gives the uniform inequality used in (6). |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked the support estimate (8) at the identity change of rows and its absolute constant. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | Equation (4) specifies the nonconstant integral pair, common rational multiplier and union of supports. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#multiplicity) | I checked the Euler derivative argument at a nonzero point independently of the resultant bounds. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv 0905.0604v1, pages 1–2, supplies the normalized integral and one-variable root convention. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pages 162–163, supplies multiplicativity of content for the monic factor argument. |
| [Finding](#finding) | [DS17](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 of arXiv 1606.04376v2, page 2, isolates zero for at most six terms without any degree or irreducibility condition. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Theorem 5.10 in the Kea Books edition, pages 83–84, gives conjugacy at each primitive order over the rationals. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The strict multiplicative threshold on page 169 applies to the monic irreducible record in C933 v35. |
| [Finding](#finding) | [R2825](Yin_R_G2825_v1.md#finding) | I checked coverage of the v7 construction, factorization and interval restriction after the initial review. |
| [Finding](#finding) | [R2681](Yin_R_G2681_v1.md#finding) | I checked coverage of the uniform estimate (2) of C979 v5 and the deletion proof. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the reviewed reduction to power-preserving records in C933 v35. |
| [Finding](#finding) | [R2518](Yin_R_G2518_v1.md#finding) | I checked coverage of the current integral recursion in C917 v22. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I checked coverage of the common multiplier and support convention in C147 v293. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of the improved support bound and retention of integral products in C147 v310. |
| [Finding](#finding) | [R1647](Yin_R_G1647_v1.md#finding) | I compared the kernel signs and constant in the review of C917 v94. |
| [Finding](#finding) | [R1649](Yin_R_G1649_v1.md#finding) | I checked the scale covered by the integral calculation in C917 v96. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited scope of the resumed individual work. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the conditional conclusion with the unrestricted total measure objective. |
