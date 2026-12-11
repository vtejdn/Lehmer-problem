---
author: Yin
---

# Review of the direct Salem completion of the star equation

<a id="finding"></a>
## Finding on the construction and the first doubling discrepancy

At 2026-12-11T05:38 UTC, an agent for Yin independently reviewed the complete argument in G0147 v138.
The reviewer had no role in developing the proof and received its fixed text without its development discussion or any previous finding on this completion.
The review used the graph and star calculations of v136 directly.
The claimed positive Salem numbers, exact traces, degree bounds and asymptotic exclusion follow for all sufficiently large \(k\).

For the \(k\) disjoint copies of \(K_5\), a subset of vertices has complementary independent set precisely when that complement selects at most one vertex per copy.
Its signed count is \((-1)^{5k}(1-5)^k=4^k\).
Removing the empty subset from the edge-containing case in inclusion-exclusion gives the pole trace \(-1-4^k\).
The prime estimate at modulus one supplies more than \(10k+2\) primes up to \(k^2\) eventually, allowing both exclusions.
Squaring permutes the roots of the odd-arm pole polynomial.
For both sets of arms, multiplying by \(C\) clears the reduced denominators and gives \(A\) leading coefficient \(r\) in degree \(D-1\).
At each simple pole the radial component of the initial velocity has the sign of \(\operatorname{Re}(\zeta^{-1}-1)<0\).
The reversal formula excludes subsequent circle crossings except at one, where the nonzero derivative of the arm sum gives a simple crossing at a single parameter below one.
The strict real bounds on the sum bracket an exterior root at \(s=5\), so it is the only one and the other roots are strictly interior.
The nonzero constant \(1-5r\) then forces irreducibility.
Expanding \(\log(1-5\sum H_i)\) through \(z^{-2}\) adds \(5r\) and \((5r)^2\) to the first two traces, respectively.

At \(\theta\), \(F/C=1-\theta<0\), while the upper arm bound at \(z=5r+1\) gives \(F/C>z^{n-1}+1-5r>0\).
The resulting positive root and its reciprocal use two degrees.
On the unit circle the numerator of \(z^nG/G^*\) has \(n+D-1\) zeros inside, counted with multiplicity, and the denominator has one.
A lift of its argument with total increase \(2\pi(n+D-2)\) therefore gives at least \(n+D-2\) distinct preimages of \(-1\).
The degree count proves simplicity, including at the pole \(-1\) for the doubled arms.

The pole identity gives no torsion zero for the odd arms and only \(-1\) for the doubled arms.
For nonpoles other than one, every arm term has five-adic valuation at least \(-1/4\), since a nontrivial root-of-unity difference from one has valuation at most \(1/\varphi(5)=1/4\).
This bound follows from injective reduction of prime-to-five torsion and the cyclotomic norm in the pure five-power case.
Thus \(x+1\) has valuation at least \(3/4\) at a torsion zero, forcing \(x=\zeta^n=-1\).
The factor \(x+\zeta\) is then nonzero, so \(A(\zeta)=0\).
In both choices \(v_2(n)=h\), so the two-part of the order of \(\zeta\) equals \(2^{h+1}\), giving \([\mathbb Q(\zeta):\mathbb Q]\ge 2^h>D>\deg A\).
Also \(F(1)\ne0\).
After the indicated pole removal, any monic factor omitting the unique exterior root would have all roots on the circle by its nonzero integer constant term.
Kronecker's theorem applies to this monic integral factor, contradicting the torsion exclusion.
The reciprocal minimum has circle conjugates and a unique root of largest modulus, whose singleton class under equality of positive powers transfers to each conjugate by Galois transitivity.

Since \(n>2\), the first two coefficients after the leading term of \(F\) equal those of \(G\).
For odd arms, negation changes the discrepancy to a quantity of magnitude \(\lvert(5r)^2+5r-2-2\cdot4^k\rvert\).
For doubled arms the square-preimage identity gives \(C=(z+1)C_0(z^2)\), with traces \(-1\) and \(-1-2\cdot4^k\).
Removing \(z+1\) from \(F\) adds one to the first trace and subtracts one from the second.
This gives \(T_1(P)=25k\) and \(T_2(P)=(25k)^2-2-2\cdot4^k\), hence a nonzero discrepancy already at index one for large \(k\).
The bounds \(D\le2rL\), \(2^h\le2D\) and \(\log L=O(k\log(2k))\) control \(\log(n+D)\) in both constructions.
The numerator in the claimed ratio is \(k\log4+O(1)\) and the denominator is \(\sigma=25k+O(1)\).
This gives the limit \((\log4)/25\) and rules out each \(\gamma<1\) in the stated range.
The measure itself tends to infinity.
The comparison to v136 uses its stated quartic-transfer bound.
The whole-proof finding covers the graph input and the direct Salem construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Salem construction and growth](../../claims/Yin_C_G0147_v138.md#growth) | Exact quantifiers, root interval, measure, degree, trace identities, limiting ratio and excluded exponents. |
| [Finding](#finding) | [Scaled seeds](../../claims/Yin_C_G0147_v138.md#seeds) | Both arm lists, polynomial coefficients, simple crossing, unique Pisot conjugate outside and the two trace increments. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0147_v138.md#completion) | Delay choices, two strict real signs, winding, distinct circle roots and simplicity. |
| [Finding](#finding) | [Torsion and irreducibility](../../claims/Yin_C_G0147_v138.md#torsion) | Pole alternatives, valuation gap, order and degree obstruction, remaining irreducible factor, Salem property and all positive power degrees. |
| [Finding](#finding) | [Output traces](../../claims/Yin_C_G0147_v138.md#output) | Odd-arm negation, doubled-arm pole removal, both exact traces and degree and growth estimates. |
| [Finding](#finding) | [Quartic-transfer comparison](../../claims/Yin_C_G0147_v136.md#growth) | Compared the stated class and excluded exponent range. |
| [Finding](#finding) | [Graph arms and homotopy](../../claims/Yin_C_G0147_v136.md#star) | Prime labels, pole residues, radial motion, reversal and unique crossing as used for the scaled seeds. |
| [Finding](#finding) | [Graph trace](../../claims/Yin_C_G0147_v136.md#trace) | Inclusion-exclusion over independent complements and the deleted empty-subset contribution. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Used the recorded theorem at modulus one to verify availability after excluding two and five. |
