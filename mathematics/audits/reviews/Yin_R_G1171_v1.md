---
author: Yin
---

# Escape of the absolute first moment after signed cyclotomic correction

An agent outside the development of G0909 version 4 independently reviewed all four sections of the registered claim on 2026-12-10 at 12:34 UTC.
The reviewer received the fixed argument, the requested checking scope and access to its cited inputs, without a substantive development exchange on the argument.
The reviewer had previously independently checked the first-coefficient estimate and the normalized closure result used here.

<a id="finding"></a>
## The sparse divisor count gives the stated tail level with fixed positive mass

The bound holds for the centered logarithm of every permitted signed rational correction, uniformly over multiplicities.
The same proof gives the stated lower bound for its \(L^2\) norm.
The escape of mass is conditional on the indicated small-measure inputs and does not settle whether they occur for arbitrarily small positive measure.

### A nonzero coefficient for every eligible divisor

All numerator and denominator factors can be taken with constant term one, so the signed power products have integral Taylor expansions at zero.
Powering their bases once by \(p\) raises each symmetric coefficient to its \(p\)-th power in characteristic \(p\).
Pair the divisors of the squarefree \(k\) that differ by a factor \(p\) to obtain \(R_k\equiv1\bmod p\) for every \(p\mid k\).
Differentiation and division by \(R_k\) in the integral series ring give \(n[z^n]\log R_k\in k\mathbb Z\), also for \(k=1\).
In the successive integral factorization into \((1-z^j)^{v_j}\), all proper divisors of the first surviving coprime index are themselves earlier coprime indices.
Induction makes their exponents zero, so \(\ell_g=-v_g\) is integral and \(k\mid \ell_g\).

For existence, let \(R>1\) be the largest modulus of the bases from the positive-measure unit factor.
Only \(F_k\) reaches \(R^k\), including the case \(k=1\).
Distinct original bases have quotient of infinite order, and this property survives raising them to the \(k\)-th power.
Distinct subsets of the prime rotations have different products by their prime orders.
Thus each top base has surviving multiplicity of magnitude \(h\) after taking all rotation differences.
Cyclotomic numerator and denominator factors have base modulus one.
Consequently the rotated quotient is nonconstant, and its log series detects a positive coprime index, since all noncoprime coefficients vanish after rotation.

Having fixed that index, primitive rotations can attain \(2\cos(\pi/(2p))\) for each \(p\) because \(p\nmid g\) and \(p\) is odd.
The loss in their product after division by \(2^s\) is at most \((\pi^2/8)s^{-3}<1/4\).
For each \(b\), half the rotation subsets place its numerator factors in \(N\) and half in \(D\), with the denominator factors placed oppositely.
The unreduced products therefore have equal total degrees and constant coefficients one.
Their combined measure counts \(b\mu\) from every contributing \(F_b\) once per rotation subset, hence equals \(2^s\sigma(k)\mu\).
At the first surviving index the coefficient difference has modulus at least \((3/4)2^s k\).
The complex first-coefficient bound permits the shared factors and gives
\(\|\log|N|-\log|D|\|_1\ge(3/16)2^s k-1/2\) when \(M\le\log2\).
The product of \(1-\alpha w\) over \(w^b=e^{it}\) is \(1-\alpha^be^{it}\), proving the transfer identity for each signed factor.
Rotational differences remove the centering term, and dividing the boundary difference by \(2^s k\) recovers precisely \(B_k f\).
This proves (2), with room even at \(s=4,k=1\).

### Joint operator bound and truncation

Each normalized rotation difference has \(L^1\) norm at most one as an operator, so the individual bound is \(\sigma(k)/k\le K\le\exp(s/s^2)\le e\).
The product of the normalized rotation multipliers kills zero and all frequencies not coprime to \(r\), while its modulus elsewhere is at most one.
The rotations may be chosen differently in each row because this upper bound holds for every choice.
For \(b\mid r\) the frequencies \(bn\) with \((n,r)=1\) have \(\gcd(|bn|,r)=b\), so their squared Fourier sums use disjoint indices.
Changing variables \(j=k/b\) leaves, for each \(j\mid r\), the vector \(X_{k/j}\) restricted to indices \(k\) divisible by \(j\).
Its Euclidean norm is at most \(\|u\|_2\) by injectivity of \(k\mapsto k/j\) and Parseval.
The triangle inequality with weights \(1/j\), whose sum is \(K\), proves (3) also after any restriction to eligible rows.

