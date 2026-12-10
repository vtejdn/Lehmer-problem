---
author: Yin
---

# A positive logarithmic tail for every signed cyclotomic correction of a small reciprocal unit

<a id="tail"></a>
## Failure of uniform integrability

Let \(P\) be the monic reciprocal minimal polynomial of a nontorsion algebraic unit, and suppose that no quotient of two distinct roots is a root of unity.
Let \(C_+,C_-\) be arbitrary products of cyclotomic polynomials, including empty products, and let \(h\ge1\) be an integer.
Normalize \(F=P^h C_+/C_-\) by a sign so that \(F(0)=1\).
With probability circle measure \(\nu\), set
\[
 \mu=h\,m(P)>0,\qquad f(t)=\log|F(e^{it})|-\mu,\qquad L=\log(1/\mu).
\]
There are absolute constants \(c,\delta,\mu_0>0\) such that whenever \(0<\mu<\mu_0\),
\[
    \int_{\{|f|>\exp(cL\log\log L/\log L)\}} |f|\,d\nu\ \ge\ \delta .   \tag{1}
\]
All numerator and denominator multiplicities are unrestricted.
In particular the centered boundary logarithms fail uniform integrability along every such sequence with \(\mu\to0\), for every choice of the corrections.
For any nonnegative Young function with \(\Phi(t)/t\to\infty\), (1) implies \(\int\Phi(|f|)\,d\nu\to\infty\).
The proof also gives \(\|f\|_2\ge\exp(cL\log\log L/\log L)\) after reduction of the absolute constant.
Thus the bounded-\(L^2\) hypothesis in the [single-window prime count](Yin_C_G0909_v3.md#spectrum) is excluded for these inputs at sufficiently small measure.

If the seed is a full power \(P_{0,[a]}\) of a reciprocal unit minimum \(P_0\) satisfying the same root-quotient hypothesis, its powered conjugates are all distinct and still have no root-of-unity quotient.
Transitivity makes the full power polynomial a minimum, so (1) applies with \(\mu=ha\,m(P_0)\), even when \(h,a\) vary.
The estimate concerns the unscaled logarithm and the actual measure \(\mu\) of its noncyclotomic part.
The [closure theorem for normalized products](Yin_C_G0912_v5.md#closure) permits a different operation in which a logarithm is divided by the varying integer used to realize a correction.

<a id="mixed"></a>
## A boundary test for each divisor of a prime product

Fix \(s\ge4\) and \(s\) distinct primes in \([s^2,2s^2]\), with product \(r\).
Write \(K=\prod_{p\mid r}(1+1/p)\le e\) and \(\sigma(k)=\sum_{b\mid k}b\).
For each divisor \(k\mid r\) satisfying \(2^s\sigma(k)\mu\le\log 2\) there is a linear operator \(B_k\) on circle functions such that
\[
                            \|B_k f\|_1\ge1/8 .                          \tag{2}
\]

Factor \(F\) into signed factors \(1-\alpha z\) with constant term one and let \(F_b\) replace each \(\alpha\) by \(\alpha^b\).
These are rational functions with numerator and denominator in \(\mathbb Z[z]\), both normalized at zero.
For \(k\mid r\), with \(\mu_{\rm M}\) the Möbius function, put
\[
                 R_k(z)=\prod_{b\mid k} F_b(z)^{\mu_{\rm M}(k/b)} .
\]
The [first coprime coefficient argument](Yin_C_G0904_v239.md#frobenius) provides a least positive integer \(g\) coprime to \(r\) with \(\ell_g=[z^g]\log R_k\ne0\), and \(|\ell_g|\ge k\).
Here is its application with the possible repeated factor \(P^h\).
In the integer Taylor series ring, \(F_{bp}\equiv F_b\bmod p\), and pairing divisors shows \(R_k\equiv1\bmod p\) for every \(p\mid k\).
Consequently \(j[z^j]\log R_k\in k\mathbb Z\).
Successive integral cancellation gives the formal factorization \(R_k=\prod_{j\ge1}(1-z^j)^{v_j}\) with \(v_j\in\mathbb Z\).
Before the first nonzero coprime coefficient, induction over the integers coprime to \(r\) gives \(v_j=0\) at those indices, since every divisor of a coprime index is coprime.
Thus \(\ell_g=-v_g\) is an integer and \((g,k)=1\) makes it divisible by \(k\).

For existence, choose primitive roots \(\zeta_p\) of orders \(p\mid r\) and act successively on a rational function by \(R(z)\mapsto R(z)/R(\zeta_p z)\).
The resulting rational function for \(R_k\) is nonconstant.
At the largest base modulus, strictly greater than one, only the noncyclotomic factors of \(F_k\) occur.
Their \(k\)-th powered bases are distinct up to roots of unity, and their rotations by the different subset products of the \(\zeta_p\) are distinct.
Each surviving factor there has nonzero signed multiplicity of absolute value \(h\).
This excludes cancellation even in the presence of arbitrary cyclotomic denominators.
The logarithmic coefficient after rotation is \(\ell_j\prod_{p\mid r}(1-\zeta_p^j)\), which vanishes unless \((j,r)=1\), proving existence of \(g\).

Now choose the primitive \(\zeta_p\) separately for this \(k\) so that \(|1-\zeta_p^g|=2\cos(\pi/(2p))\), possible since the primes here are odd and \(p\nmid g\).
The product of the cosines is at least \(1-(\pi^2/8)\sum_{p\mid r}p^{-2}\ge3/4\).
Write the rotated rational function as \(N/D\), using the unreduced products of all numerator and denominator factors with constant terms one.
There is at least one rotation, and the even and odd subsets occur equally often, so these polynomials have the same degree.
The first differing coefficient has magnitude at least \((3/4)2^s k\), since the coefficient at \(g\) of \(\log(N/D)\) equals that of \(N-D\) and all earlier coefficients vanish.
The sum of their logarithmic measures is
\[
                     M=m(N)+m(D)=2^s\sigma(k)\mu\le\log2 .
\]
Indeed the powers at index \(b\) contribute \(b\mu\) in total, the rotations preserve this, and the cyclotomic factors have measure zero.
The [first-coefficient inequality](Yin_C_G0917_v5.md#coefficient), in the form
\[
    |[z^g](N-D)|\le e^M\bigl(1+2\|\log|N|-\log|D|\|_1\bigr),
\]
therefore gives a lower bound on the actual boundary logarithm of the ratio.
The inequality allows complex coefficients, common factors and zeros on the circle.

For \(b\ge1\) put \(T_b u(t)=b^{-1}\sum_{j=0}^{b-1}u((t+2\pi j)/b)\).
Let \(\mathcal D_k=\prod_{p\mid r}(I-\mathcal R_{\zeta_p})\), where \(\mathcal R_\zeta u(t)=u(t+\arg\zeta)\) and the rotations are those chosen for this \(k\).
Factorization over the \(b\)-th roots gives \(\log|F_b|=bT_b\log|F|\) on the circle almost everywhere, with the signed factors included.
The rotation differences kill the constants, so with
\[
     B_k u=\frac{\mathcal D_k}{2^s}
              \sum_{b\mid k}\mu_{\rm M}(k/b)\frac b k\,T_bu
\]
one has \(2^s k B_k f=\log|N|-\log|D|\).
The preceding coefficient bound gives \(\|B_k f\|_1\ge3/16-1/(2^{s+1}k)\ge1/8\), proving (2).

<a id="operators"></a>
## Two bounds on the same family of operators

Each rotation is an isometry and each \(T_b\) an \(L^1\) contraction.
Therefore \(\|B_k u\|_1\le(\sigma(k)/k)\|u\|_1\le K\|u\|_1\).
The joint quadratic bound is
\[
                      \sum_{k\in\mathcal K}\|B_k u\|_2^2\le K^2\|u\|_2^2, \tag{3}
\]
where \(\mathcal K\) is any set of eligible divisors.
Indeed the Fourier multiplier of \(\mathcal D_k/2^s\) has magnitude at most one and vanishes on every frequency sharing a prime factor with \(r\), including zero.
For \(b\mid r\) set \(X_b^2=\sum_{n\in\mathbb Z,\,(n,r)=1}|\widehat u(bn)|^2\).
These sets of frequencies are disjoint as \(b\) varies, because \(\gcd(|bn|,r)=b\).
The Fourier coefficients of \(T_bu\) are \(\widehat u(bn)\), so
\[
                \|B_k u\|_2\le\sum_{b\mid k}(b/k)X_b .
\]
For each \(j\mid r\) the vector with entries \(X_{k/j}\) when \(j\mid k\) and zero otherwise has Euclidean norm at most \((\sum_{b\mid r}X_b^2)^{1/2}\).
Summing these shifted vectors with weights \(1/j\) and keeping the coordinates in \(\mathcal K\) gives (3) by the triangle inequality and Parseval.
The [earlier valuation decomposition](Yin_C_G0904_v239.md#angles) concerns radial projections and a finite frequency window.
Here (2) and (3) apply to the boundary log of the rational function itself and also control what remains of each observation after truncation in value.

<a id="truncation"></a>
## The logarithmic height of the escaping mass

For a nonempty set of eligible divisors put \(T=\sqrt{|\mathcal K|}/(32e)\) and \(\delta=1/(16e)\).
If \(\int_{|f|>T}|f|\,d\nu<\delta\), the truncation \(u=f\,1_{\{|f|\le T\}}\) satisfies \(\|B_k u\|_1\ge1/16\) for every \(k\in\mathcal K\), by (2) and the individual \(L^1\) bound.
Then (3) and \(\|u\|_2\le T\) would imply \(\sqrt{|\mathcal K|}/16\le K T\le\sqrt{|\mathcal K|}/32\).
Thus the tail at \(T\) has mass at least \(\delta\).
Without truncation (2) and (3) give \(\|f\|_2\ge\sqrt{|\mathcal K|}/(8e)\).

For sufficiently large \(L\) take \(s=\lfloor L/8\rfloor\) and \(t=\lfloor L/(8\log L)\rfloor\).
The [prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) supplies at least \(s\) primes in \([s^2,2s^2]\).
Use the divisors \(k\) of \(r\) supported on exactly \(t\) of those primes.
Since \(\sigma(k)\le e(2s^2)^t\), the logarithm of \(2^s\sigma(k)\mu\) is at most \(-L+s\log2+t\log(2s^2)+1\), which is at most \(-L/2\) for all sufficiently large \(L\).
Thus all these divisors are eligible, even when \(2^s\sigma(r)\mu\) is large.
The number of rows satisfies \(|\mathcal K|=\binom{s}{t}\ge(s/t)^t\), by comparing each factor \((s-j)/(t-j)\) with \(s/t\) for \(0\le j<t\).
Here \(s/t\sim\log L\), so \(\log|\mathcal K|\gg L\log\log L/\log L\).
For an absolute \(c>0\) the resulting \(T\) is at least \(\exp(cL\log\log L/\log L)\), proving (1).
The tail estimate forces escape of absolute first moment at increasing levels.
It permits that escaping mass to stay bounded and leaves the existence of reciprocal units of arbitrarily small positive measure unresolved.

## Assessment history

### Decision signed-logarithmic-tail

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:38 |
| status | proved |
| reason | Simultaneous Frobenius differences at sparse sets of primes force a fixed absolute first moment above the stated threshold after every signed cyclotomic correction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Absolute first-moment tail](#tail) | Absolute first-moment tail. |
| argument | [Frobenius and rotation differences](#mixed) | Frobenius and rotation differences. |
| argument | [Joint quadratic estimate](#operators) | Joint quadratic estimate. |
| argument | [Truncation and sparse divisor count](#truncation) | Truncation and sparse divisor count. |
| dependency | [First coefficient prime to the selected orders](Yin_C_G0904_v239.md#frobenius) | First coefficient prime to the selected orders. |
| dependency | [First unequal coefficient for complex polynomials](Yin_C_G0917_v5.md#coefficient) | First unequal coefficient for complex polynomials. |
| dependency | [Primes in the prescribed interval](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Primes in the prescribed interval. |
| review | [Independent review](../audits/reviews/Yin_R_G1171_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-signed-logarithmic-tail)
