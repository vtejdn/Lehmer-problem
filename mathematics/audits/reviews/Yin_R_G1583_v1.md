---
author: Yin
---

# Independent review of the half-integral coefficient and Toeplitz Gaussian sums

<a id="finding"></a>
## Whole-proof finding

**The argument supports (1)–(8), the stated strict margins and limits, and the bounded-shell examples at their stated scopes.**
I found no mathematical gap or unresolved premise.
This finding supports adoption of the fixed result and makes no assessment decision.
The proposed upper comparison remains open in this proof.

At 2026-12-13T00:55 UTC a separate reviewing agent for Sheng Yin completed the review of [C345 v917](../../claims/Yin_C_G0345_v917.md#statement), lines 1–312, SHA256 `B2395F0C53A04801B190441BAD9CC4684DF0EE5CE6B9605985C486FD5BDFC3E5`.
The reviewer had no part in development and received the fixed candidate and review instructions without proposer discussion, defense or prior verdict on it.
I checked the required premises against the mathematical passages and original sources and formed my findings before comparing the source records and the relevant passages of [R1462](Yin_R_G1462_v1.md#finding), [R786](Yin_R_G0786_v1.md#primitive-model-current-independent) and [R562 v772](Yin_R_G0562_v772.md#finding).
Those comparisons concern periodization, the Gaussian transform and root selection respectively.
No earlier verdict supplies a step of this review.

### Gaussian translates and existence of pressure

In orthonormal coordinates on the span write \(\Lambda=H\mathbb Z^s\).
For \(f(x)=e^{-\pi t\|Hx+b\|^2}\), substitution at frequency \(a\in\mathbb Z^s\) gives
\[
 \widehat f(a)=|\det H|^{-1}t^{-s/2}
 e^{-\pi\|w\|^2/t}e^{2\pi i\langle w,b\rangle},
 \qquad w=H^{-\mathsf T}a\in\Lambda^* .
\]
This accounts for both the phase and the covolume in (3).
Integration by parts gives the stated scalar differential equation with value one at zero, and Gaussian decay justifies differentiation, unfolding and absolutely convergent Fourier inversion.
Pairing opposite frequencies proves the centered maximum, also after applying the positive square root of any positive definite form.
For the real parameter \(a\) and arbitrary real vector \(w\) in (4), completing the square gives \(e^{a^2\|w\|^2/(4\pi)}\) times the ratio of the mass translated by \(-aw/(2\pi)\) to the centered mass.
The ratio is at most one, and comparison of second derivatives at equality at zero gives the upper bound \(\|w\|^2/(2\pi)\).

In \(L(0)-L(b)\) each frequency pair \(\pm j\), \(j\ge1\), contributes \(4e^{-\pi j^2}\sin^2(\pi j b)\).
Keeping \(j=1\), dividing by \(\vartheta\) and using \(1-u\le e^{-u}\) proves (5).
Each parity class has spacing two, so even at a tie it contains a point within distance one of \(-b\).
Its normalized mass is at least \(e^{-\pi}/\vartheta=\beta\).

Orthogonality of monomials gives the claimed Toeplitz energy, strictly positive for nonzero \(X\) since the zero sets are finite.
For highest exponent \(a>0\), \(z^aG\) has nonzero constant term and its roots pair by reciprocal conjugation.
The circle parameter has nonzero derivative, so nonnegativity forces even circle multiplicities.
Taking all exterior roots and half the multiplicity at each circle root preserves conjugation symmetry and gives a real factor with constant one.
Its boundary square has the same zeros with multiplicity after clearing the Laurent power, and evaluation at a positive point fixes the sign.
Each factor \(1-z/\rho\) has logarithmic mean zero for \(|\rho|\ge1\), including integrable boundary zeros.
Thus the scalar is \(e^{m(G)}\ge1\) by the integral leading coefficient, also for constant \(G\) with \(F_G=1\).

Dropping that scalar and the product tail cannot increase energy.
The map to the first \(n\) coefficients is real unit lower triangular, so (5) bounds each successive backward sum by \(\vartheta\).
The zero vector gives the lower bound one.
Changing the sign of the second block preserves both diagonal energies and averages the cross factor to a hyperbolic cosine at least one.
Consequently \(\log\Theta_n\) is superadditive.
For length \(ql+r\), \(0\le r<l\), the log sum is at least \(q\log\Theta_l\), with zero remainder contribution allowed.
Taking the lower limit and then the supremum over \(l\) proves the asserted limit in \([0,\log\vartheta]\).

### Formal square root and the translated penalties

For \(q_h=\pm1\), symmetry gives both end coefficients of \(P\) equal to one, and \(|P|=Q\) on the circle.
Reciprocity gives \(g\ge0\), and the root formula gives \(g\le m\).
For \(|q_h|\ge2\) the leading term of \(z^hQ\) gives \(m(Q)\ge\log|q_h|\ge\log2\).
The first nonintegral \(b_k\) is an odd half-integer by the recurrence.
If the \(b_i\) through \(2d\) are integral, then \(0=[z^{2j}]P\equiv b_j^2\bmod 2\) for \(d/2<j\le d\).
Omitting those even \(b_j\) from the truncation through \(d\) changes its square by a multiple of four, and the remaining square has degree at most \(d\).
Conversely an even change of the odd constant of \(C\) preserves the square modulo four.
With \(C(0)=1\), the quotient \(D/C^2\) is integral as a series with zero constant, and each next coefficient of \(L+L^2\) involves the new coefficient of \(L\) with multiplier one.
Squaring \(C(1+2L)\) gives \(P\).
This proves both directions and the cutoff \(k\le2d\).

The full boundary multiplicities cancel in \(P/F^2\), which therefore has modulus \(M\) on the whole circle by continuity.
Its remaining poles lie outside and its zeros have modulus at least \(e^{-g}\).
The maximum principle and the branch with constant one give \(|V|^2\le M\) on \(|z|<e^{-g}\).
The coefficients of this branch are real by uniqueness under conjugation.
At radius \(r<e^{-g}\) Parseval bounds \(1+\sum_{j=1}^k|v_j|^2r^{2j}\) by \(M\).
Taking the radius limit in this finite sum gives (6) even for \(g=0\), without a boundary branch assumption.

Since \(FV=\sqrt P\) at zero and \(F(0)=1\), the coefficient of \(BX\) at \(j+k\) is exactly
\[
 y_{j+k}+d_j-y_j/2-c_j .
\]
It is integral, with \(c_j\) using only indices below \(j\), including an empty sum at \(j=0\).
Thus \(s_j=\sin^2(\pi(y_{j+k}+d_j))\le2r_{j+k}+2\pi^2d_j^2\).
The \(k\) distinct coordinates in \(d_j\) give squared row norm \(R_k\).
Under the centered full lattice law defining \(Z_n\), (4) gives \(\mathbb E d_j^2\le R_k/(2\pi)\).
Hence \(\mathbb E(2r_{j+k}-s_j)\ge-\pi R_k\), and Jensen bounds the modified sum below by \(Z_n e^{-\pi\lambda R_k(n-k)}\).

After later coordinates are eliminated, write \(y_i=x_i+b\) with \(b\) fixed by the past.
Then \(r_i=\sin^2(\pi b)\) and \(L(b)e^{2\lambda r_i}\le\vartheta\) since \(2\lambda=4\beta\).
For the negative term the two parities give \(u,1-u\), so the shifted one-coordinate mean of \(s_i\) is at least \(\beta u+\beta(1-u)=\beta\).
Convexity bounds the mean of \(e^{-\lambda s_i}\) above by \(1-\beta(1-e^{-\lambda})\).
This is a bound for one summation with the past fixed, with no assertion about conditional independence under the original joint law.
The resulting bound per coordinate is \(\vartheta(1-\beta(1-e^{-\lambda}))\) for \(i<n-k\) and \(\vartheta\) otherwise, whether or not \(i\ge k\).
There are exactly \(n-k\) penalties, including for \(n=k+1\) and for overlapping pairs.
Combining the two estimates and using \(1-u\le e^{-u}\) gives
\[
 \Theta_n(Q)\le Z_n\le\vartheta^n e^{-(n-k)\Delta(R_k)}
 \le\vartheta^n e^{-(n-k)\Delta(R)}
\]
since \(R_k\le R\) and \(\Delta\) decreases.
The ratio \((n-k)/n\) tends to one at each fixed \(Q\).

### The fixed-symbol multiplier estimate

Monic division gives the claimed unimodular basis even if \(A(0)=0\).
For \(d>0\) the first \(n\) vectors span a saturated lattice \(L\) with Euclidean volume \(\sqrt{D_n}\).
The energy of \(AX\) in length \(N=n+d\) is exactly the length \(n\) energy for \(G|A|^2\), so inclusion gives the upper estimate.
The projected remaining basis has volume \(1/\sqrt{D_n}\) by orthogonal decomposition.
The projection has fibers that are cosets of \(L\), and pairing with projections of the standard basis identifies the dual as \(L^\perp\cap\mathbb Z^N\).

For strictly positive \(G\) a fixed positive lower bound suffices.
Otherwise take \(D_G\) equal to the largest order of vanishing.
Local Taylor bounds at each zero and a positive minimum away from their neighborhoods give \(G\ge c'_G N^{-D_G}\) outside the stated arcs after decreasing \(c'_G\) if necessary.
The arcs have total probability length at most \(1/(2N)\), so Cauchy–Schwarz gives a removed squared integral at most \(\|Y\|_\infty^2/(2N)\le\|Y\|_2^2/2\).
Thus \(t_N=\min(1,c'_G N^{-D_G}/2)\) works.

The real minimizer above \(w\) is orthogonal to the fiber directions in the \(T_N(G)\) metric and has Euclidean norm at least \(\|w\|\).
Subtracting it leaves a translate in the span of \(L\), where (3) bounds the remaining mass by the centered mass.
Applying (3) to the projected lattice at \(t_N\) gives the factor \(t_N^{-d/2}\sqrt{D_n}\).
An invertible coordinate minor maps the dual injectively into \(\mathbb Z^d\), contracting lengths, so \(t_N\le1\) bounds the dual sum by \(\vartheta^d\).
In particular
\[
 0\le \log\Theta_N(G)-\log\Theta_n(G|A|^2)
 \le \tfrac12\log D_n+\tfrac d2\log(1/t_N)+d\log\vartheta .
\]
For fixed \(G,A\), the last two terms are \(O_{G,A}(\log(2N))\), \(N/n\to1\), and \((\log D_n)/(2n)\to m(A)\) by the source check below.
This proves (8), including the immediate case \(A=1\).
The product sum at \(G=1\) gives (7), and \(|P|^2=Q^2\) gives the second part of (2) with loss \(m\).
The argument uses the section of the pointwise square throughout.

### Exact margins, limits and examples

I recomputed the rational comparisons with exact fractions.
Let \(S_j\) be four times the sum of the \(j\)-term arctangent truncations at \(1/2\) and \(1/3\).
I get \(3141/1000<S_6<S_7<1571/500\).
The tangent addition identity and alternating remainders give the required bounds on \(\pi\).
The lower exponential truncation exceeds \(231/10>10000/433\), and the upper truncation including its tail bound is below \(116/5<1000/43\).
Successive omitted terms have ratio at most \((22/7)/14\).
The theta tail starts with \(2w^4\) and has ratios at most \(w^5\), giving \(1.086<\vartheta<1.087\) and \(791/20000<43/1087<\beta<433/10860<1/25\).
The quadratic lower estimate for \(1-e^{-2\beta}\) gives \(\Delta(0)\ge2\beta^2(1-\beta)\), increasing over this range.
At \(791/20000\) the polynomial exceeds \(3/1000\) by \(18706329/4000000000000\).
For \(R\le1/200\) the resulting bound is \(\Delta(R)>61/35000>17/10000\).
For \(m\le1/1000\) as well the pressure difference exceeds \(13/17500>7/10000\).

Taking the lower limit in (2) for \(m\to0^+\) and \(R\to0\) gives at least \(\Delta(0)\) by continuity.
Bounded \(kg\) suffices, and \(2b_1=q_h q_{h-1}\) gives \(k=1\) for the stated odd coefficient.
An upper bound \(3/2000\) on a subsequence would contradict this lower limit.
No such upper bound follows here, and (6) alone gives no uniform smallness when \(e^{2kg}(e^m-1)\) is uncontrolled.
For reciprocal monic \(A\) of positive degree with constant one, centering \(|A|^2\) gives \(A^2\) and no failure.
The identity \(m(|A|^2)=2m(A)\) therefore does not extend (1) to the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

Every monic cyclotomic product has zero logarithmic measure, hence (8) preserves pressure.
Taking the multiplier \((z-1)^r\) for fixed positive integer \(r\) covers both \(G=1\) and \(G=|A|^2\) for arbitrary nonzero integral \(A\).
If the nonzero product \((1-z)^r AX\) had only \(s\le r\) terms, then applying \((z\,d/dz)^i\) at one for \(0\le i<s\) would give a homogeneous system for their coefficients with determinant \(\prod_{j<l}(a_l-a_j)\ne0\).
Thus there are at least \(r+1\) nonzero coefficients.
Integrality gives the squared norm bound at every length.
This verifies the maximal-pressure example and the example \(A=z-2\) of unchanged measure \(2\log2\).
The pressure limit precedes variation of \(r\), and the examples all have circle zeros.

### Source completeness and scope

I checked the following passages directly in the retained originals at statement and application depth.
I accept the root formula and the nonnegative Toeplitz limit at these interfaces without auditing the proofs in their underlying references.

- Den09, arXiv:0905.0604v1, p. 1 uses Haar probability and the total logarithmic integral.
  Smy08, arXiv:math/0701397v2, p. 322, (1)–(2) and the following Jensen identity give the root formula with multiplicities and the leading coefficient.
  No degree normalization enters.
- Den09, p. 3, Theorems 1–2 use the transpose of the candidate's Toeplitz convention, preserving determinants.
  Theorem 2 applies to the bounded nonnegative \(|A|^2\), positive outside a finite set even with multiple circle zeros.
  It gives \(D_n^{1/n}\to M(|A|^2)=e^{2m(A)}\).
  Strict positivity in Theorem 1 alone would be insufficient.
- DR10, author survey, §1, p. 2 gives the scalar Fejér–Riesz statement and reciprocal-conjugate choice for the nonzero case.
  The real normalization is justified locally.
  Nat26, DLMF 1.2.8, §20.1, (20.2.3) and (20.7.32) give \(L(b)=e^{-\pi b^2}\theta_3(i\pi b\mid i)=\theta_3(\pi b\mid i)\) by evenness, with principal square root one.
- The [Tao09 record](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) identifies §3, Exercise 41 for the Gaussian transform.
  For the named Poisson formula the additional precise locator is [Tao09, 6 April 2009, §3, Exercise 54](../../literature/pdf/Tao09/fourier-transform-20090406.html), which gives the periodization identity on \(\mathbb Z^s\) for Schwartz functions.
  The function \(f\) above is Schwartz for every invertible \(H\) and \(t>0\).
  This supplies the attribution omitted at line 77 for the full formula, which v917 proves locally.
  A subsequent citation update can include Exercise 54 alongside Exercise 41.

The [three-point restriction](../../claims/Yin_C_G0436_v1.md#argument) and the ordered equal-sum lists in [L85](../../ledger/Yin_L_G0085_v1.md#uniform-fixed-moment-energy) and [L86](../../ledger/Yin_L_G0086_v1.md#linear-moment-necessary-cost) agree with the comparisons in the introduction.
The earlier project proofs cited for periodization, the transform and factorization supply comparisons only.
The argument imports no digit law, moment bound or prior pressure estimate.
This review covers the fixed mathematics and its cited interfaces, with no claim of historical priority, proof-assistant verification, coverage of later versions or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v917.md#statement) | All definitions, hypotheses, finite and asymptotic conclusions, thresholds and scope of the comparison. |
| [Finding](#finding) | [Gaussian translates](../../claims/Yin_C_G0345_v917.md#gaussian) | Full proof of (3)–(5), metric changes, moments, both parities and all shifts. |
| [Finding](#finding) | [Outer factor and pressure](../../claims/Yin_C_G0345_v917.md#factor) | Positive definiteness, normalization including circle zeros and constants, triangular bound and superadditive limit. |
| [Finding](#finding) | [First failure](../../claims/Yin_C_G0345_v917.md#root) | Both directions modulo four, cutoff, cancellation, analytic branch and (6). |
| [Finding](#finding) | [Parity argument](../../claims/Yin_C_G0345_v917.md#parity) | All coefficients, signs, row norms, Jensen loss and reverse summation proving (1) and the first bound of (2). |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0345_v917.md#multipliers) | Complete proof of (7)–(8) and the second bound of (2), including projection, affine minima, spectral bound, dual sum and fixed-symbol limit. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0345_v917.md#constants) | Exact rational bounds, sequence limit, conditional contradiction and failure of the reciprocal substitution. |
| [Finding](#finding) | [Bounded shells](../../claims/Yin_C_G0345_v917.md#padding) | Cyclotomic invariance, Vandermonde estimate at every length, examples and their restrictions. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, total logarithmic measure and singularities. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen and root product including circle roots and integral leading coefficients. |
| [Finding](#finding) | [Den09-U002](../literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 of the v1 preprint for the fixed nonnegative square symbol, at statement and application depth. |
| [Finding](#finding) | [DR10-U001](../literature/DR10/Yin_U001.md#dr10-u001) | Classical scalar statement and root convention only. |
| [Finding](#finding) | [Nat26-U003](../literature/Nat26/Yin_U003.md#nat26-u003) | Scalar theta specialization at Gaussian parameter \(\pi\). |
| [Finding](#finding) | [Tao09](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Gaussian transform attribution in Exercise 41, with Exercise 54 checked separately in the original. |
| [Finding](#finding) | [C914 v26](../../claims/Yin_C_G0914_v26.md#uniform) | Comparison of Gaussian periodization and the covolume only. |
| [Finding](#finding) | [C589 v1](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Comparison of the normalized one-dimensional transform and Fourier sign only. |
| [Finding](#finding) | [C345 v635](../../claims/Yin_C_G0345_v635.md#factors) | Comparison of exterior root selection, boundary multiplicities and normalization only. |
