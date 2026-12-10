---
author: Yin
---

# Review of exact cancellations on a tower of Salem powers

On 2026-12-10T19:52 UTC I independently reviewed the five sections of the completed G0147 version 25 candidate and the source statements used in them.
I reviewed the earlier prime torsion profile and developed separate bounds for power differences on primitive orbits.
I did not develop this Salem construction, its factorization or its sampled-value formulas, and did not receive its proof discussion.

<a id="finding"></a>
## A genuine Salem minimum with the stated power values and conductor costs

For all sufficiently large \(M\), the prime \(q\) exceeds both \(M\) and the fixed odd prime \(p\).
It divides none of \(A,D_M,Q-1\), so reducing the inverse of their product modulo \(q\) gives the allowed multiplier in \([1,q-1]\).
The resulting \(n\) is even, divisible by \(A\) and \(Q-1\), and congruent to one modulo \(q\).
Thus \((n,Q)=A\), and \(n+1\) is prime to both \(Q\) and \(Q-1\), using that \(q\) is odd.
The modulus-one prime number theorem gives a prime in the chosen interval and gives \(\log D_M=\psi(M)\sim M\).
The other factors and the multiplier change \(\log n\) by \(O(\log M)\), since \(Q=Aq=O(M^2)\).
This upper control on the multiplier ensures that \(\log d\sim M\).

The perturbation \(X^{Q-1}(X-2)+c\) with \(0<c<1\) has exactly \(Q-1\) roots in the disk and one outside by Rouché's theorem.
Continuity of roots as \(c\uparrow1\) bounds the number strictly outside by one, counted with multiplicity, and equality in \(|z-2|\ge1\) on the circle occurs only at one.
Removing \(X-1\) leaves \(f/X\) nonzero at one, and its opposite signs at one and two provide the exterior root.
The factor \(X\) in \(f\) is interior.
For \(\rho>1\), the second Rouché comparison gives \(n+Q-1\) interior roots for \(\rho X^nf-f^*\), so the same limiting argument gives at most one exterior root for \(F\).
For fixed \(1<t<2\), \(f(t)\) is negative of order \(t^Q\), while \(f^*(t)=O_t(t^Q)\), so \(F(t)<0\) eventually.
At two it is positive.
The resulting unique simple root lies between \(t\) and two and converges to two from below.
The reversal of \(F\) at its actual degree is \(-F\), so it has precisely one interior root, the reciprocal of that exterior root.

Modulo two, \(f=X(X^Q-1)/(X-1)\) and \(f^*=(X^Q-1)/(X-1)\), giving the claimed product for \(F\).
Both factors are separable, and the only common root of \(X^{n+1}-1\) and \(X^Q-1\) could be one, which was removed from the second factor because \(Q\) is odd.
Thus the reduction is squarefree.
For odd \(t\) the roots of \(\overline{\Phi_t}\) have exact order \(t\), and for \(e\ge1\) the multiplicity in \(\overline{\Phi_{2^e t}}\) is \(2^{e-1}\).
This leaves just orders \(t\) and \(2t\) with \(t\mid n+1\) or \(t\mid Q\), and eliminates repeated cyclotomic factors over the integers.

When \(t\mid n+1\), evaluating at odd order \(t>1\) gives \(2(z^{Q-1}-1)\) as the vanishing condition, incompatible with \((n+1,Q-1)=1\).
At even order \(2t\), \(z^{n+1}=-1\) since \((n+1)/t\) is odd, and the sum \(z+\cdots+z^{Q-2}\) could vanish only if \(2t\mid Q-2\), an odd integer.
When \(t\mid Q\), the nontrivial odd orders have \(f(z)=f^*(z)=2\), so precisely the orders dividing \((n,Q)=A\) survive.
For even order \(2t\) one has \(z^Q=-1\), \(f(z)=-2/(1-z)\) and \(f^*(z)=zf(z)\), requiring \(2t\mid n-1\), again impossible.
These checks include order two, and order one occurs simply by the squarefree reduction.
Consequently \(X^A-1\) is the entire cyclotomic part.
Its removal leaves a monic reciprocal polynomial with constant term one.
Every monic integral factor has unit constant term, so the factor containing \(\lambda\) must also contain \(\lambda^{-1}\) to balance its root product.
Any further irreducible factor would have all roots on the circle and be cyclotomic by Kronecker's theorem.
Thus \(H\) is itself the Salem minimum and \(m(H)=\log\lambda\).
For every \(b\ge1\), exactly one embedding of \(\mathbb Q(\lambda)\) fixes \(\lambda^b\), since no other conjugate has modulus \(\lambda\).
Separability therefore gives full degree at every power, with no restriction to powers of \(p\).

