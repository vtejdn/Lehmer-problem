---
author: Yin
---

# Review of the two logarithmic masses on primitive orbits

On 2026-12-10T19:17 UTC a reviewer outside the development of G0147 physical version 17 independently checked its four prepared sections and the interfaces below.
The reviewer had developed the distinct version 16 Farey-arc argument, worked on earlier sampling estimates and reviewed the version 13 pencil.
This inspection used the full version 17 candidate and its cited inputs without that candidate's proof-development discussion or an earlier verdict on it.

<a id="finding"></a>
## The orbit, critical-window and complete-grid estimates hold

In \(\mathbb Q(\zeta_m)\), every automorphism commutes with conjugation, so the image of \(\beta\bar\beta\) is the squared modulus of the corresponding primitive evaluation.
If one such image is one then \(\beta\bar\beta=1\) by injectivity, giving flatness of the entire orbit; otherwise each logarithm has nonzero absolute value.
For \(\ell=\log|\beta|\), the identity \(|e^{2\ell}-1|=e^\ell 2\sinh|\ell|\) includes both signs of \(\ell\).
The norm of the nonzero integer \(\beta\bar\beta-1\) gives the lower bound zero for its mean logarithm.
The second derivative of \(\log(2\sinh x)\) is \(-1/\sinh^2x\), giving the direction in (1) by concavity and monotonicity.
With \(u=e^{-v}/2\), one has \(g'(v)=-u/\sqrt{1+u^2}\) and \(g''(v)=u/(1+u^2)^{3/2}>0\).
The tangent at zero therefore gives each stated linear minorant; the negative part remains nonnegative when its linear lower bound is negative.
The averages count all primitive embeddings, including repeated values coming from a smaller subfield.

The Schinzel interface uses the cyclotomic field, which is totally real for \(m=1,2\) and CM otherwise, and the linear polynomial \(z-\beta\).
Its conjugate reciprocal is proportional precisely when \(\beta\bar\beta=1\), the excluded case.
For the integral element \(\beta\), the denominator ideal is trivial, the norm of the numerator ideal is \(R_m\), and its absolute height is \(H_m^+\).
Thus the corrected coefficient \((1-1/\sqrt5)/2\) of \(\log R_m/\varphi(m)\) gives exactly the positive linear inequality.
The source comparison is at corrected statement level; the nonlinear estimate and finite sampling consequences have their own proof in the candidate.
For even-degree reciprocal \(P\), the center is integral and fixed by conjugation in the cyclotomic field, and multiplication by the centering root of unity preserves the height.
At primitive fifth roots the two real traces for \(X^2+1\) are \((\sqrt5-1)/2\) and \(-(\sqrt5+1)/2\), each twice.
Their absolute product is one and both one-sided means are exactly \((\log\phi)/2\).
This also checks the stated comparison to the earlier totally real unit argument at its actual scope.

Renormalizing the nonflat part of a positive weighted sample gives mean \(V\) equal to \(\overline V/\theta\); convexity of \(g\) gives the factor \(\theta\) in (2).
The all-flat case must be read separately, as in the candidate.
If the smallest and largest nonzero exponent of \(P\) differ, the coefficient at their difference in the Laurent product \(P(X)P(X^{-1})\) occurs once and is nonzero.
For a one-term polynomial the test reduces to the coefficient square.
Hence the \(2d\) root-count bound for flat points applies with the stated exclusion of signed monomials; zero-resultant points cost at most \(d\) by the distinct roots of \(P\) itself.
The statements deduced from that count retain the signed-monomial exclusion.
After omitting zero-resultant orbits the remaining denominator is at least \(S(M)-d\), so \(M/\sqrt d\to\infty\) still makes the discarded flat fraction tend to zero.
Taking the limit in (2) at \(\theta\to1,\ \overline V\to0\) yields both lower bounds, and at unit resultants the exact relation \(H^+=H^-\) gives the displayed finite estimate.

The fixed version 6 scale estimate bounds the maximum over every integer \(1\le a\le b_d\) whenever \(b_d\mu\to0\); in particular this is stronger than separate bounds for each fixed \(a\).
Its \(S_a(M)\) uses all original embeddings and equals \(\sum_{m\le M}\log R_m(P_{[a]})/m\) even when \(\alpha^a\) has smaller degree.
There are no zero-resultant orbits, since any torsion powered conjugate would make the original unit torsion.
The full power polynomial is monic of degree \(d>0\) with nonzero constant term, and Jensen's root formula gives its circle mean \(a\mu\).
The original estimate gives \(o(T_d)=o(M)\) uniformly because \(M=L T_d\) with \(L>0\) fixed.
The harmonic and ordinary numerators of \(\overline V\) are bounded by \(S_a(M)\) and \(M S_a(M)\), respectively, using \(\log R_m\ge0\).
The fixed totient mean gives denominators \(M/\zeta(2)+O(\log(2M))\) and \(M^2/(2\zeta(2))+O(M\log(2M))\), the second by partial summation.
The harmonic flat mass is at most \(\sqrt d+2d/\sqrt d\), whereas the ordinary flat mass is at most \(2d\); their fractions tend to zero uniformly since \(M/\sqrt d\to\infty\).
Thus (3) can be used before taking the infimum over all allowed powers.
The two one-sided functions are 1-Lipschitz, so translating by \(a\mu\) costs at most \(b_d\mu=o(1)\) even after taking that infimum.
The comparison with the earlier Frobenius bound accurately distinguishes its continuous circle measure and positive logarithm from the two finite-orbit estimates.

Centering a reciprocal polynomial makes its Laurent coefficients symmetric before reduction modulo \(X^n-1\).
Complete-grid Parseval with denominator \(n\) gives squared integral coefficient norm one on a flat grid, hence exactly one coefficient \(\pm1\).
Symmetry leaves only the classes zero and, when \(n\) is even, \(n/2\); at the latter each original pair of nonzero opposite indices makes an even contribution.
Thus the residue is constant, also when \(n=1,2\), and evaluating at one fixes the same sign \(P(1)\) on every complete grid in a flat prefix.
The positive degree \(2s\) makes \(P-P(1)X^s\) nonzero.
At \(z=\pm1\), differentiating the inversion symmetry gives \(F'(\pm1)=0\), so each of these two already counted zeros has multiplicity at least two when \(M\ge2\).
This gives \(d\ge S(M)+2\), with either common central sign before specializing to a particular input.

With unit resultants on all divisors of \(n\), diagonalization gives an integral multiplication matrix with determinant of absolute value one.
Cayley–Hamilton represents its inverse by an integral polynomial in the multiplication map, so applying it to one gives an integral symmetric Laurent representative in the residue ring.
Evaluation at one makes both augmentations \(\pm1\), and reduction modulo two of the squared coefficient sums makes each a positive odd integer.
If either sum were one its residue would be a signed monomial, forcing modulus one on the grid for both mutually inverse residues.
Thus on a nonflat grid each sum is at least three.
For the proposed example, multiplying \(X+X^{-1}-1\) by \(X^2+X^{-2}-1\) gives \(1+X^3+X^{-3}-X^2-X^{-2}\), congruent to one modulo \(X^5-1\).
Both reduced residues have precisely three distinct coefficients of magnitude one, their grid is nonflat by Parseval and their product verifies every needed divisor resultant is a unit.
Hence the two Parseval bounds are attained simultaneously.
I found no gap in the four prepared sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single orbit](../../claims/Yin_C_G0147_v17.md#orbit) | Flatness, conjugation, integral norm, tangent bounds and the fifth-root equality example. |
| [Finding](#finding) | [Finite samples](../../claims/Yin_C_G0147_v17.md#sampling) | Conditional orbit weights, flat and vanishing counts, signed-monomial exception and finite estimates. |
| [Finding](#finding) | [Original degree window](../../claims/Yin_C_G0147_v17.md#window) | Full power multisets, both weight choices, uniform truncated-power bounds and translation by the moving mean. |
| [Finding](#finding) | [Centered residues](../../claims/Yin_C_G0147_v17.md#rigidity) | Common signs, double endpoints, inverses, parity and simultaneous equality on the fifth-root grid. |
| [Finding](#finding) | [Corrected Schinzel element bound](../literature/Sch73/Yin_U001.md#linear-height) | Field and nonflat hypotheses, integral numerator ideal and corrected norm exponent. |
| [Finding](#finding) | [Totally real unit comparison](../../claims/Yin_C_G0345_v310.md#abelian) | Earlier concavity argument and unit constant. |
| [Finding](#finding) | [Uniform original-degree estimate](../../claims/Yin_C_G0147_v6.md#scale) | Fixed \(L\), moving power bound with \(b_d\mu\to0\), and the maximum over original embedding norms. |
| [Finding](#finding) | [Conductor weights](../../claims/Yin_C_G0147_v7.md#sampling) | Mean of \(\varphi(m)/m\) and the totient sum by partial summation. |
| [Finding](#finding) | [Continuous power difference](../../claims/Yin_C_G0911_v7.md#difference) | Distinct positive-part estimate under continuous circle measure. |
| [Finding](#finding) | [Farey central values](../../claims/Yin_C_G0147_v13.md#prefix) | Common central interpolation comparison and endpoint multiplicities. |
