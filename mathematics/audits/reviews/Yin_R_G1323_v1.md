---
author: Yin
---

# Review of the collision orders and minimum derivative heights of a Salem family

On 10 December 2026 at 23:39 UTC a reviewing agent examined the complete frozen text prepared for G0147 v70 on behalf of Yin and checked all its directly cited inputs.
The reviewer had developed separate examples of single-order height discrepancies and had previously worked with the golden-ratio prefix construction.
The reviewer did not develop v70 or receive a proof summary or previous finding for this version.

<a id="finding"></a>
## Exact orders, coefficient minima and fixed power pairs

The four sections establish (1)–(6), including the uniform error over the indicated even divisors, and the effective classification for each fixed pair of distinct positive powers.
The fixed positive limiting measure applies to the actual Salem seeds.

### Complete factorization and the collision locus

The alternating trace evaluations of the earlier golden-ratio construction apply with \(N=D\ge2\).
They provide \(D\) simple compact trace roots and a single trace root above two, together with the positive exterior root approaching \(\gamma\) from below.
For a torsion zero, dividing the Laurent expression by the unit monomial gives exactly the equation between \(x-x^{-1}\) and \(y=x^D\) in the text.
At \(y=1,-1\) its right side equals one and minus three respectively, precluding equality.
For \(r\ge32\) the conjugate of argument \(2\pi/r\) has \(4\sin(2\pi/r)\le4\sin(\pi/16)<2\cos(\pi/16)-1\).
Every automorphism of the \(y\)-field extends to the cyclotomic field of \(x\).
For \(r<32\) the root \(x\) satisfies a quadratic over \(\mathbb Q(y)\), so its degree is at most 60 and its order at most 7200.
For the elementary order bound, \(\varphi(p^k)^2/p^k=p^{k-2}(p-1)^2\) is at least one except for \(p^k=2\), where it is \(1/2\).
The required divisibility of \(D\) gives \(y=1\), finishing the exclusion.
The monic unit factors missing the unique exterior root would be cyclotomic by Kronecker, proving that the full polynomial is the Salem minimum.
The unique dominant conjugate proves preservation of degree at all powers.

If \(aq\mid D\), every preimage \(v\) of \(z\) satisfies \(v^D=1\).
The even degree makes \(\prod_{v^a=z}F(v)=F_{[a]}(z)\).
The factors \(-v^{D+1}\) yield the common value \(-z^{D+1}=-z\), since \(D\) is even.
The squared least common multiple is divisible by \(aq\) for every \(a,q\le Y\).
For powers one and two the single multiple in \(B\) suffices because \(D=2B\).
The two asserted window scales follow from \(\log\operatorname{lcm}(1,\ldots,Y)\sim Y\).

For \(w^2=z,\ y=z^B\), the two factors \(F(\pm w)\) have the common even part \((y^2-1)(z-1)\) and opposite odd parts \(\mp (y^2-y+1)w\).
Subtracting \(P(z,y^2)\) from their product gives the quadratic in (3).
At \(y=-1\) the braces equal \(-2z\).
For other \(y\ne1\) division by \(z y(y+1)\) gives the stated equation for \(t=z/y\).
The exponents producing conjugates near \(-1\) are coprime in each of the three parity cases, and \(4\pi/r\le4\pi/100<2/5\) in the exclusion range.
Then \(2-3|y+1|>2|y+1|\), contradicting \(|t-t^{-1}|\le2\).
In the finite remaining range the degree bound on \(z\) yields order at most \(2\cdot198^2<80000\).
The divisibility of \(B\) would force \(y=1\), proving the necessity, while the factor \(y-1\) proves sufficiency.
The odd collision weight is the odd part of \(B\), and the total is \(B\) by the divisor totient sum.
On a band there are at most \(\tau(B)\) contributing conductors, each of weight at most \(M\), and \(\tau(B)=B^{o(1)}=o(M)\) on the specified square-root scale.

### All nonzero normalized coefficients

At a collision \(F(z)=-z\) is a unit, and \(t=(1-\xi^{-1})T\) effects the exact affine substitution in the normalized polynomial.
Expanding (3) gives the three nonnegative coefficient arrays in (5), of maximum index \(4B+1\).
The first terms \(A_1=W_1=2B,\ V_1=0\) give \(c_q=4B(1-\xi^{-1})(z-z^{-1})\), equivalent to (4).
For \(q>2\) both cyclotomic factors of \(c_q/(4B)\) are nonzero algebraic integers, so their average log moduli are nonnegative, and their conjugate absolute values are at most two.
This gives the two endpoints in (4).

Dividing \(z^2A_s+zV_s-W_s\) by \(z\) gives imaginary part \((A_s+W_s)\sin\theta\), nonzero when \(A_s+W_s>0\) and \(q>2\).
The prefactor of absolute value two cancels the possible \(-\log2\) loss in the average logarithm of \(|\sin\theta|\), since \(2|\sin\theta|=|1-z^2|\).
The other prefactor \((1-\xi^{-1})^s\) has nonnegative mean logarithm, proving the height lower bound \(\log(A_s+W_s)\).
For \(2\le s\le4B-2\), comparison of binomial factors gives \(\binom{2B}{s}/\binom{4B}{s}\le2^{-s}\) with the usual zero convention.
Unimodality then bounds \(W_s\) below by \(3\binom{4B}{2}/4\), exceeding \(16B\) for all large \(B\).
In the final three positions the unpowered coefficient has magnitude at least one because \(V_s>W_s\) and \(A_s=0\).
Pairing primitive dyadic roots by \(\xi\mapsto-\xi\), or using \(\xi=-1\) in order two, gives \(|1-\xi|\ge\sqrt2\) at least half the time.
The Chinese remainder theorem gives uniform projection to the dyadic orbit.
The positive logarithm on this half alone yields a height of order at least \(B\) for each of the final terms, proving strict minimality of the linear coefficient.

