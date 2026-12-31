---
author: Yin
---

# Independent review of the Mahler bound from one parameter disk

## Finding

I find the full local criterion in [C1013 v5](../../claims/Yin_C_G1013_v5.md#statement) valid under its stated analytic hypotheses.
Both bounds, the uniform family consequence and the two examples follow.
The constants checked here are the factors in the stated inequalities.
The examples establish the need to account for repetitions and leave optimality of the numerical constants open.

At 2026-12-31T08:25 UTC I reviewed the entire working file for Sheng Yin as an isolated agent with no role in developing the proof.
Its SHA-256 was `681DFB64DB414DD9A0EC52D0FC475D76C5C2574C09E99F47D2ADB431FD4CF522`.
The brief supplied project status and earlier adoption identifiers.
I formed my initial findings from the candidate, the polynomial calculation in C1013 v2 and the mathematical statements in the four cited source units before consulting any recorded decisions or review conclusions.
I received no development dialogue or author defense.
I then checked the source evidence and the [v2 decision](../../claims/Yin_C_G1013_v2.md#decision-radial-projections) at the point of use.
The calculations in [R3073](Yin_R_G3073_v1.md#finding) and [R3074](Yin_R_G3074_v1.md#finding) agree with my independent calculation of (5).
The v2 body digest matches the [first](Yin_R_G3073_v1.md#display-layout) and [second](Yin_R_G3074_v1.md#display-layout) checks of that display.
The only mathematical input from v2 is the polynomial calculation leading to (5).

### The inverse and its repetitions

Each Laurent term after substitution is an integral power of $t$ times a holomorphic unit, including when $B=0$ or $B<0$.
A common power clears the possible pole, so the zero germ gives the equation throughout the punctured disk.
For $|s|<R'$ choose $|s|e^{M/A}<b<R$.
On every circle of radius $b'$ with $b\le b'<R$ we have $|\phi|\ge b'e^{-M/A}>|s|$.
The compared functions are holomorphic across each closed disk.
Rouché's count is one with multiplicity because the exponential never vanishes and $\phi'(0)=1$.
Exhaustion gives a unique simple solution throughout the original disk for each such $s$.
The same inner circle works for nearby values, so compactness and uniqueness give continuity of the inverse.
The difference quotient then gives its complex derivative $1/\phi'(t(s))$.
Thus $t(s)=s+O(s^2)$ preserves the first coefficient of $J$, and substitution gives (3) for every nonzero $s$ in the inverse disk.

Equality of first coordinates forces a rotation by an $A$th root of unity.
The quotient of the second coordinates extends to zero with value $\omega^B$.
For an identity this value is one, and the difference $H(\omega s)-H(s)$ is continuous with values in $2\pi iA\mathbb Z$ and zero at the center.
The converse follows by continuation of the germ identity on the rotation invariant disk.
The subgroup acts freely off zero and the degree $j$ term forces $\omega^j=1$, giving $h\mid\gcd(A,B,j)$.
Each remaining rotation gives a nonzero holomorphic difference with only finitely many zeros in each smaller closed disk.
Exhaustion and projection to the $Z$ coordinate therefore exclude at most countably many phases.

### Monomials and the two root sums

The exponent matrix has determinant $-(Bu+Ar)/d=-1$ and inverse with rows $(-u,A/d)$ and $(r,B/d)$.
The change is therefore a bijection on pairs of nonzero complex numbers and induces an automorphism of the integral Laurent ring.
On the unit torus the induced invertible change of angles preserves Haar probability.
Clearing the minimal exponents preserves the measure and leaves both extreme coefficient polynomials nonzero.
The term $Z_0c_js^j/d$ makes $Z$ nonconstant, ruling out a polynomial in $Z$ alone.
For $|Z|=1$ the real part of $H$ vanishes, so $|W|=|s|^d<1$ independently of the Bézout choice.

Outside the finite zero set of $a_0a_n$ the slice has degree $n$ and only nonzero roots.
Its reversal has the same circle mean, leading coefficient $a_0$ and reciprocal roots with unchanged multiplicities.
The two integrated root formulas give
$$
\int\sum_w\log^+(1/|w|)\,d\lambda=m(P)-m(a_0),
\qquad
\int\sum_w\log^+|w|\,d\lambda=m(P)-m(a_n).
$$
The extreme coefficients have nonnegative measure by integrality, including the constant case.
The sum gives (5) after dividing the angular convention in v2 by $2\pi$, and the first equality gives (6) with the full coefficient cost.
The slice means and coefficient logarithms give measurable integrable sums after null set modifications.
Unit circle roots contribute zero and repeated factors retain their multiplicities.

### Counting and averaging

In addition to the exceptional phases above, remove $Z_0$ and the images of the zeros of $Z'$.
The latter set is countable by nonconstancy.
For every remaining phase each zero of $Z-\zeta$ is simple, and equal values of $W$ at that phase give equal original pairs by the inverse monomials.
Thus each distinct root receives at most $h$ parameters in the count.
Since $\rho<R'\le R<1$, each weight satisfies $d\log(\rho/|s|)\le-\log|W|$.
This proves (7) even when the equation has further components or parameters outside the disk.

For $\zeta\ne Z_0$ the centered Jensen formula applies across every closed disk of radius $\rho<R'$.
Boundary zeros have integrable logarithms and zero weight.
For fixed $z$ on the circle, the mean in $\zeta$ of $\log|Z(\rho z)-\zeta|$ is $\log^+|Z(\rho z)|\ge0$.
Its positive part is bounded uniformly on the compact product, so the section integral of its negative part has the same upper bound.
Both parts are Borel and integrable by the nonnegative product theorem.
This justifies both integration orders and measurability of the count through Jensen's identity, including the assigned value at $Z_0$.
The center logarithm has mean zero since $|Z_0|=1$.

The zero mean of $\Re H$ turns the mean of its positive part into half its absolute mean.
The positive frequency $j$ of $\Re H(\rho z)$ is $c_j\rho^j/2$ by uniform convergence on this circle.
Consequently
$$
\frac{|c_j|\rho^j}{4}
\le \frac12\int|\Re H(\rho z)|\,d\lambda(z)
=d\int N_\rho\,d\lambda
\le h\bigl(m(P)-m(a_0)\bigr).
$$
Using the absolute root sum gives the alternative upper bound $2h\,m(P)$.
The resulting factors are $1/(4h)$ and $1/(8h)$ respectively.
Only the scalar lower bounds pass to the limit $\rho\uparrow R'$, so bounded real part of $U$ suffices without boundary extension.
Continuity on the closed disk, when given, preserves the supremum by density.
Finally $h\le d$, and the family hypotheses give $|c_j|\ge d$ and $(R')^j\ge e^{-C}$ simultaneously.

### Examples and scope

With $f=t^N$ both logarithm series converge on the closed disk since $2/e<1$, and both have $d=j=c_j=N$ and $(R')^j=e^{-1}$.
For $g=1+t^N$ every $N$th root preserves $H$, so $h=N$.
Omitting $h$ in (1) would force $N/(8e)\le\log 3$ for all $N$ for the fixed equation.
For $g=1+t^N+t^{N+1}$ the coefficient of degree $N+1$ in $H$ is $N$ since $N+1<2N$.
The two consecutive degrees force $h=1$.
The stated polynomial vanishes because $(g-1-f)^N=f^{N+1}$, and its torus supremum is at most $3^N+1$.
This verifies the interval from $N/(4e)$ to $\log(3^N+1)$ and the unbounded ratio $\gcd(A,B,j)/h$.
When $J=0$ the first monomial is constant, and $Y-X$ at $f=g=t$ has measure zero by the linear root formula.
The criterion assumes a parametrization satisfying the simultaneous bounds.
This intermediate review makes no assertion of its existence for arbitrary polynomials or of Task completion.

### Source coverage

I found the cited evidence sufficient for each use and accepted the established inputs at the recorded inspection depth without a new audit of the originals.
Sha23 gives the strict comparison with multiplicities on each smaller disk.
Den09 supplies the normalized integral and retains logarithmic integrability of Laurent polynomials as a standard input.
The one-variable sum follows from the centered formula in Hay59 after removing powers at zero, with the boundary convention justified there.
The argument uses the two orders in Tao11, Theorem 1.7.15, applied separately to nonnegative functions on probability circles.
The display issues recorded for the general formula in Hay59 and for Theorem 1.7.21 in Tao11 do not affect these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local coordinate](../../claims/Yin_C_G1013_v5.md#origin) | I checked the role of the earlier phase average in the disk argument. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1013_v5.md#statement) | I checked the germ hypotheses, stabilizer order, both bounds and the uniform family consequence. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G1013_v5.md#inverse) | I checked existence, uniqueness, simplicity, holomorphy and the leading term on the full open inverse disk. |
| [Finding](#finding) | [Repetitions](../../claims/Yin_C_G1013_v5.md#fibers) | I checked the rotation subgroup and the countable exceptional images. |
| [Finding](#finding) | [Interior roots](../../claims/Yin_C_G1013_v5.md#roots) | I checked the inverse monomials, Haar normalization, exceptional slices and both root sums. |
| [Finding](#finding) | [Parameter average](../../claims/Yin_C_G1013_v5.md#average) | I checked the multiplicities, boundary zeros, product integrability and identities (7) and (8). |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G1013_v5.md#coefficient) | I checked the Fourier factor, both constants and the scalar radius limit. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1013_v5.md#examples) | I checked both equations, convergence, stabilizer orders and measure estimates for every integer $N\ge2$. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1013_v5.md#limits) | I checked the example with vanishing $J$ and the extent of the parametrization hypothesis. |
| [Finding](#finding) | [C1013 v2](../../claims/Yin_C_G1013_v2.md#chart) | I checked only the polynomial calculation of (5) and its conversion to probability measure. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary comparison in Corollary 7.44, pages 83–84 of the 14 May 2023 notes. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, Haar probability and integrability in the scope of arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, roots at zero and roots on the unit circle. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and the boundary convention in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I checked both integration orders for nonnegative Borel functions under Theorem 1.7.15 in the preliminary edition, pages 200–201. |
