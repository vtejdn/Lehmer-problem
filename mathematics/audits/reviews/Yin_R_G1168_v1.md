---
author: Yin
---

# Spectral mass on multiples of many large primes

An agent outside the development of G0909 physical version 3 independently reviewed its three sections on 2026-12-10T12:08 UTC.
The review used the fixed text, its mathematical inputs and the requested scope, without development dialogue, an author explanation or a prior finding for this version.
The reviewer previously contributed to the fixed long-prefix construction used as an input to the example.
The independent review of that earlier construction is retained separately.

<a id="finding"></a>
## The prime window forces an exponentially large degree under a bounded quadratic norm

The single-prime inequality and the spectral and degree conclusions hold with the indicated uniformities.
The example realizes a common positive Fourier lower bound along arbitrarily large degrees for each prescribed finite set of primes excluding three.
Its measures lie in the stated fixed positive interval.

**The individual prime.**
In probability measure the change of variables on the \(p\) inverse branches gives \(\widehat{T_p f}(k)=\widehat f(pk)\) and \(\|T_p\|_{1\to1}\le1\).
The full powered root list gives the boundary log \(p\varepsilon+pT_pf\), regardless of collisions of powered roots.
For a centered real \(h\) and nonnegative constant \(m\), \(\int(m+h)_+\le m+\int h_+=m+\|h\|_1/2\).
Bounding a pointwise maximum by the sum of the two positive parts therefore gives \(4H\le4M+2\|f\|_1+2p\|T_pf\|_1\).
In the power-orbit coefficient inequality take \(a=1\), so \(p^{1+v_p(a)}=p\), and hence \(4H\ge pe^{-M}-1+2M\).
Reversal reflects the angles in both entries simultaneously and preserves \(H\).
The two bounds yield (1), including the sign and factor of \(2M\).
A centered trigonometric polynomial maps to zero when \(p\) exceeds its highest frequency.
Density and contraction give convergence to zero for each fixed centered \(L^1\) function and uniformly on a relatively compact family by a finite net.
For primes tending to infinity with \(p\varepsilon\to0\), (1) has limiting lower bound \(1/2\) on such a family.
This proves the compactness implication without assuming either irreducibility or a bound on degree.

**The weighted count and the degree.**
For \(\varepsilon\le1\) and \(1/\varepsilon\le p\le2/\varepsilon\), \(M\le3\).
The two error terms in (1) have sum at most \((7/2+B)/p\), so a threshold depending only on \(B\) gives \(\|T_pf\|_2\ge c=e^{-3}/4\) for every prime in the interval.
Parseval counts each nonzero signed frequency divisible by \(p\) exactly once.
With \(b_n=|\widehat f(n)|^2\) and \(s_n\) the fraction of window primes dividing \(n\), averaging gives \(\sum_{n\ne0}s_n b_n\ge c^2\).
Here \(0\le s_n\le1\) and \(\sum b_n\le B^2\).
The terms with \(s_n<\delta_B=\min(1/2,c^2/(2B^2))\) have weighted sum at most \(c^2/2\).
Thus the unweighted mass on the complementary set is at least \(c^2/2\), an absolute constant.
If \(B<c\), the individual bound itself precludes examples at sufficiently small measure.

