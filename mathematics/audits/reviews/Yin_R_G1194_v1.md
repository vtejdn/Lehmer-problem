---
author: Yin
---

# Testing a denominator with fixed angular degree

On 2026-12-10T14:08 UTC a reviewer outside the development of G0916 physical version 7 independently examined all three sections and the cited same-angle cost and earlier power-orbit interfaces.
The review used the fixed registration texts of the bandwidth and same-angle cost results and the registered prior orbit result.
The reviewer previously reviewed the sharp prefix construction in physical version 6 and received no proof-development discussion for physical version 7.

<a id="finding"></a>
## The obstruction holds for every test, and one sample attains every prescribed split

For any real rational-coefficient polynomial of degree \(d\) with leading coefficient one and constant coefficient \(\pm1\), the top Laurent coefficient of \(P(z)P(1/z)\) is its constant coefficient.
The integral symmetric Laurent basis \(1,z^j+z^{-j}\) gives a polynomial in \(T=2+z+z^{-1}\) of degree \(d\) with that same leading coefficient, because the trace polynomial at positive index \(j\) is monic of degree \(j\).
This also works for constant cyclotomic products by direct inspection.
Before any cancellations the squared corrected modulus \(B/C\) therefore has numerator and denominator with unit leading coefficients, degree difference \(\Delta=d+\deg H-\deg J\), and zero denominator log integral.
Expanding any integral \(G\) in its second variable and clearing its denominator to the largest exponent \(k\) gives degrees \(k\deg C+i\Delta+\deg A_i\) for the nonzero terms.
If \(\deg_TG<|\Delta|\), no two such degrees coincide, since their coefficient-degree offsets differ by at most \(\deg_TG\).
This checks either sign of the degree difference, arbitrary second-variable degree and missing powers in \(G\).
The unique highest term has nonzero integer leading coefficient, and Jensen applied to the highest Laurent coefficient gives nonnegative logarithmic measure.
The case \(\Delta=0\) claims only the trivial necessary angular degree zero.
Since \(|\Delta|\ge d-\deg J\), the asserted weaker budget with a denominator correction follows.

For the attaining sample, the centered real expression at every midpoint is strictly negative because its first two terms total \(-4\) and the perturbation is less than four.
At the nonzero grid points it is positive by the strict choice of \(c\), including the grid points closest to zero.
There are two disjoint sign-changing open half-grid intervals adjoining each such point.
The resulting \(2m-2\) circle roots together with the positive root between zero and one and its reciprocal exhaust degree \(2m\) and force simplicity.
The prescribed reciprocal perturbation preserves the strict signs and the entire coefficient segment through \(m-2\).
The free paired numerator can be chosen even and prime to three and the central numerator a multiple of four for arbitrarily large \(e\), since the admissible numerators in each position have bounded gaps.
At one the free pair contributes zero modulo four and both endpoints contribute one, while modulo two the polynomial is \(1+z^{2m}\).
Translation therefore gives only the leading monomial modulo two and a constant of valuation exactly one, as required for Eisenstein over the two-local integers.
The unpaired real exterior root is unique in modulus and its power fiber is a singleton for every exponent.
All fibers have the same cardinality by irreducibility and Galois equivariance, so every power retains the degree.
As the perturbations and \(\lambda\) tend to zero the positive exterior root has limit one, the only positive root of the limiting polynomial.

For each prescribed \(a\), powering the \(m\)-th roots of unity gives all \((m/g)\)-th roots with multiplicity \(g\), doubled in \(P_0\).
For \(m/g\ge2\) the binary factor degrees \(1,1,2,\ldots,(m/g)/2\) yield every degree through \(m/g\) in one copy.
For \(m/g=1\) one copy has just the factor \(z-1\).
Repeating the copies covers every degree \(0\le s\le 2m\).
The complementary squared modulus has exact \(T\)-degree \(d-s\) with unit leading coefficient, including the constant one when \(s=d\).
The affine test in the text composes to the full difference of squared moduli divided by \(|J|^2\).
Its numerator is nonzero by the off-circle root and is uniformly smaller than \(e^{-L}\) simultaneously for the finite power list by coefficient continuity.
The possible circle zeros of \(J\) are harmless in the logarithmic integral since \(m(J)=0\).
This covers \(s=0,d\) and every intermediate division with the same seed.

At fixed degree the centered logarithm of each linear factor has nonzero Fourier coefficients bounded in modulus by \(1/(2|n|)\) after radial reflection.
Each coefficient converges with the roots even at a multiple limiting circle root.
Square summability and the finite number of terms give the asserted \(L^2\) limit for all prescribed exponents.
The uncentered log distance of the squared observations also tends to zero in \(L^1\), since the removed means differ by \(2a\,m(P)\to0\).
The limiting cyclotomic observation has zero cost, whereas the attained negative test forces positive cost for the rational sample by the exact fixed-observation theorem.
The exclusion radius from that theorem may therefore depend on the sample, even at this fixed degree.
For comparison, subtracting the limiting cyclotomic log is an admissible signed correction that makes the centered difference small in \(L^2\) on this family.
The independent simultaneous separation construction of the preceding physical version supplies different samples and inherits only the universal degree obstruction asserted here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Test-degree obstruction](../../claims/Yin_C_G0916_v7.md#budget) | Full test polynomial, both signs and equality of the degree difference, no cancellation requirement and positive powers. |
| [Finding](#finding) | [Attaining every split](../../claims/Yin_C_G0916_v7.md#sharpness) | Grid signs, reciprocal perturbation, exact denominator, Eisenstein, powers and all correction degrees for the common sample. |
| [Finding](#finding) | [Boundary of the comparison](../../claims/Yin_C_G0916_v7.md#limits) | Reflected-factor \(L^2\) convergence, excluded neighborhood and the separate orbit examples. |
| [Finding](#finding) | [Exact unrestricted test cost](../../claims/Yin_C_G0922_v2.md#cost) | Minimum for a fixed positive rational observation with no bound on the angular variable. |
| [Finding](#finding) | [First-moment neighborhood](../../claims/Yin_C_G0922_v2.md#neighborhood) | Sample-dependent exclusion of zero-cost observations and its uncentered logarithmic metric. |
| [Finding](#finding) | [Earlier separated orbit family](../../claims/Yin_C_G0916_v6.md#length) | Applicability of the obstruction to the powered inputs and the separate signed-sum quantifiers. |
