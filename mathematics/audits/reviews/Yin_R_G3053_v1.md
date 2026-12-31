---
author: Yin
---

# Independent review of integral factor extraction in C1011 v3

## Finding

I found no mathematical gap in the full statement and argument of Yin_C_G1011_v3.
The exclusion holds for every integer \(r\ge2\) and \(n\ge r^6\), with no restriction on the factorization of \(n-r+1\).
For a general input satisfying the overshoot hypotheses, the two extractions are equivalent and (3) is necessary.
This finding gives no sufficiency assertion for (3) and no Task verdict.

I performed this review at 2026-12-31T05:52 UTC as an isolated AI reviewer for Sheng Yin in a fresh context.
I took no part in developing the proof.
I reviewed the complete working file with SHA-256 `973EA89D240F1D90BDA7B05C743079D83E0BE337415A0F3ED9431A546A0C4697`.
The delegation supplied project context and adoption information about other work.
I formed my initial findings from the candidate and the mathematical statements in the four cited source units with assessment histories excluded.
I then checked the source inspection evidence at the passages bound below.
I used no adjacent proof, prior project review or author defense.

### Denominators and primitive factors

Since \(c_0=1\), the maximum in (4) is nonnegative and clearing by \(D\) leaves a nonzero coefficient at every maximizing index modulo \(p\).
This gives the stated \(b_p\), including ties and omitted zero coefficients, and substitution of \(A^j\binom rj e_j(b)/\binom nj\) gives the claimed valuations.
The term of degree \(b_p\) alone produces exponents \(r-b_p\) and \(r+b_p\) in the reduced lift, even in characteristic two.
For \(b_p=0\) these coincide.
Thus \(DF\) and \(DL_F\) are both primitive.
After clearing denominators, long division by each monic integral divisor over \(\mathbb Q\) gives an integral quotient.
Each monic divisor retains its degree under reduction, and a unit constant term ensures that its lowest exponent remains zero.
Additivity of degree for the trace and of the difference of extreme exponents for the lift proves (2), with the original degrees sufficient for \(D=1\).

A rational monic polynomial can have an irreducible factor whose primitive integral representative has leading coefficient \(a>1\).
That representative already has measure at least \(\log a\), and making it monic subtracts \(\log a\).
The proof uses integrality of a selected monic factor to obtain an integral minimal polynomial.
For such a root \(z\) of the lift, the quotient \(L_F/P_z\) is monic over \(\mathbb Q\) and has nonnegative measure.
Since \(L_F(0)=1\), the integer \(|P_z(0)|\) lies in \([1,\exp m(L_F)]\), so the strict threshold forces it to equal one.

### Trace and measure

The lift factors into reciprocal quadratics with multiplicities, including double roots at \(-1\) and \(1\) for traces zero and four.
An off-circle root must lie over \(\lambda>4\), and the unit equation puts \(z^{-1}\) in \(\mathbb Z[z]\).
Hence \(\lambda=2+z+z^{-1}\) is integral and its monic minimal polynomial \(Q\) divides \(F\).
Conversely lifting this divisor gives an integral \(L_Q\) dividing \(L_F\) with a root \(w>1\).
The argument allows \(z<1\) and requires no conjugacy between reciprocal roots.

Extraction forces \(1\le t=\deg Q\le B\), so \(B=0\) precludes extraction before taking logarithms.
Irreducibility excludes \(Q(4)=0\), and all conjugates lie in the prescribed interval.
With \(k\) above four, the integer norm gives \(1\le\varepsilon^k4^{t-k}\), hence \(k\log(4/\varepsilon)\le t\log4\) with positive logarithmic coefficient.
Each exterior pair contributes \(u\le\sqrt{\varepsilon}\) by \(2(\cosh u-1)\ge u^2\).
The exterior root \(w\) is a unit since \(L_Q\) is monic integral with constant term one.
Its size excludes both rational units and roots of unity, so its own degree satisfies \(2\le d\le2t\le2B\).
Its primitive minimal polynomial is monic, giving \(d\,h(w)=m(P_w)\).
I checked the inequalities
\[
 \frac{2}{\log^3(6B)}\le\frac{2}{\log^3(3d)}
 <m(P_w)\le m(L_Q)\le k\sqrt{\varepsilon}
 \le\frac{B\sqrt{\varepsilon}\log4}{\log(4/\varepsilon)}.
\]
The chain applies also at \(d=2\) and allows reducible \(L_Q\).

### The equal ranks and endpoints

At dimension \(n\) the signed coefficients are \(\binom rj A^j\) and \(e_j(b)\) up to rank \(r\) and zero thereafter.
Division of their products by \(\binom nj\) gives \(X^{n-r}f\), and the extra zeros lift to \((Z+1)^{2(n-r)}\).
Differentiating \(H\) gives the stated coefficient ratio after multiplication by \(r!/n!\).
The retained multiplicities and one derivative zero per intervening interval exhaust each derivative's degree.
The nonzero constant term of \(h\) then gives positivity.

