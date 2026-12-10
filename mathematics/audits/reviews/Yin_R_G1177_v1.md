---
author: Yin
---

# Signed unit products after subtraction of periodic profiles

An agent outside the proof development independently reviewed all four sections of the fixed G0916 version 4 on 2026-12-10 at 12:54 UTC.
The inputs were the fixed text, its mathematical dependencies and the requested checking scope.
The reviewer previously independently inspected G0916 version 3 and the coefficient and joint-operator estimates used here.
No development dialogue, author explanation or prior finding on version 4 was supplied.

<a id="finding"></a>
## The compatibility, opposite-sign and single-orbit alternatives support the claimed separation

The absolute tail mass and the \(L^2\) lower bound in (1) hold with constants independent of the multiplicities, cyclotomic corrections and norms of the allowed periodic profiles.
The opposite-sign conclusion allows the two input measures to coincide.
The subset-sum conclusion applies the period budget to the profile subtracted from each pairwise difference.

### The marked top-modulus class

Distinct conjugate bases of a given minimum cannot have torsion quotient, since their powers at the order of that quotient would coincide.
Distinct minima share no base.
A top base therefore has at most one competitor in each other minimum, which proves the bound of \(m-1\) hitting primes when \(S\) is empty.
If there is no competing site, no hitting prime is needed.
The single-minimum case follows for every allowed \(S\).

With \(s=\lfloor L/8\rfloor\), the prime count on \([s^2,2s^2]\) is asymptotic to \(L^2/(128\log L)\) by the cited estimate at modulus one.
Removing the prescribed periodic and hitting primes leaves more than \(s\) primes, since \(1/128>1/1000\) and \(s=O(L)\).
In the two-site argument just one extra prime is excluded from the auxiliary interval, whether or not it already belongs to \(S\).
At modulus \(|\alpha|^k\) only \(F_k\) contributes, since every exponent \(b<k\) there has strictly smaller maximum modulus.
The subset products of the primitive rotations are distinct by their distinct prime orders.
For a competitor hit outside \(S\), its hitting prime divides neither \(k\) nor \(R\), so the order of its ratio after powering still contains a prime absent from every subset-product ratio.
This leaves the marked signed multiplicity nonzero.

For opposite signs, normalize the two top-class sites by \(\alpha^k\).
The order of \(\xi\) has a prime omitted from \(k\), hence \(\xi^k\ne1\).
After possibly changing the common sign, their first moment is \(u-w\xi^k\) for positive integers \(u,w\).
Its vanishing would imply \(u=w\) by absolute values and then \(\xi^k=1\).
Every rotation difference multiplies this moment by \(1-\zeta_q\ne0\).
Other classes cannot enter upon powering, since a number whose positive integer power is torsion is already torsion.
The first moment thus detects a surviving signed site even when the chosen prime divisor of the competing order lies in \(S\).
In the common-sign example \(P(-z)\) is distinct from \(P(z)\) by the no-torsion-quotient condition, preserves degree under powers, and \(P(z)P(-z)\) is even.

### First coefficient and row budget

Nonconstancy after rotation gives a nonzero logarithmic coefficient at some index coprime to \(R\), because the multiplier at index \(j\) is \(\prod_{q\mid R}(1-\zeta_q^j)\).
Thus the first surviving index \(g\) is independent of the primitive choices.
The coefficient congruences hold for numerator and denominator separately, and their constant terms are units in the integral series ring.
Pairing divisors makes \(j\ell_j\) divisible by the squarefree \(k\).
At indices coprime to \(R\), successive elimination into factors \(1-z^j\) makes all earlier Euler exponents vanish.
Hence \(\ell_g\) is an integer and is divisible by \(k\) since \(k\mid R\) and \((g,R)=1\).

The primitive rotations can now maximize each chord at \(g\).
At two the normalized chord equals one, and the loss summed over odd primes is at most \((\pi^2/8)\sum_{j\ge3}j^{-2}\le\pi^2/16\).
Their product consequently exceeds \(1/3\).
For each original factor, equal numbers of even and odd rotation subsets put it on the two sides, so the unreduced polynomials have equal degrees and constant coefficients one.
Their first coefficient difference has modulus at least \(2^n k/3\).
Summing their measures counts both numerator and denominator with absolute multiplicities, giving exactly \(2^n\sigma(k)\mu\).
Here the full \(n=s+|S|\le L/4\) rotations are charged, but \(\log\sigma(k)\le1+t\log(2s^2)\) only charges the \(t\) selected auxiliary primes.
Thus \(\log M\le(-1+(\log2)/4+1/4+o(1))L<-L/2\).
The complex first-coefficient inequality yields \(\|B_k f\|_1\ge1/12-1/(2^{n+1}k)\ge1/24\).
This calculation uses the signed mean only for centering the logarithm.

