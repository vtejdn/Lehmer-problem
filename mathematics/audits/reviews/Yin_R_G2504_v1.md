---
author: Yin
---

# Finite extraction, positive measure and exact realization at all large scales

<a id="finding"></a>
## Finding on C909 v14

At 2026-12-28T12:27 UTC I found the full argument of [C909 v14](../../claims/Yin_C_G0909_v14.md#test) valid at its stated scope.
The finite test recovers a polynomial of positive logarithmic measure from the integer prefix alone.
Exact realization of the prescribed list follows under the separate eventual hypothesis.
Neither the construction of a family passing the test with vanishing normalized cost nor a uniform lower bound for all such data is established.

I reviewed the argument for Yin in an isolated agent context without participating in its development.
I formed and reported my first findings from the candidate and the necessary mathematical passages before consulting assessments, prior reviews or strategy comparisons.
I then checked the input selections, comparisons and recorded source evidence.
I verified that the only intervening change added the Fatou attribution in the degree argument and checked that attribution.
The reviewed file before adoption has SHA-256 `5B0E6820EA8FCC2D8EB0261607BF0290745E489FF4555BBBF6EAD8655A192A51`.

### Determinant and recovery

Conjugation invariance makes the coordinates real, and the divisor convolution of \(1/a\) and \(\mu_{\rm M}(a)/a\) is the identity.
The coefficients of \(\log B\) are \(-r_j\), so adding \(H\) gives the finite Euler product through \(2n-1\), including for negative exponents.
Both reciprocal prefixes are integral, and the change of columns by \(T^{-1}\) preserves the Gram determinant.
The sum of squares of the minors of order \(D\) of the integral matrix \(W\) gives \(\prod s_i^2\ge1\) by Cauchy–Binet, with the empty product one at rank zero.
Thus \(\prod(1+s_i^2)\ge2^D\).

Truncation subtracts a positive semidefinite tail from the full Gram matrix.
Each exterior factor has boundary modulus \(|\lambda|\), so the determinant of size \(n\) acquires \(e^{2n\mu}\).
For fixed \(H\), the real logarithm of the remaining positive weight has mean zero and Fourier coefficient \(h_j\) at each index \(j>0\), taking \(h_j=0\) beyond the prefix.
The residual after subtracting previous shifts is \(e^H\) times a monic polynomial, of norm at least one by the logarithmic mean inequality and Jensen's formula.
The determinants therefore increase weakly to \(e^E\) with this weight held fixed.
This proves (4) even when the data change with \(n\).

Over \(\mathbb Q\), \(Y\in\ker L\) gives exactly the pairs with \(X=TY\).
Invertibility of \(T\) and the cross difference of degree at most \(2n-2\) give one nonzero reduced ratio when \(D<n\).
Cancellation of the common order at zero leaves equal nonzero constant terms.
The multipliers are precisely \(z^t C_0\) with \(\deg C_0<n-d-t\), since orders in \(C(FQ-P)\) add.
This also covers \(FQ=P\) with \(t=0\).
Dimension gives \(D=d+t\), so \(2n-t\ge n+1+d\).
The forward and inverse congruences thus include every coefficient of each reduced polynomial, forcing equal contents and hence individual primitivity.
The prefix \(1-z^{2n-1}\) has just one nonzero entry in \(L\) and gives the stated loss of one coefficient for \(n\ge2\).

### Lattice volumes and positivity

Projecting a unimodular completion of the saturated kernel basis gives covolume \(1/v(\ker W)\).
Duality gives equal covolumes for a rational subspace and its orthogonal complement.
Thus \(\prod s_i/v(\ker W)\) is the covolume of the image lattice, an integer index times \(v(\ker W^t)\).
This proves the direction of (7), including rank zero.
Since \(T\) is unimodular and \(P\) primitive, an integral top column forces an integral multiplier by Gauss's lemma.
The \(n-D\) shifts of \(z^tP\) form a full lattice basis with no coefficient truncation.
Each residual contains a monic factor besides \(z^tP\), so its norm is at least \(e^{m(P)}\), also for roots on the circle.
For the reciprocal prefix the lower left block is \(-T^{-1}LT^{-1}\), giving \(-T^{-1}L=-RW^tR\) after eliminating the top block.
Reversal preserves the integer lattice and the swapped pairs have numerator \(Q\).
These two volume bounds give the sum of the measures in (8) with the factor \(2(n-D)\).

Zero measure for both polynomials would put every root on the circle by their nonzero integral constant terms.
The logarithmic coefficients of the ratio would then obey (9) through \(2n-t-1\), which includes \(n\).
Under (1), \(q\ge1\) and \(r\le n\).
Newton's recurrence bounds the sum of absolute coefficients down through depth \(i\) by \((1+M)^i\).
The resulting geometric bound \(M/(x-1-M)\) is strictly below one when \(x>1+2M\), so \(2M\ge e^{qb}-1\).
At a maximizing index \(j\) the reflected terms cost at most \(r\) and \(j|h_j|\le\sqrt{nE}\).
The remainder exceeds \(2n>2A/\log 2\), as required for (3).
Under either positivity test the leading coefficients and algebraic root moduli of the recovered pair suffice to select \(U\).
Nonnegativity of both measures and \(d\le D\le A/\log 2<n\) give (2).

### Quantifiers and limits

Suppose \(\eta>0\) bounds all positive logarithmic measures below and write \(\gamma=2\eta\log 2/(\log 2+2\eta)\).
At every length passing the growth test, (2) forces \(A/n\ge\gamma\) if \(A/n<\log 2\), and \(A/n\ge\log 2\) already implies this inequality.
Thus one may take \(\mu_0=\gamma/4\) and \(c=\gamma/2\) in the uniform assertion.
Conversely a sequence of positive measures tending to zero eventually has unit leading coefficients and nonempty exterior lists.
After a sign change and reversal, zero roots drop out and the reflected sums divided by \(j\) cost at most \(d_0/j\).
Integral Euler exponents by successive cancellation give the nearest integer error at most \(d_0\tau(j)/j\), including ties.
Applying \(J\) uses \(\sum_{a\mid j}\tau(j/a)\le\tau(j)^2\).
Thus \(j|h_j|^2\ll d_0^2 j^{-1/2}\) with the stated divisor estimate.
Each input separately permits arbitrarily large lengths satisfying growth and \(E/n\le\mu\), even using \(\mu/r\) in place of \(b\).
This proves the converse without optimizing the rounding or bounding \(d_0\) uniformly.

In (11) a coefficient with index \(j\) contributes only for powers of two exceeding \(j/2\) and at least \(\sqrt N\), giving the two geometric bounds \(4\) and \(2j/\sqrt N\).
The whole interval contains \(\tfrac12\log_2 N+O(1)\) powers of two, and the stronger growth assumption covers all of them.
Both proposed error regimes force \(A/n\to0\) along a minimizing choice.
The abstract example gives \(E_{2n-1}=2n-1\) and harmonic unweighted squared cost, so it only tests the averaging estimate.

For a fixed infinite sequence the eventual estimate gives \(E_L=O(L)\) by monotonicity and hence bounded \(h_j\).
The resulting analytic germ has all the prescribed integral prefixes.
Since \(d_{n+1}\le n\), contact at order \(n+1+d_n\) exceeds the cross degree \(d_n+d_{n+1}\), as does the next contact order.
The ratios stabilize and unbounded contact identifies their common value with \(F\).
Primitivity keeps \(Q\) nonzero modulo every prime, so a prime dividing \(Q(0)\) would permit repeated division of the nonzero Bézout constant in \(c/Q\in\mathbb Z[[z]]\).
This forces \(Q(0)=P(0)=1\) with the chosen sign.
Coprimality excludes denominator zeros in the disk, so reversing \(P\) realizes precisely the prescribed multiplicities with degree at most \(n_0-1\).
The floor plus one in (12) enforces strict inequality even at integral thresholds and for \(\delta=1\).
For the power decay example \(\delta=s-1/2\) lies in \((0,1/2)\) and \(\sum_{j\le L}j^{-\delta}\le L^{1-\delta}/(1-\delta)\).

The zero prefix example has \(E=O(n^{-2})\) and reduced ratio one.
For the second test I obtained the trace values \(-1,3/32,-1,3,-1\) at the five indicated points and \(5^{10}L(6/5)=6762031\).
Together with \(L(1)=-1\), reciprocity and the degree count give \(0<m(L)<1/5\).
At a sufficiently large fixed length both inequalities are strict, so a small common scaling with the integers held fixed preserves them and can give transcendental largest modulus.
This rules out an inference of exact realization from that finite test.

### Sources and comparisons

I accept the strong Szegő statement as checked in [C926 v12](../../claims/Yin_C_G0926_v12.md#analytic-factor) and [R1625](Yin_R_G1625_v1.md#finding) for [Sim05b, arXiv:math/0402110v1, Theorem 1.1, p. 3, (1.5)](https://arxiv.org/pdf/math/0402110v1#page=3).
The determinant of size \(n\) is Simon's \(D_{n-1}\) with circle probability measure.
I also checked the cited polynomial alternative.
The leading Gram determinant for a unit triangular convolution equals the complementary Gram determinant of the last rows of the inverse.
Completing the latter Gram sum bounds this determinant by the inverse weight covariance determinant.
The Cauchy determinant cancels the squared Vandermonde after the change of basis and continuity includes repeated nodes.
Taylor approximants of \(e^H\) on a larger disk are eventually zero-free there, with convergent normalized logarithms and a common geometric coefficient bound on a smaller disk of radius greater than one.
This justifies passage to the finite Gram bound independently of a rate in the limit theorem.

The denominator step is Fatou's lemma for rational series, [BR10, manuscript of 9 April 2010, Chapter 7, Corollary 1.2, p. 122](../../claims/Yin_C_G0147_v201.md#poles), with the source check in [R1477](Yin_R_G1477_v1.md#finding).
The local divisibility argument proves the needed normalization directly.
The comparisons correctly distinguish Cantor's bounded characteristic theorem, the bound for a cyclotomic multiple of the denominator, and the infinite exterior criterion with the algebraic integrality qualification for a singleton.
For \(p\nmid m\), the difference of the finite sums at \(p^a m\) and \(p^{a-1}m\) equals \(p^a\sum_{d\mid m}d k_{p^a d}\), so all applicable adjacent congruences hold simultaneously.
The [BGW21 identification in R1489](Yin_R_G1489_v1.md#finding) concerns the full sequence, while the separate eventual tests have different quantifiers.
The bounded trace strategy and the correction lists for a given algebraic unit supply comparisons only.
I used the recorded source inspections at statement and attribution depth without re-auditing the external proofs, the unrelated parts of the cited project results or the complete Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0909_v14.md#test) | Full multiset domain, any integer prefix, optional rounding, (1)–(3) and recovery from the integers alone. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0909_v14.md#volume) | Integral prefixes, determinant identity, both bounds in (4), fixed weight and normalization. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0909_v14.md#recovery) | All pairs in (5), reduction, exact loss, primitivity, (6) and the last coefficient example. |
| [Finding](#finding) | [Measures](../../claims/Yin_C_G0909_v14.md#measures) | Projected lattice, both kernels, inverse block, residuals and (7)–(8). |
| [Finding](#finding) | [Positivity](../../claims/Yin_C_G0909_v14.md#positive) | Full range of (9), Newton estimate, either test and exact selection of a positive measure output. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0909_v14.md#gap) | All three assertions, (10), choice of length per input, mean growth variant and scope of the equivalence. |
| [Finding](#finding) | [Dyadic scales](../../claims/Yin_C_G0909_v14.md#dyadic) | Endpoints, (11), both sufficient regimes and the abstract error example. |
| [Finding](#finding) | [Exact degree](../../claims/Yin_C_G0909_v14.md#degree) | One common infinite sequence, stabilization, normalization, exact multiplicities, (12) and the decay example. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0909_v14.md#limits) | Both false witness tests, the comparisons and the remaining uniform question. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0909_v8.md#test) | Exterior domain, inverse divisor sums and the rounding convention. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0909_v8.md#arithmetic) | Formal integral germ, reflected bases, nearest integer and divisor estimates, scope of infinite realization. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0147_v180.md#last) | Recursive integrality and inversion in (3). |
| [Finding](#finding) | [Finite Gram bound](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Normalized zero-free analytic factor, determinant estimate in (8), Simon statement and Taylor approximation. |
| [Finding](#finding) | [Polynomial alternative](../../claims/Yin_C_G0147_v84.md#section) | Complementary minor and completion of the inverse convolution Gram sum only. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_G0147_v74.md#covariance) | Kernel determinant and change of basis including repeated nodes. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | Recorded Sim05b statement check, determinant indexing and scope of the polynomial argument. |
| [Finding](#finding) | [Lehmer polynomial](../../claims/Yin_C_G0147_v218.md#lattices) | Degree ten polynomial and its positive measure below one fifth. |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G0934_v13.md#calibration) | Trace identity, signs, exterior root and full degree count. |
| [Finding](#finding) | [Prime conditions](../../claims/Yin_C_G0909_v12.md#countermodel) | Integral coordinates and distinction between separate eventual tests. |
| [Finding](#finding) | [Simultaneous conditions](../../claims/Yin_C_G0909_v12.md#distinction) | Divisibility of adjacent differences and scope of the full sequence attribution. |
| [Finding](#finding) | [R1489](Yin_R_G1489_v1.md#finding) | Recorded BGW21 source identification for the Dold comparison. |
| [Finding](#finding) | [Witt jets](../../strategies/Yin_S_G0015.md#witt-jet-decoding) | Comparison with bounded trace data only. |
| [Finding](#finding) | [Prime power data](../../strategies/Yin_S_G0015.md#target-and-mechanism) | Modulo prime power recovery as a proposed mechanism only. |
| [Finding](#finding) | [Finite corrections](../../claims/Yin_C_G0917_v33.md#statement) | Given algebraic unit, degree and hypotheses of the comparison. |
| [Finding](#finding) | [Cantor](../literature/Can63/Yin_U001.md#cantor-rationality) | Can63, Theorem 1, p. 365, for integral series of bounded characteristic. |
| [Finding](#finding) | [Rational series](../../claims/Yin_C_G0147_v201.md#poles) | Fatou normalization and comparison with the bound on denominator length after cyclotomic multiplication. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Recorded BR10 statement and edition check for the normalization. |
| [Finding](#finding) | [Singleton](../../claims/Yin_C_G0909_v9.md#criterion) | Algebraic integrality and the modulus conditions for other conjugates. |
| [Finding](#finding) | [Finite extraction question](../../strategies/Yin_S_G0045.md#prefix) | Distinction between extracting a possibly different polynomial and constructing qualifying data. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Domain and normalization of the uniform gap assertion only. |