I obtained \(\sum x_i^2=(rS/n)^2-r(r-1)(S^2-T)/(n(n-1))\).
Replacing \(n(n-1)\) by \(n^2\) strictly increases this expression for \(r\ge2\).
The new numerator is \(rS^2+r(r-1)T=r^2(r+1)(7r^2+r-2)/12\).
Using \(n\ge r^6\) gives the bounds \(11/12\) and \(25/36\) for \(r^7\alpha^2\) in the respective ranges of (7).
The floor choice gives strict overshoot even at integral \(4/\alpha\).
Thus \(0<m(L_f)\le r\sqrt\alpha<r^{-3/4}\), and \(1/8<16/81\) together with the integrated tangent at \(3/2\) gives \(2^{-3/4}<2/3<\log2\).

For ranks two through five I checked \(16^{r-1}<r^7\) as \(16<128\), \(256<2187\), \(4096<16384\) and \(65536<78125\).
Consequently \(\alpha4^{r-1}<1\) contradicts the norm bound.
From rank six onward, replacing \(\alpha\) by \(5/(6r^{7/2})\) increases the numerator and decreases the positive denominator in (8).
For \(x\ge6\), the inequality \(\log((24/5)x^{7/2})<(7/2)\log(6x)\) gives \(xG'/G<-3/4+2/\log(6x)<0\) since \(\log36>8/3\).
I verified \(6\cdot4^8>5^8\), \(120<121\) and \(6^7>23^4\), which give the lower bound \((35/8)\log6\) for the endpoint logarithm and the stated bounds on both radicals.
The two exponential sums are exactly \(189479/46875>4\) and \(7542629/1250000>6\).
Cancelling one factor of \(\log6\) using \(\log36=2\log6\) gives \(G(6)<(64/35)(11/12)(7/5)(9/5)^2(6/23)=28512/14375<2\).
This excludes extraction with \(B=r\) uniformly in \(n\).

### Example and scope

For \(r=2\) and \(n=82\), I obtained \(n-r+1=81\), \(h=X^2-3X/41+2/3321\) and \(\alpha=(27+\sqrt{401})/738\).
The positive comparison terms \(1278,1251\) give differences of squares \(-91840,26568\) respectively, hence \(A=63\).
Then \(41f=41X^2-189X+98\) reduces to \(16X+16\) modulo \(41\), giving \(D=41\) and \(B_0=1\).
The discriminant \(19649\) lies strictly between \(140^2\) and \(141^2\), excluding a rational linear divisor.
For the whole family a scalar making the lift integral is an integer by monicity.
Absolute value one would contradict the exclusion for the entire lift, so clearing adds at least \(\log2\) to its positive measure.

### Source coverage

The cited units supply the required editions, statements and conventions.
I checked the one-variable deduction by factoring out any power of the variable at the origin and cancelling the interior logarithms against the center value in the centered Jensen formula.
Zeros on the circle have integrable logarithmic singularities and contribute zero to the root sum, while the leading coefficient contributes \(\log|a|\).
The centered formula and boundary argument recorded for Hay59 suffice despite the electronic edition's separate display defect.
I accept Vou96 at Corollary 2 statement scope using the recorded primary-source inspection.
I relied on the local source evidence without reopening the original papers or auditing Voutier's proof or numerical verification.
The MSS15 use is confined to the coefficient definition.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Extraction question](../../claims/Yin_C_G1011_v3.md#origin) | I checked the stated relation of the equal-rank test to the general necessary condition. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1011_v3.md#statement) | I checked both degree bounds, the equivalence, the strict necessary inequality and the full equal-rank range. |
| [Finding](#finding) | [Denominator primes](../../claims/Yin_C_G1011_v3.md#degree) | I checked the least denominator, surviving coefficients, integral quotients and both extreme exponents. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G1011_v3.md#trace) | I checked the unit threshold for rational monic inputs and both directions of extraction. |
| [Finding](#finding) | [Norm and height](../../claims/Yin_C_G1011_v3.md#norm) | I checked the count above four, the individual degree, the height normalization and all comparisons in (3). |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G1011_v3.md#moment) | I checked the convolution, differentiation, positive roots, moment estimates and scaled measure. |
| [Finding](#finding) | [Every rank](../../claims/Yin_C_G1011_v3.md#ranks) | I checked the four small ranks, monotonicity on the full half-line and the exact endpoint bounds. |
| [Finding](#finding) | [Composite example](../../claims/Yin_C_G1011_v3.md#example) | I recomputed the scaling, reduced degree and discriminant for dimension 82. |
| [Finding](#finding) | [Construction limits](../../claims/Yin_C_G1011_v3.md#scope) | I checked scalar clearing and the limits of the necessary condition. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59 boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary treatment in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I checked the author's arXiv v1 normalization on page 1 and Corollary 2 on page 4 for the degree of the exterior unit. |
| [Finding](#finding) | [MSS15 definition](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked the dimension and binomial divisor in arXiv v2, Definition 1.4, page 3, equation (4). |