### All periodic profiles and all selected rows

For \(q\in S\), a \(2\pi/q\)-periodic \(L^1\) function has no Fourier coefficients outside \(q\mathbb Z\).
Since \(q\nmid b\) for \(b\mid r\), the transferred coefficient at \(j\) vanishes unless \(q\mid j\).
Fourier uniqueness then gives invariance under rotation by the selected primitive \(q\)-th root.
Thus the product of differences removes every summand of \(v\) and all constants in the same test.
When \(q\mid h\), the shift \(2\pi/q\) is an integer multiple of \(2\pi/h\), giving the asserted grouping for composite periods.

The individual \(L^1\) norm is at most \(K=\prod_{q\mid r}(1+1/q)\le e\).
The normalized rotation product retains only indices coprime to \(R\), with multiplier of modulus at most one.
For \(b\mid r\) the input indices \(bj\) in those columns satisfy \(\gcd(|bj|,r)=b\), making the columns for different \(b\) disjoint.
Shifting by \(d\mid r\) on the divisor indices is a contraction on their Euclidean norm, and \(\sum_{d\mid r}1/d=K\).
This verifies the joint \(L^2\) estimate for the restricted rows with their individual rotations.

For \(w=f-v\) a tail of mass below \(b_0/(2e)\) would retain at least \(b_0/2\) in the \(L^1\) norm of every truncated observation.
At \(\tau=b_0\sqrt{|\mathcal K|}/(4e)\) their joint squared bound would give \(b_0\sqrt{|\mathcal K|}/2\le e\tau\), a contradiction.
Without truncation the same bound gives \(\|w\|_2\ge4\tau\) when finite.
The \(t\)-subsets give \(\log|\mathcal K|\ge t\log(s/t)\gg L\log\log L/\log L\), so an absolute \(c>0\) suffices for \(\tau\ge T\) and both parts of (1).

### Combinations on one power orbit

Full degree at every power identifies each full powered list with its minimum, with distinct measures \(a\varepsilon\).
The maximum modulus \(B^a\) strictly increases, and all other active minima have smaller maxima than the last one.
The top site of that minimum therefore has no competitor in the entire product.
This proves the assertion for arbitrary signed exponents with the absolute budget \(\varepsilon\sum_a a|h_a|\).
The difference of two distinct subset sums has at least one surviving exponent and budget at most \(\varepsilon A(A+1)/2\).
All cyclotomic factors combine into one signed correction.
The allowed mask size and threshold at this common budget remain valid at every smaller actual budget by eventual monotonicity.
These bounds are conditional on that budget becoming small.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed products and periodic approximants](../../claims/Yin_C_G0916_v4.md#tail) | All quantifiers and cases, signed mean and absolute budget, tail and norm assertions. |
| [Finding](#finding) | [Surviving noncyclotomic base](../../claims/Yin_C_G0916_v4.md#marker) | Hitting-prime compatibility, maximal modulus, opposite-sign moment, sign-rotation example, integer coefficient and row costs. |
| [Finding](#finding) | [Periodic annihilators and truncation](../../claims/Yin_C_G0916_v4.md#operators) | Characters retained by each transfer, disjoint columns, both operator bounds, constants and row count. |
| [Finding](#finding) | [One power orbit and subset sums](../../claims/Yin_C_G0916_v4.md#powers) | Distinct maxima, eligibility and simultaneous pairwise separation at the common budget. |
| [Finding](#finding) | [Prime count at modulus one](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Available distinct primes in the auxiliary interval after exclusions. |
| [Finding](#finding) | [First surviving coprime coefficient](../../claims/Yin_C_G0909_v4.md#mixed) | Signed integral series, Euler exponents, first-difference argument and transfer normalization. |
| [Finding](#finding) | [Boundary coefficient estimate](../../claims/Yin_C_G0917_v5.md#coefficient) | Applicability to equal-degree constant-one complex polynomials including unreduced factors. |
| [Finding](#finding) | [Joint operator bound](../../claims/Yin_C_G0909_v4.md#operators) | Fourier-column disjointness and the divisor shifts, checked with the additional periodic rotations. |