For \(a=p^j\mid A\), each \(m\le M\) divides \(D_M\), so \(am\mid n\).
Thus \(w^n=1\) for every preimage \(w^a=z\), and \(w^A=z^{A/a}\) is independent of the preimage.
Away from \(w^A=1\), dividing \(F(w)=w^Q-1\) by \(w^A-1\) gives precisely \(\Phi_q(z^{A/a})\).
At \(w^A=1\), differentiation using \(w^n=w^Q=1\) gives \((nf(w)+Q)/A\).
This equals \(U\) except at \(w=1\), where \(f(1)=2-Q\) gives \(-D\).
There are \(a\) distinct preimages, and one equals one precisely when \(z=1\).
Factoring the differences of powers thus yields all three branches of (3).
If \(m\nmid A/a\), the image of the primitive \(m\)-orbit is uniform at order \(m/(m,A/a)>1\), by the surjection on reduced residue groups.
That order is below \(q\), so the two nonzero products of \(z^q-1\) and \(z-1\) agree over the image orbit.
This proves the exact zero signed logarithms there and accounts for the extra \(\log(D/U)\) at \(m=1\).

The prime profile applies at cutoff \(M\) because \((q-1)^{1/2}\le M<q\) eventually.
For any exceptional image order \(t\), every possible original order has the form \(tp^v\), \(0\le v\le k\), so taking all tower levels incurs just the stated \(k+1\) bound per \(t\).
Including \(t=1\) removes every derivative branch.
Since \(k=O(\log M)\), reserving half the target exponent for the initial exception estimate suffices for \(O_{p,\epsilon}(M^\epsilon)\) original exceptions.
Both one-sided means at each retained order are \(a(C_*+O_{p,\epsilon}(M^{-\delta}))\).
The reverse triangle inequality applied to the two absolute first moments gives (6) with \(p\) fixed, and their sum gives the upper bound of order \(A\) for the top pair.
Zero means of both logarithms make the two parts of their difference equal.
The raw and circle-centered logarithms differ by \(a\log\lambda\), as required by the full power formula.

All divisors of \(A/a\) are below the cutoff eventually.
Counting those divisors, summing their harmonic weights, and summing their totients give the three multipliers \(k-j+1\), \(1+(k-j)(1-1/p)\), and \(A/a\) in (7).
The order-one correction has weight one in every unnormalized sum.
Since \(\log U\sim M\) and \(D/U=(n(Q-2)-Q)/(2n+Q)\asymp Q\), its logarithm contributes \(O(\log M)\).
In particular the full ordinary totient numerator is independent of the level, and the normalized ordinary mean is uniformly asymptotic to \(\pi^2 A/(3M)\).
At the last two levels the support sets are respectively \(\{1\}\) and \(\{1,p\}\), giving the displayed untrimmed asymptotics and exact deletion costs.
These conclusions concern degree \(d\) with cutoff \(\sim\log d\) and original positive measure approaching \(\log 2\).
As an independent arithmetic check, I used \(M=4,p=3,A=3,q=5\) and the prescribed multiplier, obtaining \(n=2016\), \(d=2028\), \(U=1349\) and \(D=8731\).
Integer polynomial division and resultants against \(\Phi_m(X^a)\) for \(m=1,2,3,4\) gave \(8731,1,1819801,1\) at \(a=1\) and \(15888682531,1,1,1\) at \(a=3\).
These are exactly the predicted resultant magnitudes, including both exceptional derivative values.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Salem construction](../../claims/Yin_C_G0147_v25.md#construction) | Modular choice and size of \(n\), both Rouché limits and localization of the exterior root. |
| [Finding](#finding) | [Cyclotomic removal](../../claims/Yin_C_G0147_v25.md#torsion) | Squarefree mod-two reduction, four order cases, absence of further factors and preservation of degree. |
| [Finding](#finding) | [Sampled power values](../../claims/Yin_C_G0147_v25.md#values) | Complete preimage product, derivative branches, image orbits and exact signed orbit norms. |
| [Finding](#finding) | [Power differences](../../claims/Yin_C_G0147_v25.md#distance) | Single exceptional set for all levels, two partial means and the lower and upper scales of the top distance. |
| [Finding](#finding) | [Conductor costs](../../claims/Yin_C_G0147_v25.md#averages) | Exact signed sums, normalization, trimming and the degree and measure ranges. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus-one prime counts and von Mangoldt sum for \(\log D_M\). |
| [Finding](#finding) | [Kronecker characterization](../literature/Smy08/Yin_U001.md#smy08-u001) | A monic unit factor supported on the unit circle is cyclotomic. |
| [Finding](#finding) | [Full degree of Salem powers](../../claims/Yin_C_G0147_v12.md#salem) | Unique exterior conjugate, singleton embedding fiber and irreducible full powered polynomial. |
| [Finding](#finding) | [Prime cyclotomic profile](../../claims/Yin_C_G0147_v22.md#profile) | Exact resultant at nontrivial orders below \(q\) and individual-conductor errors for either sign. |
| [Finding](#finding) | [Conductor weights](../../claims/Yin_C_G0147_v21.md#window) | Critical comparison and the ordinary, harmonic and natural normalizations. |
| [Finding](#finding) | [Small-measure harmonic condition](../../claims/Yin_C_G0147_v6.md#scale) | Untrimmed harmonic statistic and required original degree and measure scale. |