At \(q=2\), \(A_2=2B^2+3B,\ W_2=6B^2-B,\ V_2=3B^2\).
The sign and factor \(-8\) give the positive integer \(8B(7B-4)\), and the constant and linear terms vanish.
For \(3\le s\le4B-3\) the subtraction from \(\binom{4B}{s}\) in \(W_s-A_s\) is at most the sum of \(\binom{2B}{s}\) and \(\binom{2B+2}{s}\).
At \(B\ge8\) their combined relative bound is at most \(2^{-3}+(9/16)^3<2/3\).
The resulting positive lower bound is of order at least \(B^3\), with \(V_s\) increasing the absolute value.
The last four coefficients have \(A_s=0,\ V_s\ge1\) and an exponential factor \(2^{s+1}\).
This proves the quadratic minimum and its uniqueness for large \(B\).

The exact untruncated mean log modulus of \(c_q\) is the sum of the first three terms of (6).
Indeed \(\xi\) and \(z^2\) project uniformly to their separate primitive orbits of orders \(q_2\) and \(q/2\), and the norm of \(1-\xi\) in its own field is two.
The difference between the height and this signed mean is the mean negative logarithm because \(c_q\) is integral.
A negative logarithm requires one factor to have modulus less than \((4B)^{-1/2}\), which forces its order \(l\gg\sqrt B\) by the lower bound \(4/l\).
Möbius inversion in the short interval of arguments gives relative mass \(O(B^{-1/2}+\tau(l)/\varphi(l))\).
Here \(l\le B\) and \(\tau(l)/\varphi(l)\le \tau(l)^2/l\), giving \(O_\epsilon(B^{-1/2+\epsilon/2})\) after choosing the divisor-bound exponent sufficiently small.
Even on this exceptional union the two factors are each at least \(4/B\), so the negative logarithm is \(O(\log B)\).
This proves the uniform remainder without requiring independence of the two orbit projections.

### Arbitrary fixed pairs

The polynomial \(B_t(Z,y)\) is the product over the \(t\) distinct preimages for \(Z\ne0\), and its degree in \(Z\) is at most two, including at specializations that lower the degree of \(P\).
For \(A=\operatorname{lcm}(a,b)\) the condition \(A\mid D\) identifies \(v^D\) with \((z^{D/A})^{A/t}\) for every preimage \(v^t=z\).
At \(y=-1\) at least one specialization uses \(-3X\); if both do, the distinct powers \(3^a,3^b\) still separate the moduli on the entire unit circle.
The polynomial derivative bound specified in the text gives an effective neighborhood with no equality.
The conjugate-near-\(-1\) bound therefore leaves finitely many possible \(y\).
A retained identity in \(Z\) gives a collision at every preimage of that \(y\), and \(P(X,1)=-X\) gives such an identity with value \(-Z\) for all powers.
At a discarded \(y\) a nonzero polynomial of degree at most two gives either no candidate or \([\mathbb Q(z):\mathbb Q]\le2\varphi(\operatorname{ord}y)\).
The resulting uniform finite order bound is eliminated by making \(D/A\) a multiple of those orders, which would send every such candidate to the retained \(y=1\).
The retained set is Galois stable, so counting its disjoint torsion fibers gives the total totient weight as well as the asserted classification.
All extra divisibilities for a fixed finite collection of pairs are compatible with the original condition on \(B=D/2\).
These conclusions concern specified powers of seeds whose measures stay positive and bounded, and their collision orders alone do not settle the unrestricted test at large dyadic depth.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complete Salem minimum](../../claims/Yin_C_G0147_v70.md#minimum) | Full torsion exclusion, seed measure and all-power degree, equality on joint grids and both prefix scales. |
| [Finding](#finding) | [All collision orders](../../claims/Yin_C_G0147_v70.md#collisions) | Exact algebraic difference, both torsion bounds, full weight, even weight and band estimate. |
| [Finding](#finding) | [Coefficient minima](../../claims/Yin_C_G0147_v70.md#jets) | Every coefficient range at both kinds of even conductor, unique minima, uniform height correction and its measure scope. |
| [Finding](#finding) | [Fixed powers](../../claims/Yin_C_G0147_v70.md#pairs) | Effective torsion base set, specializations, discarded-point elimination, total fiber weight and simultaneous finite collections. |
| [Finding](#finding) | [Golden-ratio construction](../../claims/Yin_C_G0147_v12.md#salem) | Alternation, irreducible exterior factor, unit modulus on the grid and degree preservation. |
| [Finding](#finding) | [Exterior limit and degree scale](../../claims/Yin_C_G0147_v12.md#degree) | Convergence from below and the logarithmic least-common-multiple asymptotic. |
| [Finding](#finding) | [Normalized Taylor coordinates](../../claims/Yin_C_G0147_v62.md#derivatives) | Affine substitution at the odd component, normalization and minimum over all nonzero coefficients. |
| [Finding](#finding) | [Cyclotomic norm at one](../literature/Lou97/Yin_U001.md#lou97-u001) | Exact norms of the two cyclotomic factors at orders \(q_2\) and \(q/2>1\). |