The prime number theorem at modulus one gives \(|\mathcal P|\gg X/\log X\) for all sufficiently large real \(X\), by differencing at \(X\) and \(2X\) with error \(O(X/\log^2 X)\).
Endpoint conventions do not affect this estimate.
For a surviving nonzero \(n\), the product of its distinct window prime divisors divides \(|n|\), so \(\log|n|\ge \delta_B|\mathcal P|\log X\gg_B X\).
For each linear factor, reflection of its root gives magnitude of the coefficient at \(n\ne0\) at most \(1/(2|n|)\), including unit-circle roots by \(L^2\) convergence.
Summing over the \(d\) factors before squaring yields \(\sum_{|n|\ge Y} b_n\ll d^2/Y\), valid for real \(Y\ge2\) and both signs of the frequencies.
The positive absolute mass at \(Y=\exp(c'_B X)\) implies \(\log(2d)\ge c_B X\) after decreasing \(c_B\) and increasing the threshold.
This counting argument allows the mass to be distributed among many surviving frequencies.

**The mixed coefficient and the arithmetic progression in the exponent.**
At \(n=3^k>2\) the specified polynomial is the degree-\(2n\) monic reciprocal unit polynomial of the cited construction.
Its translate by one is Eisenstein at three since \(P_n(X)\equiv(X-1)^{2n}\bmod 3\) and \(P_n(1)=-15\).
The unique root of maximal modulus from the construction applies with frequencies \(n,2\), which are coprime.
That positive real root has a singleton fiber under every positive power, and Galois transitivity makes every fiber have the same cardinality.
This verifies application of degree preservation for every power independently of the primes to be tested.

Dividing \(P_n(e^{it})\) by \(e^{int}\) gives \(2\cos(nt)-11-6\cos(2t)\).
Its negative lies in \([3,19]\) everywhere, so both the measure bound and a centered \(L^\infty\) bound are uniform in \(n\).
Writing \(C=11+6\cos(2t)\), the smaller root \(w\) of \(w+w^{-1}=C\) lies in \((0,1)\).
Expanding \(\log|1-we^{is}|^2\) gives the complex coefficient \(-w^2/2\) at \(s\)-frequency \(+2\).
At \(t\)-frequency \(-2\) the exponential is \(e^{2it}\); evenness removes its imaginary part.
For \(x=\cos(2t)>0\), \(w(x)^2<w(-x)^2\), and the distribution of \(x\) is symmetric.
Pairing \(x\) and \(-x\) shows \(\int xw(x)^2\,d\nu<0\).
The resulting coefficient \(\widehat g(-2,2)\) is strictly positive.

Restriction to \(s=nt\) sends \((h,j)\) to \(h+jn\), so among any fixed finite set of modes only \((-2,2)\) can contribute at \(2n-2\) for all large \(n\).
Uniform two-variable trigonometric approximation bounds the errors in both the restricted and original coefficients by the uniform approximation error.
This proves convergence to that fixed positive value.
Each nonempty finite set \(S\) of primes different from three admits arbitrarily large \(k\) divisible by all the multiplicative orders of \(3\bmod p\), including order one for \(p=2\).
For empty \(S\) take any sufficiently large \(k\).
Every \(p\in S\) divides \(2n-2>0\).
Centering does not change that coefficient, and transfer sends it to frequency \((2n-2)/p\), whose absolute coefficient is bounded above by the \(L^1\) norm.
Thus half the fixed mixed coefficient is a single admissible \(\kappa\), independent of \(S\).
These examples do not test the small-positive-measure hypothesis in (2).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Single-prime estimate](../../claims/Yin_C_G0909_v3.md#prime) | Fourier transfer, constants, contraction, compactness and choice of primes. |
| [Finding](#finding) | [Large-prime window](../../claims/Yin_C_G0909_v3.md#spectrum) | Averaged divisibility counts, absolute spectral mass, degree-dependent tail and exponential degree threshold. |
| [Finding](#finding) | [Simultaneous concentration](../../claims/Yin_C_G0909_v3.md#example) | Specialized seed, measures, power degrees, coefficient sign, alias limit and simultaneous congruences. |
| [Finding](#finding) | [Full-list factorization](../../claims/Yin_C_G0911_v7.md#difference) | Sum over inverse branches with root multiplicity, followed by normalization by \(p\). |
| [Finding](#finding) | [First coefficient on the powered orbit](../../claims/Yin_C_G0917_v5.md#powers) | At \(a=1\), reversed boundary maximum, unit constant coefficient, positive measure and the exact first inequality of (3). |
| [Finding](#finding) | [Prime count at modulus one](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Accepted asymptotic with the error needed to subtract the two endpoints. |
| [Finding](#finding) | [Long-prefix construction](../../claims/Yin_C_G0910_v3.md#long-prefix) | The specialization \(p=2,J=1,q=3,n=3^k>2\), irreducibility, largest root and singleton power fibers. |
| [Finding](#finding) | [Earlier independent finding](Yin_R_G1161_v1.md#finding) | Existing independent review of the long-prefix family used in the example. |