Write \(n=|\mathcal K|>0\).
If the absolute tail above \(T=\sqrt n/(32e)\) had mass less than \(1/(16e)\), the truncated function would retain \(L^1\) norm at least \(1/16\) after each row test.
Probability normalization gives \(\|B_k u\|_2\ge\|B_k u\|_1\) and \(\|u\|_2\le T\).
The resulting joint norm would be at least \(\sqrt n/16\) and at most \(\sqrt n/32\).
This proves the non-strict lower bound \(1/(16e)\) for the absolute first moment on the strict tail.
The original log belongs to \(L^2\), since the logarithmic singularities of each of its finitely many circle zeros and poles are square integrable.
Using the original function directly instead gives \(\|f\|_2\ge\sqrt n/(8e)\).

### Sparse rows, scale and consequences

The cited prime-count estimate at modulus one gives \(\pi(2s^2)-\pi(s^2)\sim s^2/\log(s^2)>s\).
For \(s=\lfloor L/8\rfloor\) and \(t=\lfloor L/(8\log L)\rfloor\), one has \(1\le t\le s\) eventually.
Every product of exactly \(t\) chosen primes has \(\sigma(k)=k\prod_{p\mid k}(1+1/p)\le e(2s^2)^t\).
The logarithm of \(2^s\sigma(k)\mu\) is at most \((-1+(\log2)/8+1/4+o(1))L<-L/2\).
The eligibility test only charges these \(t\) primes through \(\sigma(k)\), while the rotation cost retains the full \(2^s\).
There are \(\binom st\ge(s/t)^t\) eligible rows by comparing the successive factors of the binomial coefficient.
Since \(s/t\sim\log L\), the logarithm of their number is at least a positive absolute constant times \(L\log\log L/\log L\).
Taking the square root and dividing by \(32e\) allows a strictly positive absolute \(c\) in (1) for all sufficiently large \(L\).
Decreasing the tail threshold preserves its mass lower bound.

Along every admissible sequence with \(\mu\to0\) this threshold tends to infinity, precluding uniform integrability.
Multiplying the tail mass by \(\inf_{w>T}\Phi(w)/w\) proves the stated divergence for each superlinear Young function.
Full powering preserves the no-torsion-quotient property, and Galois transitivity on the resulting distinct roots gives the full-degree minimal polynomial with measure \(a\,m(P_0)\).
The argument therefore covers varying \(a,h\) at the effective measure \(ha\,m(P_0)\).
The earlier bounded-\(L^2\) count is used for a comparison of hypotheses, and the normalized closure allows division by an integer absent here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Tail statement](../../claims/Yin_C_G0909_v4.md#tail) | Uniformity under signed corrections, full powers, uniform integrability, Young functions and the \(L^2\) lower bound. |
| [Finding](#finding) | [Each eligible divisor](../../claims/Yin_C_G0909_v4.md#mixed) | Congruence, first coprime coefficient, noncancellation, rotations, equal degrees, combined measure and row normalization. |
| [Finding](#finding) | [Joint and single bounds](../../claims/Yin_C_G0909_v4.md#operators) | Row-dependent multipliers, disjoint frequency sets, Euclidean estimate and absolute constants. |
| [Finding](#finding) | [Tail level and sparse rows](../../claims/Yin_C_G0909_v4.md#truncation) | Truncation contradiction, exact tail mass, prime interval, size and cost of the chosen rows, final exponent. |
| [Finding](#finding) | [First coprime coefficient](../../claims/Yin_C_G0904_v239.md#frobenius) | Integral factorization and top-root argument, with the repeated-factor extension checked here. |
| [Finding](#finding) | [Earlier angular-frequency decomposition](../../claims/Yin_C_G0904_v239.md#angles) | Disjoint divisibility classes and scope of the comparison with the earlier projected moments. |
| [Finding](#finding) | [Boundary coefficient inequality](../../claims/Yin_C_G0917_v5.md#coefficient) | First unequal coefficient for complex polynomials of equal degree and constant coefficient one. |
| [Finding](#finding) | [Prime count at modulus one](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Adequacy of the stated asymptotic for \(s\) primes between \(s^2\) and \(2s^2\). |
| [Finding](#finding) | [Single-window frequency count](../../claims/Yin_C_G0909_v3.md#spectrum) | Earlier bounded-\(L^2\) hypothesis and the comparison on the common input class. |
| [Finding](#finding) | [Normalized closure](../../claims/Yin_C_G0912_v5.md#closure) | Normalized operations in the earlier closure result. |
