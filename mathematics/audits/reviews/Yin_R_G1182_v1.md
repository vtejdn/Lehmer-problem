---
author: Yin
---

# Integer multiplicities and recurrence of the powered root list

On 2026-12-10T13:27 UTC an agent outside the development of G0912 physical version 9 independently reviewed all four sections and the cited interfaces.
The review used the fixed proof text and its dependencies, without proof-generation dialogue, author explanations or prior findings for this proof.
The reviewer had previously reviewed the local attainment argument of physical version 8, and checked its applicability here.

<a id="finding"></a>
## The distance grows with exponent one half for repeated factors

For a fixed monic integral unit polynomial of positive measure, the upper and lower bounds for repeated factors imply the stated logarithmic growth exponent.
The absolute first moment above the stated threshold is bounded below for every signed correction, with constants depending only on the seed.
Powering the roots of the stripped polynomial gives precisely the indicated limit set and the two claims for the distance.

**The upper bound.**
Discarding a full cyclotomic factor translates the permissible corrections by a lattice element at every integral multiplicity.
Reflection of a root changes only the constant in its circle logarithm, and conjugation invariance makes the complete reflected power sums \(s_k\) real.
Zeros on the circle have the same Fourier formula in \(L^2\), by the radial limit and domination by \(1/(2k)\); a root at zero contributes no nonconstant coefficient in the real-polynomial extension.
Möbius inversion gives \(\sum_{n\mid k}n b_n=s_k\).
After cutting at \(N\), only the complementary divisors \(n>N\) contribute to the residual coefficient, so \(d\tau_3(k)/(2k)\) bounds its magnitude at \(k>N\).
For each prime power, prescribing two ordered triples of exponents with the same sum determines a pair of margins for an integral \(3\)-by-\(3\) table.
A deterministic filling rule and recovery of the margins give the required injection into ordered nine-tuples.
Multiplicativity gives \(\tau_3^2\le\tau_9\), and summing the last of nine factors first gives \(\sum_{k\le x}\tau_9(k)\le x(1+\log x)^8\).
On dyadic blocks above \(N\), the geometric weight makes the extra powers of the block index summable.
Parseval with both signs therefore gives the claimed squared error \(O(d^2(1+\log(2N))^8/N)\).

The finite random rounding variables have mean zero after subtracting their targets, variance at most \(1/4\), and independent cross products of mean zero.
The deterministic remainder has zero expected inner product with their combination.
Thus \(N\pi^2/48\) bounds the additional expected squared norm, and at least one correction attains the resulting upper bound.
At \(N=\lceil hd(1+\log(2hd))^4\rceil\) both terms of that bound are \(O(hd(1+\log(2hd))^4)\).
The proof of this upper estimate uses only real coefficients and the degree.

**The lower bound and the two truncation regimes.**
The displayed coordinate \(B_n\) inverts the binomial coefficient map, so it takes integer values on the lattice.
For \(p>d\), separating the divisors \(e\) and \(pe\) of \(pr\) gives \(b_{pr}=E_{p,r}/(pr)\).
If all \(E_{p,r}\) for \(1\le r\le d\) approach zero along primes tending to infinity, Möbius inversion gives \(s_{pn}-s_n\to0\) for \(1\le n\le d\).
A convergent subsequence of the reflected powered tuples thus has the same first \(d\) Newton sums as the original tuple.
Newton's identities with multiplicities give identical multisets.
All original parameters are nonzero by the unit constant coefficient, whereas a reflected parameter strictly inside the disk tends to zero on powering.
Positive measure ensures such a parameter exists.
This contradiction supplies a positive uniform displacement over all sufficiently large primes, for the fixed seed.

