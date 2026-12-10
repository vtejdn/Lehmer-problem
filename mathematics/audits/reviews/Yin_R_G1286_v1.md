---
author: Yin
---

# Review of the binary valuation model for forbidden prime-power ratios

On 2026-12-10T20:36 UTC I independently reviewed the three sections of the completed G0147 version 34 candidate, including the exact rational computation.
I had examined related conductor problems but did not develop this exclusive-or model or receive its proof discussion.
I also checked how the stated conclusion uses the shell and finite-mesh outputs of version 32.

<a id="finding"></a>
## The unrestricted low set has the stated natural and logarithmic densities

On 2026-12-10T20:39 UTC I checked the two added attribution sentences against the public OEIS entry.
The author field dates Antti Karttunen's entry to February 5, 2016, and its former title explicitly defines the same set by the binary exclusive-or of the prime exponents.
Peter Munn's 2019 comment says that removing trailing base-\(p\) zeros gives each integer coprime to \(p\) exactly once, which selects precisely one exponent on each \(p\)-valuation line.
The current title records the recursive squarefree-even-part times square description; OEIS credits that updated title to Munn in 2024.
I verified that removing just the two attribution sentences recovers the previously reviewed candidate byte for byte. [OEIS A268390, author, comments and extensions](https://oeis.org/A268390)

Fixing all valuations except \(v_p(n)\) fixes a unique value for that remaining coordinate if the exclusive-or sum is to be zero.
Thus different exponents on one \(p\)-line cannot both be in the low set, for arbitrary positive jump length, including jumps involving carries.
For finite \(S\), the Chinese remainder theorem gives the product of the exact valuation probabilities.
The sum of the densities of the tails \(p^e\mid n\) tends to zero as the cutoff \(e\) grows, justifying arbitrary events in the finite valuation vector.
For one geometric exponent with parameter \(x\), independent bits of probabilities \(x^{2^j}/(1+x^{2^j})\) produce precisely probability \((1-x)x^k\) for the integer \(k\), by its binary expansion and the product identity in the candidate.
The chance of a one beyond a large bit vanishes by the sum of these probabilities.
Bits at different positions and for different primes are consequently independent before the zero-parity restrictions.
Each parity-even factor in (1) is half of one plus the expected product of the bit signs.
This proves the finite-set formula and the limit over all bit positions.

For \(j=0\), \(\prod_{p\in S}(1-p^{-1})/(1+p^{-1})\to0\) along initial prime sets since the reciprocal Euler product diverges.
For \(s=2^j\ge2\) the arithmetic factor is \(\zeta(2s)/\zeta(s)^2\), by absolute convergence.
The uniform loss per parity factor is bounded by the probability that any prime contributes a one at that bit, at most \(\sum_{k\ge2}k^{-s}\le2^{-s}(1+2/(s-1))\).
These losses are summable in \(j\), justifying the numerical product limit and its positivity.
Monotonicity concerns the numerical densities of initial finite-prime models; no nesting of the underlying zero sets is needed.

For the actual all-prime density, \(n=v^2b\) with \(b\) squarefree is unique even when the two factors share primes.
At each prime, \(v_p(b)\in\{0,1\}\) occupies only the lowest bit and does not cause a carry into the shifted digits of \(v_p(v)\).
Thus the least bit condition is even parity of \(\Omega(b)\), and the remaining conditions are exactly \(E(v)=0\).
The indicator of an even number of prime factors on squarefree integers is \((\mu_{\mathrm M}^2+\mu_{\mathrm M})/2\), including the value at one.
Expanding the squarefree count by square divisors gives the error \(O(\sqrt x)\) including the tail of the main term.
For the signed count, the convolution identity \(\mu_{\mathrm M}(n)\log n=-(\mu_{\mathrm M}*\Lambda)(n)\) combines with the modulus-one estimate \(\psi(y)=y+O(y/\log^2(2y))\).
The main sum against \(\mu_{\mathrm M}(b)/b\) is bounded in absolute value by \(1+1/x\) after the scaling by \(x\) is removed, from \(\sum_{b\le x}\mu_{\mathrm M}(b)\lfloor x/b\rfloor=1\).
The error after scaling is \(O(1)\) because the dyadic intervals in \(x/b\) give a summable majorant \(O((1+h)^{-2})\).
Finally replacing \(\log n\) by \(\log x\) costs at most \(\sum_{n\le x}\log(x/n)=O(x)\).
These calculations give the stated squarefree even count \(x/(2\zeta(2))+O(x/\log(2x))\).

In summing over \(v\le X^{1/4}\), the individual estimates at \(x=X/v^2\) have aggregate error \(O(X/\log X)\) since \(\log x\ge(\log X)/2\).
The remaining count and the extrapolated main term both cost \(O(X^{3/4})\) using \(\sum_{v> X^{1/4}}v^{-2}\).
The resulting density is \((2\zeta(2))^{-1}\sum_{E(v)=0}v^{-2}\).
Under probability proportional to \(v^{-2}\), the prime exponents are independent geometrics with parameters \(p^{-2}\) and a large omitted prime occurs with probability at most \(\sum_{p>z}p^{-2}\to0\).
The parity products therefore start at the \(s=2\) factor, giving exactly (2) after the prefactor \(1/2\).
This argument treats the lowest all-prime bit separately and proves the absolute error in (3).
Partial summation transfers the count to a fixed logarithmic shell with relative error tending to zero.
Applying the count at each of finitely many fixed scales is simultaneous, and taking a difference of counts costs \(O(X/\log X)=o(H)\) under the stated short-interval hypothesis.

I reexecuted the rational bounds using integer powers and exact fractions.
The discretization of the first \(K\) summands in each zeta value loses at most \(K/10^{24}\), and the adjacent integrals enclose the remaining decreasing sum.
Using the lower numerator with the upper squared denominator for the lower ratio, and reversing them for the upper bound, encloses every Euler factor.
The loss from all omitted factors is at most \(3\cdot2^{-64}\) by the preceding union estimate and the double-exponential decay.
The rational lower and upper endpoints, rounded down to twenty decimal places, were \(0.32368043667030065707\) and \(0.32368043668154477973\).
They verify both strict asserted inequalities.
Separately, evaluating the Euler factors at higher precision gave \(0.3236804366759227559\ldots\); directly enumerating the exclusive-or condition through \(10000\) gave \(3219\) members.
The resulting complementary proportion \(1-c<0.67631956334\) is an upper limit on what the pair exclusions alone force, valid even when every prime and every jump length is tested.
The arithmetic comparison with \(67/100\) keeps the distinction between the fixed logarithmic shell and a cutoff chosen from the finite mesh.
No realization of the exclusive-or low set by a polynomial follows from the model.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Binary exclusion and finite densities](../../claims/Yin_C_G0147_v34.md#binary) | Verified OEIS identity and attributions, single point on a coordinate line, independence of digits of geometric exponents, Euler factors and the finite-prime limit. |
| [Finding](#finding) | [Density of the unrestricted model](../../claims/Yin_C_G0147_v34.md#density) | Squarefree factor and least bit, quantitative Möbius sum, absolutely convergent weighted model and ordinary and logarithmic scale statements. |
| [Finding](#finding) | [Numerical bound](../../claims/Yin_C_G0147_v34.md#bound) | Exact rational zeta enclosures, omitted tail, complement and scope of the obstruction. |
| [Finding](#finding) | [Modulus-one von Mangoldt estimate](../literature/Ked07/Yin_U001.md#ked07-u001) | The modulus-one error at logarithmic exponent two used in the Möbius convolution. |
| [Finding](#finding) | [Excluded jumps in a shell](../../claims/Yin_C_G0147_v32.md#shell) | The exact low-set premise on fixed prime-power jumps and its logarithmic-shell normalization. |
| [Finding](#finding) | [Arithmetic fixed-interval consequence](../../claims/Yin_C_G0147_v32.md#interval) | Meaning of the guaranteed \(67/100\) and the finite choice of cutoff compared with the abstract model. |
