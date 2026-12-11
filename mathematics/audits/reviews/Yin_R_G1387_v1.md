---
author: Yin
---

# Independent review of frequency scales and divisibility in cyclotomic quotients

At 2026-12-11T05:20 UTC a reviewer for Yin checked the entire fixed G0147 v134 candidate, its Fourier normalizations and the cited statements used in its proof.
The reviewer worked separately on the quartic parameter transfer and had access to the preceding G0147 v129 and v130 results.
The v134 proof was supplied separately from its development, without its author's exploratory discussion or earlier review findings.

<a id="finding"></a>
## Initial frequencies, populated octaves, prime powers and residue classes

I find the two estimates (1), the disjoint-block bounds and the reduced residue class obstruction valid at their stated scopes.
The conclusions impose necessary restrictions on a divergent sequence in the indicated bounded circle norm.

In the truncated Möbius inverse, a positive Fourier frequency receives a term from the \(k\)-th dilation only when \(k\) divides the frequency.
For \(j\le Km\) and \(k>K\) the smaller index is strictly below \(m\), where every original coordinate and Fourier coefficient vanishes.
The sum of the dyadic cutoff symbols is \(\eta(j/(2^h m))-\eta(2j/m)\) at positive integers, with \(h=\lceil\log_2 L\rceil\).
This is one from \(m\) through \(Lm\) and vanishes above \(4Lm\).
The second finite differences of each smooth cutoff have total absolute size \(O(1/B)\), so the kernel majorant in the proof is integrable with uniform integral after splitting at \(\|x\|=1/B\).
Only positive frequencies remain.
No frequencies preceding the selected initial block can therefore increase the ranks in the ordered Littlewood inequality.
Its period-one version permits arbitrary complex coefficients and measures frequency rank from the low end.
It thus applies even with smaller nonzero coefficients in the upper taper.

For (2) each short-divisor subsequence has \(\ell^2\) norm at most the global \(\ell^2\) norm of the positive Fourier data.
For the long-divisor terms the indices for fixed \(n\) are distinct and the reciprocal-square tail is at most \(1/t\), canceling the \(\sqrt t\) from the final norm over \(S\).
The resulting single logarithm is valid even when \(t=1\).
All frequencies in the square of the one-sided analytic polynomial are nonnegative, and the half-open intervals \([2^j,2^{j+2})\) have overlap at most two.
The factor \(\|2P_{<j}+P_j\|_4\le4Y\) and squared overlap bound give the claimed factor 32.
Using \(\|P_j\|_\infty\le\sqrt s\,\|P_j\|_2\) then gives exactly the exponent \(s^{1/4}\) in the fourth norm.
The synthesis bound from \(\ell^{4/3}\) to \(L^4\) gives the cosine tail \(O(K^{-1/4})\), including both frequency signs.
At \(K=(2t)^2\) its contribution multiplied by \(W\le\sqrt t\|a\|_2\) is \(O(\|a\|_2)\).
Inserting the fourth norm into the interpolation inequality gives \(\|a\|_2\ll Hs^{1/2}\log^5(2t)\).
Squaring proves the exponent ten in (1).
The octave with maximal occupancy consequently has at least \(c_H t/\log^{10}(2t)\) terms, whose logarithm is \(\gg\log t\) eventually.
Applying the initial-block bound with \(L=\max(2,2N/m)\) gives the claimed growing relative scale.

The transfer operator \(V_b\) repeats every primitive factor \(g=\gcd(b,n)\) times in the full binomial product and divides the logarithmic sum by \(b\).
At the \(p^e\) filter a coordinate with valuation smaller than \(e\) has identical contributions from the two summands, including when its valuation equals \(e-1\).
A surviving coordinate of reduced frequency \(n/p^e\) has its dilation by \(p\) subtracted with coefficient \(1/p\).
The inverse dilation series converges in operator norm and gives a cost \((p+1)/(p-1)\) including the two transfer operators.
The prime valuations of the remaining tests are unchanged when a different prime power is divided out.
For identical selected supports the two dilations recover the original coordinates and preserve the \(L^1\) norm.
Selecting one failed prime-power condition per removed coordinate gives a divisor keeping the correct support, with at most \(t\) distinct primes.
At modulus one the cited prime count gives a quadratic upper bound for the \(h\)-th prime, and partial summation of its error with exponent three yields the bounded error for \(\sum_{p\le x}1/p-\log\log x\).
The logarithm of the product of prime filter costs is at most \(2\log\log x+O(1)\) up to that last prime.
This checks the power two in (3).

