---
author: Yin
---

# Review of the width of a finite rotation fiber

At 2026-12-10T14:09 UTC the reviewer examined all four sections submitted for \(G0922\), physical version 3.
The reviewer had independently examined the range and endpoint examples in physical version 1 and developed the separate denominator-cost statement in physical version 2.
The reviewer did not participate in developing the rotation-fiber estimates and received this text without development discussion or a prior finding on its proof.

<a id="finding"></a>
## Rotation-order averages, the moving interval and powered units

The geometric-mean bound holds with constants \(\log 4-(2/n)\log 2-2b\) under the stated trivial-stabilizer hypothesis.
With a nontrivial stabilizer it applies to the number of distinct translates when that number is at least two.

### Arithmetic estimates for rotations

For \(B=b_0z^v+\cdots\), the Laurent expansion of \(T\) exists at zero with exponents bounded below.
Noninvariance under \(\xi\) ensures that an exponent with \(t_\ell(1-\xi^\ell)\ne0\) occurs.
At the first such exponent, multiplication by \(B(z)B(\xi z)\) gives initial coefficient \(b_0^2\xi^v t_\ell(1-\xi^\ell)\).
After a monomial shift the initial coefficient bounds the logarithmic measure below by Jensen, and the two denominator measures each equal \(b\).
When \(b_0=\pm1\), division of integral formal series after a monomial shift gives integral Laurent coefficients.

The Laurent cross numerator vanishes on \(x=y\), so clearing Laurent exponents and dividing by \(x-y\) gives an integral Laurent quotient \(C\).
For each primitive \(q\)-th root \(\xi\), the factor \(C(z,\xi z)\) is nonzero since the rational translates are different.
The product over the primitive roots has coefficients that are algebraic integers and Galois invariant, hence integers, so its measure is nonnegative.
The discarded factors have moduli \(|1-\xi|\) on the circle and contribute \(\log\Phi_q(1)\) in total.
The denominator contributes \(2\varphi(q)b\).
This establishes the bound by order without assigning integral coefficients to the individual specialized factors.

### The constant and the stabilizer

All pairwise differences are nonzero rational functions and have integrable log absolute values.
The translates are therefore finite and pairwise distinct simultaneously outside a finite subset of the circle.
Among ordered pairs there are \(n\) copies of each nonidentity displacement, with the same measure by Haar invariance.
Dividing by two and using \(\prod_{q\mid n,\,q>1}\Phi_q(1)=n\) yields
\(\int\log\Delta_n\ge(n/2)\log n-n(n-1)b\).
This includes \(n=2\), where a self-inverse displacement still counts twice among ordered pairs.

On the interval determined by the \(n\) values at any admissible angle, the polynomial \(2c^j\mathcal T_j((2x-l-u)/(u-l))\) is monic because its leading coefficient is \(2c^j\,2^{j-1}(2/(u-l))^j=1\).
Its norm at every one of the sample points is at most \(2c^j\), with \(c=W_n/4\).
The triangular basis change preserves the determinant even though the basis now depends on the angle.
Hadamard gives upper log bound \((n/2)\log n+(n-1)\log2+(n(n-1)/2)\log(W_n/4)\).
The positive logarithm of the width is integrable by the maximum of finitely many positive logarithms, and the negative part is bounded by that of any one pairwise distance.
The two determinant estimates cancel \((n/2)\log n\), and division by \(n(n-1)/2\) leaves precisely the two subtractions in (1).

For the subgroup of order \(s\), the product of the denominator over that subgroup is an invariant rational-coefficient Laurent polynomial by Galois permutation.
Multiplying by \(T\) gives an invariant Laurent numerator by the original presentation.
Both are Laurent polynomials in \(z^s\), since a nonzero coefficient in an invariant polynomial must have exponent divisible by \(s\).
Take a reduced and jointly primitive presentation \(A_0/B_0\) in the new variable.
Substitution preserves coprimality over \(\mathbb Q[z,z^{-1}]\) by a Bézout identity and preserves joint coefficient content.
Thus the substituted pair is coprime in the integral Laurent unique factorization domain, and cross multiplication gives a common integral Laurent multiplier in the original presentation.
Its measure is nonnegative, so \(m(B_0)\le b\) by multiplicativity and Haar invariance under powering.
Raising arguments to the \(s\)-th power turns the \(n\) rotations into \(m=n/s\) rotations, each repeated \(s\) times.
The induced stabilizer is trivial by the definition of the full original stabilizer.
For \(m=1\) the width vanishes identically away from poles.

### Powered inputs and equality cases

The off-circle support of \(|P_{[a]}^hD|^{\pm2}\) is exactly the off-circle support of \(P_{[a]}\) since the powered polynomial is reciprocal and every zero or pole of \(D\) is a root of unity.
A stabilizing rotation of order \(q>1\) would send an off-circle root to a distinct such root, while their \(q\)-th powers coincide.
This contradicts the full conjugate degree at \(aq\).
For the positive square the cyclotomic denominator has measure zero.
For the inverse square the denominator has measure \(2ha\mu\), giving the subtraction \(4ha\mu\) in (5).
These observations allow any signed cyclotomic product in each instance.
The positive-measure reciprocal irreducible has even degree because odd degree would force the factor \(z+1\).
The signed inverse \(z^{d/2}/P_{[a]}\) is real on the circle, has the same obstruction to a stabilizer, and has denominator measure \(a\mu\).
In the absence of circle roots its sign is constant, so taking the absolute value preserves each width.

For \(T=z+z^{-1}\) the two-point width is \(4|\cos t|\), of log integral \(\log2\).
For large \(n\) the mesh comes within \(\pi/n\) of both extrema, giving \(4\cos(\pi/n)\le W_n\le4\) uniformly.
For \(T=1/(c+z+z^{-1})\), \(c\ge3\), the difference at the nontrivial two-fold rotation has numerator \(-2(z+z^{-1})\), of measure \(\log2\), while the translated and untranslated denominator polynomials each have measure \(b\).
This proves the exact two-point equality \(\log2-2b\).
The finite sharpness assertion is for two points and the asymptotic assertion is for the zero-cost limiting constant.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fiber width and stabilizer](../../claims/Yin_C_G0922_v3.md#width) | Domain, integrability, subgroup descent, reduced denominator cost and the one-value case. |
| [Finding](#finding) | [Bounds by exact order](../../claims/Yin_C_G0922_v3.md#rotations) | Initial Laurent coefficient, integer-series hypothesis, divisibility, Galois product and denominator charges. |
| [Finding](#finding) | [Moving interval determinant](../../claims/Yin_C_G0922_v3.md#determinant) | Pair multiplicities, cyclotomic product, monic basis, Hadamard exponents, cancellation and geometric mean. |
| [Finding](#finding) | [Powered-unit applications](../../claims/Yin_C_G0922_v3.md#powers) | Both squares, signed inverse, arbitrary cyclotomic corrections, full-power stabilizer argument, two sharpness examples and their stated ranges. |
| [Finding](#finding) | [Earlier powered comparison](../../claims/Yin_C_G0922_v1.md#shared-angle) | Reciprocal off-circle support and zero-measure cyclotomic numerator and denominator factors. |
| [Finding](#finding) | [Full-circle range](../../claims/Yin_C_G0922_v1.md#range) | Scope of the earlier whole-circle comparison for the inverse modulus. |
| [Finding](#finding) | [Quadratic family](../../claims/Yin_C_G0922_v1.md#endpoints) | Positive trace on the circle and denominator measure for the two-point example. |
