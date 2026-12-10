---
author: Yin
---

# Finite minimization and the nearest correction for Lehmer's polynomial

On 2026-12-10T13:03 UTC an agent outside the development of G0912 physical version 7 and J0198 independently reviewed both Claim sections, the computation certificate and the native Python program.
The reviewer received the fixed artifacts and the requested scope, with no development dialogue, author explanation or earlier finding on this optimization.
The reviewer contributed to the earlier signed-tail result cited for the closing small-measure comparison.
That comparison was checked at the scope of its existing statement.

<a id="finding"></a>
## The finite candidate list and the unique surviving signed logarithm

The degree-only search attains the infimum and contains every minimizing signed logarithm.
For the specified degree-ten polynomial, division by \(1+X\) gives the unique minimum and all other signed logarithms have squared norm strictly greater than \(71/50\).

**General finiteness and computability.**
Factorization and Möbius inversion identify finite integral binomial sums with signed cyclotomic boundary logs, and the Fourier coefficient at the first nonzero binomial index distinguishes any two such sums.
For a real polynomial the two signs of each frequency have equal magnitudes.
Each root reflected by \(z\mapsto z/\max(1,|z|)^2\) contributes magnitude at most \(1/(2k)\) to its centered log at \(k>0\).
This includes roots at zero and on the unit circle.
Summing the squared bounds over both signs gives \(\|f\|_2^2\le d^2\pi^2/12\).
For a correction competitive with zero, \(\|a\|_2=\sqrt2\|g\|_2\le2\sqrt2\|f\|_2<4d\).
In the inverted divisor sum for a fixed \(n\), the indices \(n/h\) are distinct.
Thus the omitted part for \(h>H\) has modulus at most \(B(\sum_{h>H}h^{-2})^{1/2}\le1/2\).
Where \(b_n\ne0\), integrality gives \(|b_n|\le2|\sum_{h\mid n,\,h\le H}\mu_{\rm M}(h)a_{n/h}/h|\).
Summing the squares, using the isometry of each dilation and the harmonic sum bound, gives exactly the budget (1) for the support, total multiplicity and square sum.

The cut argument also applies before the first occupied exponent, with empty prefix.
The first nonzero binomial of the tail costs at least \(1/2\) in its squared norm by its frequency \(N\) and the opposite frequency.
If \(D=d+\sum_{j<N} j|b_j|\), summing the Fourier inner product on \(k=nt\), \(t\ge1\), gives \(|\langle f+g_0,L_n\rangle|\le D\zeta(2)/(2n)\).
Therefore the potentially adverse cross term costs at most \(DM\zeta(2)/N<1/2\) for \(N>4DM\).
Deleting the full suffix then strictly improves the objective.
At the first violating cut all preceding indices already meet the recursive bound.
There are at most \(M\) eligible occupied positions, with finitely bounded new index and integer coefficient at each step, so this enumerates a finite list including zero.
Every omitted competitor with objective at most that for zero is strictly dominated by one of the retained corrections.

The integer cutoffs can be computed using rational upper bounds, for instance using \(1+H\) in place of \(1+\log H\) to enlarge \(M\).
After division by the promised nonzero leading coefficient, computable coefficients and the given degree give a computable unordered complex root multiset, including multiplicities.
One explicit method enumerates disjoint rational disks of the prescribed small diameter whose boundary winding counts sum to \(d\), certifying nonvanishing on each boundary by interval refinement.
Such a cover exists even for repeated roots.
The reflection map is computable and continuous also at modulus one, so the finite Fourier sums are computable without classifying boundary roots.
For a completed candidate, take \(D=d+\sum_jj|b_j|\).
The tail of its squared norm after \(K\) positive frequencies, counting both signs, is at most \(D^2/(2K)\).
Computing a finite minimum and taking a square root therefore computes the minimizing norm to any required precision.
Equality of two arbitrary computable values need not be decided.

**Coefficient enclosures in the native program.**
Expanding \(X^5Q(X+X^{-1})\) gives the stated \(P\).
The five disjoint sign-changing trace intervals each contain a root, exhaust the degree and imply simplicity.
Four produce conjugate pairs on the circle and the remaining interval above two produces a real reciprocal pair.
The bracket \((3/4,7/8)\) for \(P\) selects the unique interior member \(r\) of that pair.
After reflection both real members contribute \(r^n\).
Each circle pair contributes \(u_n=2\cos(n\theta)\), giving the numerator in \(-2\widehat f(n)\).