Disjoint nonempty failed tests at a common prime are impossible because the valuation sublevel sets there are nested.
The complementary divisors cancel every coordinate outside the blocks and give opposite signs to the two selected collections of whole blocks.
The pointwise signed fourth moment is at most three times the second moment squared, and Minkowski for the finite vector of absolute block values has the direction used in the proof.
For each block its own least frequency has coefficient \(-a_n/2\), since all its other indices are larger.
This yields the bound on \(h\) without a sign assumption on the binomial exponents.
The elementary substitution in \(\sqrt h\ll H\log^2(2+h)\) first gives \(h\ll(1+H)^4\) and then the reported sharper logarithmic bound.

On a pair of opposite unit classes multiplication by \(k\) returns to one of the two classes precisely when \(k\equiv\pm1\bmod q\).
This holds for every frequency of \(\operatorname{Re}P\), positive and negative, so each harmonic is either retained whole or removed whole.
Summing \(1/(jq\pm1)\) for \(j\ge1\) gives the stated absolute error factor \(O(\log(2K)/q)\).
The higher harmonic tail costs \(O(W/\sqrt K)\) by dilation invariance and the cosine \(L^2\) norm, hence \(O(H)\) by the cited v130 bound with \(K=(2t)^4\).
The leading term can be isolated when the intervening error factor is below one half.
Every one of its \(2t\) nonzero signed frequencies has coefficient magnitude at least one half by integrality.
For the final assertion the common divisors of all the normalized differences are coprime to the normalized minimum, since the whole normalized support has gcd one.
The conclusion applies eventually along \(t\to\infty\), including when the difference gcd is smaller than three.

The external Littlewood and prime-count results were checked at their accepted statement and application scope.
The dual Fourier bound, norm interpolation and constructions in this version were checked directly.
This review did not re-audit the proofs of the external theorems or establish boundedness for unrestricted support.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial frequencies and octaves](../../claims/Yin_C_G0147_v134.md#scales) | Exact divisor cutoff and rank order, positive smooth projection, octave overlap, fourth moment, logarithmic exponent and selected octave scale. |
| [Finding](#finding) | [Prime division and blocks](../../claims/Yin_C_G0147_v134.md#divisibility) | Prime-power normalization, equal selectors, distinct prime count, product estimate, signed deletion and block lower bounds. |
| [Finding](#finding) | [Opposite residue classes](../../claims/Yin_C_G0147_v134.md#residues) | Simultaneous survival of all frequencies in a harmonic, tail cost, absorption, signed coefficient support and normalized gcd. |
| [Finding](#finding) | [Fourier coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Möbius inverse and positive-frequency normalization on the probability circle. |
| [Finding](#finding) | [Endpoint weight bound](../../claims/Yin_C_G0147_v130.md#tail) | Uniform upper bound for \(W/t\) at the full harmonic tail. |
| [Finding](#finding) | [Fixed-window application](../../claims/Yin_C_G0147_v130.md#window) | Scope of divergent supports in bounded quotient norm. |
| [Finding](#finding) | [Normalized Hausdorff–Young](../../claims/Yin_C_G0345_v637.md#limit) | Dual synthesis at \(4/3\) with the correct measure normalization. |
| [Finding](#finding) | [Ordered Littlewood theorem](../literature/JKS24/Yin_U001.md#jks24-u001) | Increasing ranks, arbitrary complex coefficients, both frequency signs and conversion to one period. |
| [Finding](#finding) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one and exponent three only, supplying the last-prime bound and the bounded partial summation error. |
