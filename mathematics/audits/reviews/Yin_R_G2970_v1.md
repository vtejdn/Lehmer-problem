---
author: Yin
---

# Independent review of the order-two Mahler gap in C1004 v1

## Finding

At 2026-12-30T22:52 UTC I found no gap in the full argument of [C1004 v1](../../claims/Yin_C_G1004_v1.md#statement) for each fixed coefficient degree \(h\), including the reciprocal sums and the bound on the coupling parameter.
I reviewed the working file with SHA-256 `8851D4665C201890E223A2FCE28E6074E4E85D38E2858ECB31DC1CE03E012EAE`.
Sheng Yin is the record author.
I acted as a separate Codex reviewer in a fresh context and had no role in developing the proof.
The assignment supplied the fixed candidate, review questions and project context.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment sections excluded.
Only then did I check the input decisions, relevant prior findings, source evidence and the stated context.
I received no proof-development dialogue or author defense.

### Reduction and integer coefficients

Failure of a gap at fixed \(h\) gives a sequence with \(0<m(P)\to0\).
The coefficient bound gives a finite set at bounded degree, so the degrees tend to infinity.
At a repeated root \(\xi\) of multiplicity \(e\), writing \(P=(z-\xi)^e W\) gives leading local coefficient \(\xi^2 e(e-1)W(\xi)\ne0\) in \(\theta^2P\), since \(P(0)=\varepsilon\).
Only the term with \(A\) can contribute at order \(e-2\), so every repeated root lies among at most \(h\) distinct zeros of \(A\).
Removing the full multiplicities respects rational conjugacy and inversion.
Gauss's lemma over the integers gives monic integral factors, since the positive leading coefficients of their primitive representatives must multiply to one.
Their constant terms are units and each reversed factor has its own sign.
Each repeated irreducible factor has degree at most \(h\) and nonnegative measure bounded by \(m(P)\).
Finiteness in these degrees forces all such measures to vanish eventually, regardless of the multiplicities.
The remaining squarefree factor therefore still has measure tending to zero through positive values and degree tending to infinity.
Conjugating \(\theta\) by multiplication by \(G\) gives \(\theta+H\), whose square contributes \(2H\theta+zH'+H^2\) beyond \(\theta^2\).
The identity \(V^2\theta H=V\theta U-U\theta V\) shows that clearing denominators by \(V^2\) gives three polynomial coefficients of degrees at most \(3h\) with \(V^2A\ne0\), including \(G=1\).

Inversion of the root list gives \(t_j=-\sum_i\alpha_i^{-j}=-\sum_i\alpha_i^j\), and the unit constant term gives integrality of the Taylor coefficients.
For points on opposite sides of the circle the reflected distance comparison is an equality by division by the exterior modulus.
On the same side the difference of squared moduli is \(|1-w_i\overline{w_j}|^2-|w_i-w_j|^2=(1-|w_i|^2)(1-|w_j|^2)\).
For \(x=w_i\overline{w_j}\), smoothing gives \(|1-\rho x|^2-\rho|1-x|^2=(1-\rho)(1-\rho|x|^2)\ge0\).
The ordered off-diagonal distances multiply to the absolute nonzero integer discriminant, and the ordered denominator cost is exactly \(2(N-1)\mu\).
Absolute convergence for \(\rho<1\) justifies summation, with diagonal cost at most \(N\log N\).
Restoring exterior powers costs at most \(2j\mu e^{j\mu}\) in degree \(j\).
The sum \(\sum_{j=1}^M|t_j|\) is bounded by
\[
 O\left(M^{3/2}\sqrt{N\log N}\,\rho^{-M/2}+M^2\mu e^{M\mu}\right).
\]
Here \(M/\log N\to\infty\), \(M\le(\log N)^2\) and \(M\mu\le\sqrt{\mu}\log N\), giving (4).

### Normalization and the recurrence

After scaling to \(\|A\|=1\), truncation at zero gives \(\|C\|\le2L^2+\|B\|L\).
In the nonnegative powers at infinity only indices up to \(d\) can enter from the negative tail, including its square.
The constant part of \(T\) there is \(N\), so the coefficient polynomial to bound is \(ND+C\) with \(D=B+NA\).
Adding the two estimates gives \(N\|D\|\le4L^2+2NL+2L\|B\|\), which yields (6) since \(2L=o(N)\).
In the truncated algebra both \(AT\) and \(C/N\) have norm \(O(L)\) and their difference has norm \(O(L^2/N)\).
The second substitution therefore costs \(O(L^3/N^2)\), and \(A^2\theta T/N\) costs at most \(ML/N\).
Both bounds are \(N^{-1/2+o(1)}\) or smaller.
This proves the small tail beyond \(2d\) without dividing by \(A(0)\).

The smallest and largest indices tested by the shifted columns are \(b+1\) and \(M\).
The shifts of \(z^b A(1/z)^2\) remain independent even if coefficients at either end vanish.
The maximum absolute determinant over coordinate completions has a positive minimum on the normalized compact set.
Thus \(b+1\) small columns against \(b\) columns bounded by \(L\) give the uniform exponent \(-1/2+o(1)\) for every maximal minor.
Integrality forces rank at most \(r\) over the rationals.

For the last nonzero kernel index \(u\), the actual agreement of \(ET\) with its truncation extends through \(u+M-r\).
Since \(E(0)\ne0\), formal division by \(E\) gives (8), including the case \(u=0\) with \(R=0\).
Since \(\theta\) preserves the order bound, the cleared Riccati residual has order at least \(M-r+1\) and degree at most \(d+2r\).
It vanishes identically for large \(N\).
The residue of \(T\) at each simple root \(\alpha\) is \(\alpha\ne0\), so \(R\) cannot equal \(T\).

### The denominator and the reversed equation

For \(s>0\), subtracting the first \(r+1\) Taylor terms from \(R\) preserves coprimality of the resulting numerator with \(J\).
Dividing by \(z^{r+1}\) leaves a proper fraction with the same reduced denominator because \(J(0)=1\).
A shorter recurrence starting at zero would clear that denominator with a polynomial of degree less than \(s\).
A kernel vector of \(H_0\) would give just such a recurrence since the first \(s\) vanishing combinations propagate by (9).
The column shift sends \(H_a\) to \(H_{a+1}=H_aK\), with last column determined by \((-j_s,\ldots,-j_1)\).
Both required blocks lie within the integral range by \(r+1+m_0+2s-2\le M-r\).
Taking the determinant of \(H_0(XI-K^{m_0})\) gives (10) with algebraic multiplicities even for a nondiagonalizable \(K\).

Minimality of \(a\) makes \(a\chi_K\) primitive.
Multiplication by this polynomial modulo \(t^l-X\) has determinant \(\pm a^l\prod_i(X-\xi_i^l)\) by splitting over characteristic zero.
After reduction modulo any prime the module is free over \(\mathbb F_p[X]\) and its ring identifies with \(\mathbb F_p[t]\) by \(X=t^l\).
Multiplication by the nonzero reduction is injective and stays injective after localization.
This proves primitivity even when \(p\mid l\) or powered eigenvalues coincide.
Consequently \(a^{m_0}\mid\Delta\), and \(m_0/\log N\to\infty\) together with \(1\le|\Delta|\le s!L^s\) forces \(a=1\) eventually.
The cofactor bound on \(H_0^{-1}H_{m_0}\) gives \(\max_i|\xi_i|\le1+o(1)\).
Bounded degree and integrality leave finitely many characteristic polynomials, so eventually every root has modulus at most one.
The nonzero integer constant term forces equality for every root.
The same determinant calculation on all powers gives a finite union of possible powered roots and hence torsion.
This covers repeated roots of \(J\), and \(J=1\) needs no Hankel block.

Reversal changes the sign of \(\theta\) on composition with inversion, so \(\theta(N-Y^\iota)=(\theta Y)^\iota\).
Expanding \((N-Z)^2\) gives precisely (11) with the common reversal length \(d\).
Eliminating the quadratic and derivative terms at \(T\) forces the linear coefficient of degree at most \(2d\) to vanish at all \(N\) poles, and then the constant coefficient vanishes identically.
Thus \(S=N-R^\iota\) solves (5) and has reduced degrees at most \(r\).
Every denominator in the finite list is nonzero at both \(2\) and \(1/2\), while \(F=JR\) through degree \(r\) has norm \(O_d(L)\).
The resulting \(o(N)\) bound on the sum of the two absolute values excludes \(R=S\).

### Orders, residues and reciprocal sums

Subtracting two Riccati equations cancels \(C\) and gives the displayed difference identity over \(\mathbb C(z)\).
In \(U\) the two terms involving \(B/A\) cancel, leaving \(\theta U/U=R\).
The three solutions are distinct, so both rational summands are nonzero.
Direct inversion gives \(V=\varepsilon z^N U^\iota\) and \(U+V=P\).
At zero, \(\operatorname{ord}_0 U=R(0)=0\).
At a finite nonzero point \(\zeta\) the residue of \(R\) is \(\zeta e_\zeta\), where \(e_\zeta=\operatorname{ord}_\zeta U\).
Every nonzero signed order thus gives a genuine simple pole and is supported at a root of unity.

Rational coefficients pair these signed orders under inversion, and \(\operatorname{ord}_0 U^\iota=-w\).
The quotient \(z^w U^\iota/U\) has no finite zero or pole, so it is constant and inversion forces its square to be one.
Writing \(q=N-w\) and \(\eta=\varepsilon\sigma\) gives \(P=U(1+\eta z^q)\).
A negative \(q\) gives a pole at zero, and \(q=0\) gives either the zero polynomial or \(T=R\).
For \(q>0\) the exact identities are
\[
 U(0)=P(0)=\varepsilon,\qquad
 \operatorname{ord}_0 V=q,\qquad
 T-R=\frac{q\eta z^q}{1+\eta z^q},\qquad
 \operatorname{ord}_0(T-R)=q.
\]
Cancellation of poles of the rational summand can leave only roots of unity, contradicting positive measure for monic \(P\).
An extra monomial shifts \(\theta\) by its exponent and preserves measure.
A scalar making a monic polynomial integral is a nonzero integer under the stated hypotheses, so \(\delta_h\le\log 2\) suffices for the scalar extension.

For the polynomial sum, \(Y(0)=0\) and \(Z(0)=N-\deg Q>0\) ensure \(H\ne0\).
The logarithmic derivative of \(Y-Z=H/D\) gives exactly the signs of \(b_0\), and subtraction verifies the equation for \(Z\).
The products \(DHb_0\) and \(D^2Hc_0\) have degrees at most \(4s\) and \(6s\) respectively, and the leading coefficient \(D^2H\) is nonzero.
Multiplying \(P\) by \(\varepsilon\) restores monicity and preserves reversal and measure.
For \(Q=1\) the equation reduces to \(\theta^2P-N\theta P=0\).

For \(Q=(1-\lambda z^k)A_0\), reversal gives \(z^\ell(z^k-\lambda)R_{D_0}A_0\) exactly.
The \(k\) simple interior roots are disjoint from the zeros of \(A_0\).
The sign at one and monicity give a real root above one.
In C980 v1 the two disk maps vanish at zero and have unit boundary modulus by reality and stability of \(A_0\).
The two weighted squares for either map \(u\) sum to \(2\lambda-2\Re u=e^\tau|1-e^{-\tau}u|^2\).
Cauchy–Schwarz and the zero boundary means of the log moduli of three zero-free functions give the upper bound \(\tau\) for the whole polynomial.
Combining this with (15) yields \(\lambda\ge\cosh\delta_{6s}\) when \(P\) itself is integral.
Scaling by a nonunit adds its logarithmic cost, and discarding a factor preserves the bound on the retained factor when the discarded measure is zero.

### Source evidence and scope

I found adequate source evidence for the stated uses in the cited local inspections.
I accepted Den09 v1, Section 1, for the total natural logarithm including leading coefficient, multiplicities and integrable boundary zeros, and Hun74, Lemma III.6.11, for the primitive product rule over \(\mathbb Z\).
For C980 v1 I used the centered corollary (1.2) of Hay59 in the TIFR electronic edition, with the display issue documented in its audit.
The zero-free functions \(A_0,1-e^{-\tau}u,1-e^{-\tau}v\) are analytic near the closed disk and each has center value one.
Smy08 v2, page 322, supplies the Kronecker attribution with the multiplicity qualification recorded locally.
The finite-powers argument establishes the required conclusion here.
The selected decision in C345 v359 is open, and the citation serves only as a comparison.
The primitivity proof above uses no injectivity of powering on the roots.
I checked the relevant coverage of [R2682](Yin_R_G2682_v1.md#finding), [R2954](Yin_R_G2954_v1.md#finding), [R2963](Yin_R_G2963_v1.md#finding) and [R2967](Yin_R_G2967_v1.md#finding) after my own first findings.
I did not reopen the original publications or independently audit their proofs.

For the comparison in C1003 v5, substituting \((X-a)^n\) in the signed convolution formula multiplies the coefficient of index \(j\) in the other input by \(\binom{n-j}{i}(-a)^i\) at index \(i+j\).
Summing over \(i\) gives translation by \(a\), including the identity at \(a=0\).
The finite free gap has two nonscalar inputs and supplies no premise here.
The [individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) and [S71 test](../../strategies/Yin_S_G0071.md#mechanism) identify the context.
The number of determinant columns and the recurrence degree depend on \(h\).
The [remaining issue](../../strategies/Yin_S_G0071.md#extent) concerns constraints for unrestricted records.
This finding covers only the fixed intermediate Claim and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1004_v1.md#origin) | I checked the relation of the two-summand question to the differential equation. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G1004_v1.md#statement) | I checked the quantifiers, signs, total measure, unrestricted coefficient sizes and scalar extension. |
| [Finding](#finding) | [Repeated roots](../../claims/Yin_C_G1004_v1.md#reduction) | I checked complete removal of repeated classes, the retained measure and the degree bound after conjugation. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G1004_v1.md#moments) | I checked integrality, reflection, the discriminant, radial costs and uniformity through the growing cutoff. |
| [Finding](#finding) | [Two expansions](../../claims/Yin_C_G1004_v1.md#bounds) | I checked the common scaling, both endpoint estimates and the second substitution in (7). |
| [Finding](#finding) | [Integer minors](../../claims/Yin_C_G1004_v1.md#rank) | I checked all column indices, uniform completion and the determinant exponent. |
| [Finding](#finding) | [Rational solution](../../claims/Yin_C_G1004_v1.md#series) | I checked the rational kernel, initial agreement, exact Riccati identity and pole count. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G1004_v1.md#poles) | I checked minimality, the Hankel shift, primitivity at every prime and the finite list of torsion poles. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G1004_v1.md#reverse) | I checked (11), equality after normalization and pairwise distinctness of the three solutions. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G1004_v1.md#recovery) | I checked the signed reciprocal identity, residues, exact orders, cancellations and the monomial shift. |
| [Finding](#finding) | [Polynomial sums](../../claims/Yin_C_G1004_v1.md#sums) | I checked the common equation, degree bound, both signs and the constant summand. |
| [Finding](#finding) | [Stable factor](../../claims/Yin_C_G1004_v1.md#stable) | I checked the exact reversal, disjoint roots, integral hypothesis and both bounds for the whole sum. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1004_v1.md#limits) | I checked the factor restriction, scalar translation and dependence on the coefficient degree. |
| [Finding](#finding) | [C904 v341](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the pointwise reflection and smoothing inequalities independently of embedding averages. |
| [Finding](#finding) | [C1003 v2](../../claims/Yin_C_G1003_v2.md#integer) | I checked the ordered discriminant calculation and its adaptation to a squarefree list with growing indices. |
| [Finding](#finding) | [C345 v359](../../claims/Yin_C_G0345_v359.md#powers) | I compared primitive power polynomials and checked that no open conclusion is required. |
| [Finding](#finding) | [C980 v1](../../claims/Yin_C_G0980_v1.md#construction) | I checked the hypotheses, factorization and whole-polynomial bound in (1) and (2). |
| [Finding](#finding) | [C1003 v5](../../claims/Yin_C_G1003_v5.md#statement) | I checked the nonscalar hypotheses and the translation comparison using (1). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the root formula, natural logarithm, scalar, repetitions and circle zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content identity in Lemma III.6.11 and its monic consequence. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the page 322 attribution for roots of unity with multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen means for the three zero-free functions in C980 v1. |
| [Finding](#finding) | [MSS15 U001](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked Definition 1.1 in the v2 preprint for the scalar comparison alone. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted quantifiers solely to delimit this intermediate result. |