Subtracting the prime counts at \(8dh\) and \(16dh\) using the modulus-one estimate gives \(\gg_P h/\log(2h)\) primes for large \(h\).
Choosing one \(r\) by pigeonholing costs at most the fixed factor \(d\).
The lower bound for \(|h b_{pr}|\) can be taken as \(\epsilon_P/(16d^2)\), and its upper bound \(1/4\) follows from \(|E_{p,r}|\le2d\tau(r)\le2dr\).
Adding an integer cannot reduce a number of absolute value at most \(1/4\) toward zero.
In the row estimate, \(pe\) for \(e\mid r\) are distinct over all selected pairs: an equality for distinct primes would force one of these primes to divide an integer at most \(d\).
The row weights on these distinct frequencies have bounded square sum for each \(r\le d\); the shared finite list of low frequencies has weights \(1/p\), square-summable over the selected primes.
Cauchy–Schwarz and Parseval give the claimed joint \(L^2\) bound, and individual Fourier moduli are bounded by \(\|v\|_1\).
All these constants may be taken uniform over the finitely many choices of \(r\).

For \(M\) selected rows, removing a tail of \(L^1\) mass below \(\eta_P/(2C_d)\) leaves every row of the truncated function at least \(\eta_P/2\) in magnitude.
Its squared norm would then be at least a fixed positive multiple of \(M\).
If \(\|u\|_1\ge\sqrt M\), use its upper bound \(T^2\), and otherwise use \(T\|u\|_1\).
These two cases justify the maximum in the claimed threshold with a single sufficiently small constant.
The rows also exclude \(\|u\|_1=0\).
Since \(M\gg_P h/\log(2h)\), monotonicity gives the stated tail and quadratic lower bound.
The powers of logarithms on the two sides vanish after taking logarithms of the distance and dividing by \(\log h\).
For a completely cyclotomic input the opposite lattice correction cancels every repeated logarithm exactly.

**Powering the roots.**
Here \(P\) is the polynomial after removal of its cyclotomic factors, and its powered root list always retains multiplicities.
Symmetry yields integral coefficients and the scaled Jensen mean \(a\,m(P)\).
For each off-circle root, reflection commutes with powering and the reflected parameter tends to zero.
Its centered logarithm tends to zero in \(L^2\) by dominated convergence of the squared Fourier coefficients.
At unit modulus the same domination proves \(L^2\) continuity in the phase, including collisions of limiting phases.
Compactness of the phase torus gives the forward inclusion in the limit-set description.
Arbitrarily late returns of the finite phase tuple to the identity allow each positive orbit point, and then each closure point by a diagonal choice, to occur at unbounded times.
At the identity tuple the limiting log is \(lL_1\), so the distance has lower limit zero by its Lipschitz property.
When \(l=0\) the whole sequence tends to zero in \(L^2\).
When \(l>0\), the original phase tuple also gives a subsequential limit.
At any one of its nontorsion phases the sum of the logs has a genuine logarithmic singularity, including the coefficient when that phase is repeated.
Every finite signed cyclotomic log is bounded in a neighborhood of that phase, so it cannot cancel this limit almost everywhere.
Local attainment then gives a strictly positive distance there, establishing the positive upper limit.
Pure substitution \(P(X^a)\) has the dilation distance of physical version 8.
The seed-dependent lower constants and the unbounded measures along the root-power orbit give no estimate uniform in a varying seed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Growth at fixed seed](../../claims/Yin_C_G0912_v9.md#growth) | Fixed-seed constants, integral multiplicities, both tails, limiting exponent and cyclotomic case. |
| [Finding](#finding) | [Integral rounding](../../claims/Yin_C_G0912_v9.md#upper) | Reflection, divisor inversion, quadratic remainder, probabilistic rounding and real-polynomial extension. |
| [Finding](#finding) | [Newton displacement](../../claims/Yin_C_G0912_v9.md#lower) | All sufficiently large primes, rounding away from integers, simultaneous row bounds and truncation cases. |
| [Finding](#finding) | [Powered-root limit set](../../claims/Yin_C_G0912_v9.md#orbit) | Complete list of subsequential limits, both cases for circle roots, recurrence and the dilation comparison. |
| [Finding](#finding) | [Signed lattice and dilation](../../claims/Yin_C_G0912_v8.md#dilation) | Unscaled finite binomial corrections and invariant distance for \(X\mapsto X^a\). |
| [Finding](#finding) | [Local attainment](../../claims/Yin_C_G0912_v8.md#attainment) | Strictness of the positive distance when no signed correction cancels the limit. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one and a fixed dyadic interval, at the accepted statement scope. |