With \(S=2^{90}\) the Horner sign computation evaluates the sign of \(S^{\deg Q}Q(x/S)\), or the corresponding expression for \(P\).
All the initial rational endpoints scale exactly to integers.
Bisection retains the sign change or returns an exact midpoint root.
Interval multiplication takes the minimum and maximum of all four endpoint products, rounding downward and upward respectively, also when a bound is negative.
Using the same interval twice can enlarge a square enclosure but remains valid.
The even and odd Chebyshev recurrences follow respectively from doubling and \(u_j u_{j+1}=u_{2j+1}+u_1\).
Successive interval multiplication encloses \(r^n\).
The normalized coefficient routine adds the integer divisor shift \(\sum_{j\mid n}j b_j\) to the scaled trace before dividing outward by \(n\).
Distance of that interval from zero yields a lower enclosure for its two-sided energy contribution after rescaling, while its larger endpoint modulus yields an upper enclosure.
All division uses exact integer floor or ceiling without floating-point comparisons.
For the target \(D=10+1+2=13\), so the final added upper tail \(13^2/(2\cdot65536)\) accounts for both signs.
The target inequalities are checked using integer products before the search starts.

**Exhaustion and an independent enumeration.**
At a node every previous frequency has already been charged by a lower bound.
For an affordable shifted coefficient its modulus must be at most \(\sqrt{2(71/50)}<2\), and the implemented outward integer range includes every such \(b_n\).
The nonzero branches charge the current frequency once and begin at \(n+1\).
The continuing branch charges \(b_n=0\).
Later exponents cannot alter a prior charge.
For any first unvisited nonzero position \(k\ge n+1\), the normalized coefficient before this integer shift has modulus at most \(D/k\), with \(D\) calculated from the existing nonzero prefix.
Thus this new position alone adds at least \(\tfrac12(1-D/(n+1))_+^2\).
Rounding \(D/(n+1)\) upward before subtraction is conservative.
A prune requires a strict excess over the threshold, preserving all possible equality cases.
The zero continuation is tested separately, and accepting the known target there uses its previously certified upper bound.
Either type of undecided continuation at the finite frequency cutoff raises an error.
These rules cover arbitrarily late new exponents and unrestricted integer multiplicities.

The reviewer ran the documented Python command with Python 3.14.3 and assertions enabled.
It terminated normally with 3279 visited prefixes, largest branching position 54 and sole survivor \(((1,1),(2,-1))\).
A second calculation independently bisected the roots at \(2^{-180}\) scale, used the sequential recurrence \(u_{n+1}=yu_n-u_{n-1}\), and exhaustively propagated all affordable integer shifts through frequency 64 in breadth-first order without the native gap pruning.
Exactly three prefixes survived through 64, and for each the first-new-frequency bound there excluded every further nonzero coefficient.
Testing those three zero extensions with the native frequency enclosures through 65536 again left only the target, whose squared norm was enclosed between \(1.409954\) and \(1.411244\).
Finally \(L_1-L_2=-\log|1+e^{it}|\), identifying the unique signed logarithm.
The numerical certificate concerns the specified polynomial and its threshold, while the divergence statement for a shrinking sequence uses the separate signed-tail theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite candidate list](../../claims/Yin_C_G0912_v7.md#finite) | Möbius budget, strict gap pruning, attainment, computability and repeated or boundary roots. |
| [Finding](#finding) | [Lehmer minimum](../../claims/Yin_C_G0912_v7.md#lehmer) | All permissible corrections, strict separation from \(71/50\), identification and two-sided norm bounds. |
| [Finding](#finding) | [J0198 certificate](../../computations/programs/Yin_J_G0198/readme.md#certificate) | Fixed polynomial, normalized quadratic objective, exact arithmetic and trace isolation. |
| [Finding](#finding) | [J0198 reproduction](../../computations/programs/Yin_J_G0198/readme.md#run) | Direct execution, threshold, counts, survivor and comparison with the independent 64-frequency enumeration. |
| [Finding](#finding) | [Native verifier](../../computations/programs/Yin_J_G0198/verify.py) | Root and coefficient intervals, both energy bounds, all integer branches and gap and zero-extension logic. |
| [Finding](#finding) | [Small-measure signed tail](../../claims/Yin_C_G0909_v4.md#tail) | Degree-preserving reciprocal units and unscaled signed corrections, only for the final comparison. |
