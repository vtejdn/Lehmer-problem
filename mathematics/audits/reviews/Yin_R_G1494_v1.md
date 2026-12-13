---
author: Yin
---

# Independent review of the sharp two-class lower limit

<a id="finding"></a>
## The lower bound holds with the signed-translate exception

At 2026-12-12T18:18 UTC I found the full [G0345 v903 argument](../../claims/Yin_C_G0345_v903.md#statement) valid and recommend acceptance at its stated scope.
The fixed working file had SHA256 `4C9EF9184CE62CEA3BE310CE830BA3CDB6F98D5977CCAB8A961EC1BFA1B5F291`.
For every admissible pair outside \(B=\pm z^b A\), (1) holds for the whole sum with one absolute constant, for instance \(C=500\).
The estimate imposes no degree, coefficient, row length, seed measure, exterior root count or delay budget, even with common factors.
The limiting assertion concerns \(n=d/\gcd(d,b)\to\infty\).
The exception matters for positive measure if the rows can have a nonunit gcd.

I was the separate reviewing agent for Yin, outside proof development and repair.
I received the fixed candidate and checking scope without proposer discussion, defenses or prior verdicts.
I formed my findings from the mathematics and source units before comparing the earlier project reviews listed below.
I checked the nearest-point calculation directly without using any verdict on v902.
This is a mathematical review with no adoption, proof-assistant verification or [Lehmer Task](../../tasks/Yin_T_G0001_v1.md#contract) completion decision.

### The finite test

The multiplication norms are at least one by testing the last basis vector.
Under the contrary hypothesis they are both strictly below an enlarged \(M\in(1,\theta)\).
Thus \(3/4<c=1/M<1\).
For \(e_i\ne0\) the choice \(\beta=\operatorname{sgn}(e_i)/c\) in the two-coordinate test gives \(c+|e_i|/c<1/c\).
For the three-coordinate test take \(\beta_2=\rho/c,\ \beta_3=\rho e_i/((\delta-c)c)\) with independent signs \(\rho,\delta\).
The first two output squares sum to \(1+\beta_3^2\), leaving
\[
 \left|\rho c^2+e_i^2/(\delta-c)+e_{2i}\right|\le1.
\]
These are exactly (2), including \(e_i=0\) by the direct first bound.
All retained coordinates exist for the indicated ranges of \(i\).
Strictness gives \(c\le |a_k|c<2(1-c^2)\), so \(c<(\sqrt{17}-1)/4\) without any algebraic integrality of \(M\).
Since \(c>1-c^2\), the difference forces \(|a_k|=1\) and opposite nonzero signs.
The next nonzero coefficient, if present, satisfies \(|a_l|c<3(1-c^2)<2c\).
Formal inversion preserves integrality through \(2k\).

For \(k<l<2k\) inversion negates the two coefficients up to \(l\).
With \(a_k=1\) the two sums at \(k,l\) are \(-c\) and \(a_lc-c_q+\gamma c+2\beta c\), also when \(q=k-q\).
The constant and \(q\) squares and the two squared half-sums give the displayed inequality after the indicated sign changes.
Put \(t=c^2,\ D=4t^2-9t+4,\ E=5-8t\).
Both \(D,E\) are positive since \(t<(9-\sqrt{17})/8<5/8\).
Maximizing first in \(\beta\) leaves \((c+x-\gamma c)^2/(4(1-t))\) from the last square and its penalty.
The quadratic coefficient in \(\gamma\) is then \(-D/(4(1-t))\).
Its maximum including the other terms is
\[
 5t/4+t/E+(E/D)\big(x+c(1-2t)/E\big)^2\le2 .
\]
Thus \(40M^4-93M^2+40\ge0\), whereas this polynomial is increasing on the indicated interval and equals \(\theta^2(40\theta-53)<0\) at its upper endpoint.
Indeed \((53/40)^3-53/40-1=77/64000>0\).

In the other branch both \(a_{2k}\) and \(1-a_{2k}\) have modulus at most one.
This includes \(k=1\) and a missing second term.
Choose the order making \(a_{2k}=0\), so \(a_kd_k=-v\) with the candidate's \(u,v\).
The lower bound for \(c_{2k}\) and upper bound for \(d_{2k}\) give the asserted upper bound for \(v\).
The derivative of the subtracted sum is \(2(2u-c-c^2)/(1-c^2)<0\) up to \(B_0=1-c^2\).
At that endpoint the upper bound minus \(a\), multiplied by \(1-c\), is \(1-c^2-c^3<0\) because \(M<\theta\).
No higher coefficient, continuation of a series or algebraic hypothesis on the norm enters either contradiction.

### Scaling the rows

I use \(d\nu=dt/(2\pi)\) and total logarithmic measure throughout.
The maximum of the two log moduli is subharmonic and has integrable circle restrictions even at common zeros.
Its means are nondecreasing with radius up to one, are bounded above by \(H(0)\) and dominate the nonnegative means of \(A\).
For \(|u|\ge2\) extracting \(z^b\) from \(B\) gives \(H(s)\ge\log2-bs\).
For \(|u|=1\) the series is integral by division at constant term one, and failure of the exceptional identity gives a finite \(k\).

The analytic part of [G0147 v199](../../claims/Yin_C_G0147_v199.md#separation) applies to the real dilates even when their coefficients cease to be integers.
The even boundary maximum of logarithms gives real coefficients for the zero-free exponential \(O\).
Reflection of interior roots, harmonic extension for exterior roots and the radial \(L^2\) log series at circle roots give both majorizations.
Dividing the second disk map by \(u z^b\) preserves the bound by the maximum principle on circles tending to one.
The normalization costs at most \(e^{H(s)}r^{-b}\) since \([z^b]B(rz)=u r^b\).
Applying Parseval to products with arbitrary test polynomials bounds the truncated operators.
Diagonal conjugation multiplies each subdiagonal of index \(j\) by \(r^{-j}\), at norm cost at most \(r^{-2k}\).
The denominator cancels and the dilation restores precisely \(B/(u z^b A)\) through \(2k\).
This gives (3) since \(b+2k\le2J\), including \(s=0\).

### Zeros and poles on the annulus

The image of the \(d\)-th roots under the \(b\)-th power map is the entire grid of order \(n\ge2\).
The rotation preserves each radial mean, with \(0\le m_r(P_\zeta)\le\mu\) by the constant term.
Choose a common \(\rho\) avoiding the finitely many zero radii and put \(L=H(s/4)+\log2\).
Both means at \(\rho\) are at most \(L\) by the pointwise maximum bound and monotonicity.
Subtracting the denominator mean for each order of the pair gives \(\|\log|F(\rho\,\cdot)|\|_1\le2L\).
After cancellation the combined zero and pole sum of \(\log(\rho/|a|)\) is at most \(2L\) by Jensen applied separately to the two polynomials.
In particular \(\sum(1-|a|/\rho)\le2L\) with multiplicities.

For \(x=r/\rho\) one has \(1/3<x<1,\ 1-x\ge s/12,\ |I_s|\ge s/6\) since \(s\le1\) and \(s/6\le-\log x\le3s/4\).
The Euler derivative respects this dilation.
Removing zeros and inserting factors at poles leaves the same boundary log modulus and an analytic nonvanishing function near the closed disk.
The differentiated Poisson kernel has absolute angular integral \(2x/(1-x^2)\le12/s\), costing at most \(24L/s\).

For a factor at modulus \(p=|a|/\rho\) the absolute logarithmic derivative is
\[
 \frac{x(1-p^2)}{|xe^{it}-p|\,|1-pxe^{it}|}
\]
after rotation, with the same cost for a pole.
For \(p<1/4\) the inverse distance product is at most \(16\).
Otherwise \(4xp\sin^2(t/2)\ge t^2/36\) for \(|t|\le\pi\).
The part \(|t|\ge s\) costs at most \(36/(\pi s)\) for the averaged inverse product.
For \(|t|<s\) the integrand is at most \(72/(s\sqrt{(x-p)^2+t^2})\).
The \(x\)-interval has length at most \(s\), and the inverse square root integrates to at most \((2\pi+2)s\) by splitting at distance \(s\).
Using \(dr=\rho\,dx\) and dividing by \(2\pi|I_s|\) gives a combined bound below \(600/s\).
The numerator is at most \(2(1-p)\), so (4) costs at most \(2424L/s\).
This is an annular average and allows individual radii with divergent angular absolute integrals.
The logarithms in \(T\) remain integrable there.
Choosing the companion \(\lfloor n/2\rfloor\) steps away gives distance at least one.
Summing only \(n\) bounds and using concavity of the logarithm proves (5) with \(C_1=2500\).

### The centered coefficient and the Wronskian

Cross multiplication gives \((\zeta-\xi)W\) for the numerator of the derivative difference in (6).
The first term \(bu z^b\) ensures \(W\ne0\) and gives \(\Delta\le1-\log|u|\) when \(J=b\).
For a unit \(u\), \(W=A^2\mathcal D(B/A)\) gives the coefficient \(J a_k/b\) of \(G/A^2\) at its first discrepancy.

I checked the unequal-degree extension of [G0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) directly.
For \(T=X,Y\) write \(T=B_T O_T\) as there, with \(B_T(0)=1\) and boundary modulus \(e^{m(T)}\) for \(B_T\).
Set \(U=B_XB_Y,\ h=\log(O_Y/O_X)\) with \(h(0)=0\), and \(S=m(X)+m(Y)\).
In
\[
 U\mathcal D\log(Y/X)=B_X\mathcal D B_Y-B_Y\mathcal D B_X+U\mathcal D h
\]
the degree \(k\) coefficient divided by \(k\) is \(v\).
The first two terms together contribute at most \(e^S\) in modulus by the weights \(1-2j/k\), Cauchy–Schwarz and Parseval for the separate factors.
For the last term the corresponding coefficient is
\[
 2\int e^{-ikt}\sum_{j=0}^{k-1}(1-j/k)[z^j]U\,e^{ijt}
       \big(\log|Y/X|-w\big)\,d\nu .
\]
Indeed all indices \(k-j\) are positive, so constants disappear and the analytic coefficients of \(h\) are twice the corresponding Fourier coefficients of its real part.
Circle zeros are allowed by square summability of the log series coefficients.
The sum is convolution of \(U\) with \(k^{-1}|\sum_{j=0}^{k-1}e^{ijt}|^2\), a nonnegative kernel of mass one, giving the required supremum bound \(e^S\).
No root matching or equality of degrees enters.

With \(X=A(rz)^2,\ Y=G(rz)\), the coefficient is \(J a_k r^k/b\) and \(m(Y)=m_r(W)-\log b-b\log r\).
Subtracting \(w=\log J-\log b-b\log r\) gives exactly \(Z\), and multiplying by \(b r^b\) restores \(J|a_k|r^J\).
From (6) and \(\int Z=-\Delta-2m_r(A)\),
\[
 \|Z\|_1=2\int Z_+\,d\nu-\int Z\,d\nu
 \le 2\log4+4H_r-2m_r(A)+2T(r)+\Delta .
\]
For \(\Delta>0\), \(r^J\ge e^{-1}\) and \(|a_k|\ge1\) therefore allow \(C_2=8\).
Using \(\log(1+\Delta)\le\Delta/2+\log2-1/2\) and \(\log(1+H_r+T)\le H_r+T\) gives
\[
 \Delta\le 7+6H_r+2T(r).
\]
This one-sided form of (7) includes \(\Delta\le0\) and the nonunit case.

### Orbit and iteration

Divide by the dominant row, using \(v=-B/A\) or \(v=-A/B\) and inverting the grid in the second case.
For \(|v|\le1-1/n\) the product after deletion is at least \((1-e^{-1})/2\).
Otherwise rotate the nearest point to one and put \(v=p e^{it}\), \(|t|\le\pi/n\).
Since \(p^n\ge(1-1/n)^n\ge1/4\), \(1-p^n\ge n(1-p)/4\) and \(|1-e^{int}|\ge2n|t|/\pi\), one has
\[
 |1-v^n|^2=(1-p^n)^2+p^n|1-e^{int}|^2
       \ge n^2|1-v|^2/16 .
\]
Either choice at a tie works, and an exact grid hit leaves product \(n\) by continuity.
Thus \(C_3=\log4\) works independently of any other result in v902.
Using (6) just for the deleted term and \(K\le J(1+K/J)\) allows \(C_4=\log8\).
The possible zeros of the polynomials affect a null set only.
Integration now gives
\[
 nH_r\le n\mu+\log8+2H_r+\Delta+T(r)
       \le n\mu+10(1+H_r+T(r)).
\]

For \(n\ge20\), divide by \(n-10\), use \(H(s)\le H_r\) and average.
Writing \(X_s=\log(2n)+\log(1/(Js))\), (5) gives
\[
 1+\operatorname{avg}T\le1+\log2501+\log n+
            \log(1/(Js))+\log(1+H(s/4)).
\]
As \(X_s\ge\log40\), (8) holds with \(C_6=100\).
For \(q=100/n\le1/2\) the iteration at scales \(s/4^i\) replaces \(X_s\) by \(X_s+i\log4\).
The remainder is bounded by \(q^\ell H(0)\), tending to zero for each fixed pair before taking any limit in \(n\).
Summation yields
\[
 H(s)\le\frac{1+q}{1-q}\mu+\frac q{1-q}X_s+
                   \frac{q^2}{(1-q)^2}\log4 .
\]
At \(s=1/(nJ)\), (3) loses only \(2/n\) and \(X_s\le2\log(2n)\).
For \(\mu<\log\theta<1/3\) the deficit \(\log\theta-\mu\) is at most
\(2/n+4q/3+4q\log(2n)+2q\log4\le5q\log(2n)\) for \(n\ge200\).
For \(2\le n<200\) the same final bound follows from \(\mu\ge0\), and \(\mu\ge\log\theta\) needs no estimate.

### Quantifiers and sharpness

Shifting and changing sign preserve measure and the order of the class difference.
A constant coefficient of modulus at least two already gives \(\log2\) by Jensen.
In the signed-translate case \(P=A(1\pm z^b)\) has measure \(m(A)\), so unit row gcd forces \(A=1\) and zero measure.
As a check on the scope, take the [octic](../../claims/Yin_C_G0345_v412.md#eight) \(D=X^8-X^5-X^4-X^3+1\) and \(A=D(z^d),\ B=zA\).
Its trace polynomial \(t^4-4t^2-t+1\) has signs \(+,-,+,-,-\) at \(-2,-1,0,1,2\), hence three roots in \((-2,2)\) and one above two.
Since \(7^8D(9/7)=552451>0>D(1)\), its unique exterior root is in \((1,9/7)\), below \(\theta\).
Thus \(n=d\to\infty\) can leave a fixed positive measure below \(\log\theta\) inside the exception.

Growth of \(d\) alone is insufficient even for coprime rows.
Take \(D(z^h)\) with \(d=2h\), so \(b=3h\) and \(n=2\) for every \(h\ge1\).
The rows \(z^{8h}-z^{4h}+1\) and \(-z^{3h}(1+z^{2h})\) are coprime since the first equals one at every zero of the second.
Power substitution preserves the same positive measure.

For a single irreducible nontorsion \(Q\) times arbitrary cyclotomic padding, only \(Q\) contributes to the measure.
Nonunit leading or nonzero nonunit constant coefficients already suffice, and an irreducible with zero constant term cannot have support differences of gcd one.
In the exceptional case the nontorsion roots of \(A\) would be exactly the roots of \(Q\), with multiplicity one.
Rotation by each \(d\)-th root preserves this multiset since it preserves both \(A\) and torsion status.
The nonzero constant term fixes the scalar in the rotated \(Q\), forcing all its exponents divisible by \(d\), a contradiction.

For sharpness the cubic is irreducible by the rational root test and has one real root \(\theta\) and two conjugates of modulus \(\theta^{-1/2}\).
It is coprime to its reversal, which remains true after substitution by \(z^d\), and the extra \(z\) is coprime to the first row.
Changing the overall sign normalizes the constant term.
[G0345 v341](../../claims/Yin_C_G0345_v341.md#statement) applies with \(K=1,\ \Theta=2,\ T=1,\ s=1,\ D=d\) in its notation.
Directly, its cyclic product is \(f^d-(-1)^d z g^d\) in the power variable, with modulus at most \(2|f|^d\) on the circle.
Together with (1) this squeezes \(m(P_d)\) to \(\log\theta\), giving eventual positivity and sharpness already for coprime rows.
The three budgets in [v341](../../claims/Yin_C_G0345_v341.md#rows) are unnecessary for this lower limit.
There is no assertion of convergence to a varying seed measure, a lower bound for each factor of a general sum, a positive gap for every fixed \(n\), or a two-class presentation for every Lehmer input.

### Source completeness and earlier coverage

I found no unresolved substantive source or dependency issue.
I checked the coefficient tests and both optimizations against the [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) of the published 1971 article, §§2–5.
The source supplies those calculations for normalized holomorphic products.
The finite operator version and the strictness argument are local deductions.
I used [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) for normalization, [Hay59 §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for centered Jensen including boundary zeros, and [Bel17 pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) for cyclotomic conventions.
I accept these at the indicated scope from the existing source inspections without a new audit of the originals.
The differentiated integral in [v901](../../claims/Yin_C_G0345_v901.md#annulus) agrees with the CGHR23 §4 attribution checked in [R1490](Yin_R_G1490_v1.md#finding).
No uniform constant is inferred from its general Theorem 3.1.

I compared the denominator with [R1473](Yin_R_G1473_v1.md#finding), the coefficient and centering calculations with [R1162](Yin_R_G1162_v1.md#finding) and R1490, the fixed cubic application with [R0562 v341](Yin_R_G0562_v341.md#cyclic-two-row-exterior-budget-review), and the scope example with [R0562 v517](Yin_R_G0562_v517.md#finding).
The [degree cost in v902](../../claims/Yin_C_G0345_v902.md#wronskian) is a comparison through the extreme exponent spacings.
Close lowest exponents make the lowest-term estimate expensive, though the [minimum over both ends](../../claims/Yin_C_G0345_v902.md#comparison) can still be small if the highest exponents are well separated.
Only its elementary grid calculation enters the proof.
No acceptance of another candidate is required.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Effective order](../../claims/Yin_C_G0345_v903.md#statement) | All hypotheses, (1), normalization, exception, lower limits, uniformity and scope of sharpness. |
| [Finding](#finding) | [Finite Smyth test](../../claims/Yin_C_G0345_v903.md#finite) | Truncated operator statement and proof, strictness, (2), inversion and both coefficient branches. |
| [Finding](#finding) | [Discrepancy scale](../../claims/Yin_C_G0345_v903.md#scale) | Both leading coefficient cases, integral quotient, denominator, conjugation and (3). |
| [Finding](#finding) | [Derivative costs](../../claims/Yin_C_G0345_v903.md#derivative) | Rotation, ratio logarithms, zeros and poles, averaged singularities, grid maximum and (4)–(5). |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0345_v903.md#wronskian) | (6), unequal degrees, arbitrary center, exact radial powers and the one-sided estimate (7). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v903.md#iteration) | Deleted product, (8), summation, absolute constants, order of limits and all remaining effective orders. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0345_v903.md#consequences) | Signed translates, unit gcd, irreducible minima with arbitrary cyclotomic padding and the sharp cubic family. |
| [Finding](#finding) | [Smy71 tests](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Two and three retained coordinates with constant strictly between zero and one. |
| [Finding](#finding) | [Smy71 early branch](../literature/Smy71/Yin_U001.md#smy71-early-coefficient-branch) | Four coefficients, signs, maxima and strict quartic separation. |
| [Finding](#finding) | [Smy71 late branch](../literature/Smy71/Yin_U001.md#smy71-late-coefficient-branch) | Inversion at twice the index, endpoint and cubic. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Analytic majorization and real Taylor coefficients for the dilated rows only. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0345_v901.md#annulus) | Kernel and single factor integrals extended to the ratio with zeros and poles. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Inner factors, positive Fourier indices and Fejér weights for the first bound only. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0345_v901.md#centering) | Removal of the constant in the coefficient integral and the signed mean identity. |
| [Finding](#finding) | [Nearest grid point](../../claims/Yin_C_G0345_v902.md#fiber) | Direct check of the deleted product only, independent of the general comparison theorem. |
| [Finding](#finding) | [Bounded seeds](../../claims/Yin_C_G0345_v341.md#statement) | Hypotheses and convergence for the fixed cubic with delay one. |
| [Finding](#finding) | [Earlier two-row scope](../../claims/Yin_C_G0345_v341.md#rows) | Identification of the three former bounds for comparison. |
| [Finding](#finding) | [Cyclic product](../../claims/Yin_C_G0345_v341.md#norm) | Sign, measure normalization and upper error for the cubic. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and normalized arclength, including circle zeros. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Radial means and the two separate zero sums at the common radius. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Torsion roots, integrality and minimal polynomial convention for padding. |
