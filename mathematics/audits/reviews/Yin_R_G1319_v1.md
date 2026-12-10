---
author: Yin
---

# Review of the first small dyadic quotient height on Salem minima

On 10 December 2026 at 23:15 UTC a reviewing agent examined the four-section fixed candidate for G0147 v66 on behalf of Yin.
The reviewer developed the earlier v64 construction for other block lengths and had separately used the fixed Pisot-completion interface in v26.
The reviewer did not develop v66 or receive its proof discussions and reconstructed the new even-block identities, parameter choices and limits from the fixed text and its inputs.

<a id="finding"></a>
## The height spectrum, Salem specializations and endpoints

The all-conductor trichotomy (1) and the two constructions hold.
In the power-of-two construction the first noncolliding dyadic quotient of height at most any fixed \(B\ge\log4\) occurs at \(2p\) for all sufficiently large inputs.
The second construction gives simultaneous growth on every conductor through an initial interval asymptotic to the logarithm of the degree.
Both use actual irreducible Salem minima whose measures tend to \(\log2\) from below and whose degrees are preserved by every positive power.

### The quotient at every conductor

The expanded parent \(A=(X^p-1)Q\) has coefficient list \(1,-2,1,-1,2,-1\) at exponents \((K+1)p+2,(K+1)p+1,Kp,p+2,1,0\), so the circle bound eight is uniform in both parameters.
For \(w^2=z\), the monic product over \(w,-w\) has the correct positive overall sign since \(\deg Q=Kp+2\) is even.
If \(q\mid p\), the common value \(w^p=(-w)^p=z^{p/2}\) is \(1\) precisely for \(2q\mid p\), and is \(-1\) otherwise.
At \(v^p=1\), \(Q(v)=-v(2+Ks(v))\).
Multiplying these expressions for \(w,-w\) uses \(s(w)s(-w)=|1-w^2|^2=s(z)\) and yields the first quotient, including \(q=1\), where it equals \(4K+2\).
At \(v^p=-1\), the odd length of \(T_K\) gives \(Q(v)=1-v^2\).
The quotient is then \((1-z)^2/[-z(2+Ks(z))]=s(z)/(2+Ks(z))\), positive since this case excludes \(q=1\).
The lower bound for height follows at every embedding by using the larger of the quotient and its reciprocal as specified in each case.

For \(q\nmid p\), \(z^p\ne1\) and neither of \(z^{p/2}\pm1\) vanishes.
Cancelling exactly one factor of \(z^{p/2}-1\) in the ratio of the three sparse parent evaluations leaves the two integral projective coordinates in the text.
Every archimedean maximum is at most \(2\cdot8^2\); the finite contributions for an integral pair are nonpositive and the denominator is nonzero by torsion exclusion.
This proves the upper bound \(\log128\) on the entire complementary set.
For \(K>128\) the strict inequalities on the divisors prove exactness of the set.
The sum over odd divisors is \(\sum_{q\mid p_{\rm odd}}\varphi(q)=p_{\rm odd}\), which verifies the even-order weight as well.

### Excluding torsion and identifying the actual minimum

For each fixed odd multiple \(K\) of \(U\), arbitrarily large \(r\) are multiples of the order of two modulo the odd part of \(L\) and exceed \(v_2(L)\).
The fixed two-variable torsion bound applies for even and composite specializing exponents since it bounds the coordinates on the curve before specializing.
Hence \(x=ab\) with \(a\) of odd order, \(b\) of dyadic order, and \(x^p=a\).
At \(a=1\), the proposed equation equates \(K(2\Re x-2)\le0\) to two.
If \(b\) has order \(2^t\ge4\), then \(1+2^{t-1}\) is odd and maps \(b\) to \(-b\), and the exponent can be chosen to act trivially on \(a\).
Writing \(S=T_K(a)\), the odd-in-\(x\) part of the two vanishing equations gives \(aS+1=0\), while their even part gives \((1+x^2a)S=0\).
Thus \(S\ne0\) and the odd component of \(a^3b^2=-1\) gives \(a^3=1\).
Since \(a\ne1\), \(T_{K+1}(a)=1+aS=0\) would imply \(3\mid K+1\) although \(3\mid U\mid K\).

At \(b=1\) the diagonal identity is the golden-ratio completion of degree-two seed.
At \(b=-1\), multiplication by \(X-1\) gives \(X^K h-h^*\) with \(h^*=1+2X+X^3\).
Substitution \(X\mapsto-X\) gives exactly \(X^K g_1-g_1^*\) for odd \(K\), since \(h(-X)=-g_1(X)\) and \(h^*(-X)=g_1^*(X)\).
The cubic \(g_1\) has no root among \(\pm1\), both critical values are negative, its positive real root exceeds two, and its conjugate pair has product equal to the inverse of that root.
The torsion-order calculation of v26 is algebraic and applies to any delay for both signs, independently of the eventual root-location part of that result.
It bounds the order of \(a\) in the first case by 128 and that of \(-a\) in the second by 288.
In both cases the odd order of \(a\) divides \(U\), and \(T_K(a)=0\) contradicts the original equation \(J_K(\pm a,a)=0\).

For arbitrary even \(p\) the exact divisor in the parent is \(T_p=(X^p-1)/(X-1)\), including every nontrivial \(p\)-th root.
The identities of the multinacci polynomial yield \(X^{Kp}f+f^*=T_p Q\) by expanding \((X^{Kp}-1)f+(f+f^*)\).
Rouché on the original circle for the scalar \(t<1\) counts a single exterior root with multiplicity, and a second strictly exterior root at \(t=1\) would persist at nearby parameters.
The strict signs at \(\theta_{p+1}\) and at two give the simple root \(\theta_{p+1}<\lambda<2\).
Reciprocity supplies its inverse, and the rest are circle roots since no second exterior root exists.
Without any torsion root in the monic unit quotient, Kronecker forces every irreducible factor to use an exterior root.
This proves irreducibility including multiplicities, and degree \(Kp+2>2\) makes the unit a Salem number.
The embedding over \(\lambda^a\) is the only one of that modulus giving this value, so transitivity of the embedding fibers rules out any degree loss.
Finally \(\theta_{p+1}\to2\) suffices even when \(K\) varies.

### First passage, valuations and the interval of all orders

The congruences \(K\equiv0\bmod U\) and \(K\equiv-1\bmod 2^j\) allow unbounded \(j\), after which \(p\) can be taken arbitrarily large at that fixed \(K\).
The condition \(b(d)>2K\) then gives \(p\ge d/b(d)\), whereas \(p/d\to0\).
The two divisibility cases already cover every dyadic order through \(p\).
At \(q=p\), the displayed projective pair gives height at most \(\log(2+4K)\) while its reciprocal at every embedding exceeds \(K\), verifying the scale \(\log(d/p)+O(1)\).
The Haar positive part of \(\log|Q|\) is bounded by the sparse-parent inequality and the integrable kernel \(\log^-|1-e^{it}|\); monicity gives nonnegative signed mean and thus controls its negative part.
The square-preimage identity and Haar invariance give the same uniform conclusion for the full log ratio, in both sign comparisons with the single-orbit estimates.

At \(q=2p\) one has \(z^p=-1\) and the two square roots have fourth roots of unity as their \(p\)-th powers.
When \(K\equiv-1\bmod4\), the geometric sum is \(-y^{-1}\) at all three relevant arguments \(y\), giving the stated expression with \(u=w^{p+2}\).
The projective numerator and denominator have maximum at most four at every embedding, and equality of the quotient with one would make \(u\) a primitive third root despite its dyadic order.
Since \(K\to\infty\), all earlier dyadic heights exceed any fixed \(B\ge\log4\) eventually.

The reduction of \(Q\) has multiplicity exactly two at one: \(T_K(1)\) is odd and \(p+2\) is twice an odd integer.
For \(p\ge8\), the value at \(q=4\) reduces to \((K^2+4K+2)/(K+1)\), with numerator congruent to \(-1\bmod K+1\).
Its rational height is the logarithm of that numerator; its valuation and that of its difference from one both equal \(-v_2(K+1)\).
At the next full power along \(z=-1\), multiplication of the two conjugate evaluations at \(i,-i\) gives \(x_4^2\), whose difference from one has twice this negative valuation.
These are precisely \(2^j\varphi(q)=2\) in the two stated cases.
The two measures in either pair are bounded positive multiples of \(\log\lambda\).
Meanwhile \(Q_{[2]}-Q\ne0\) by the unequal measures, so only finitely many equality orders can be removed from the infinitely many even conductors outside the divisor set with height at most \(\log128\).

For the second selection the odd integers in \([T/250,T/200]\) exist for large \(T\) and \(120(K+1)\le T\).
The fixed torsion bound gives an order at most \(T\), hence dividing \(p\), contradicting the previously checked \(y=1\) calculation.
Every \(2q\) for \(q\le T\) divides \(p\), and \(\log d=\log\operatorname{lcm}(1,\ldots,T)+O(\log T)\sim T\) by the prime number theorem.
The resulting pointwise positive logarithm exceeds \(\log K=\log\log d+O(1)\); the same Haar bound applies to these composite block lengths.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [All conductor cases](../../claims/Yin_C_G0147_v66.md#spectrum) | Two exact formulas, sign, absolute projective bound and totient counts. |
| [Finding](#finding) | [Salem specialization](../../claims/Yin_C_G0147_v66.md#salem) | Every torsion component, the two signed Pisot completions, full cofactor, unique exterior root and degree preservation. |
| [Finding](#finding) | [First small height](../../claims/Yin_C_G0147_v66.md#first) | Arbitrary sublinear fraction, opposite directions, Haar bounds, actual first conductor, exact local thresholds and unrestricted scope. |
| [Finding](#finding) | [All initial conductors](../../claims/Yin_C_G0147_v66.md#prefix) | Composite block, simultaneous signs and logarithmic scale. |
| [Finding](#finding) | [Two-variable torsion bound](../../claims/Yin_C_G0147_v64.md#torsion) | Input order bound before the even or composite specialization. |
| [Finding](#finding) | [Earlier Salem construction](../../claims/Yin_C_G0147_v64.md#salem) | Diagonal identity and reuse of the parent argument with the complete geometric divisor at composite \(p\). |
| [Finding](#finding) | [Fixed Pisot completions](../../claims/Yin_C_G0147_v26.md#seed) | Two signs, bounds \(128,288\), and applicability to the two diagonal parts. |
| [Finding](#finding) | [Multinacci polynomial](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | One exterior root, absence of circle roots and approach to two. |
| [Finding](#finding) | [Single-orbit comparison](../../claims/Yin_C_G0147_v52.md#orbit) | Directional interpretation relative to the bounded true Haar log ratio. |
| [Finding](#finding) | [Earlier dyadic substitution](../../claims/Yin_C_G0147_v53.md#dyadic) | The earlier repeated full square and degree loss. |
| [Finding](#finding) | [Even conductor valuation](../../claims/Yin_C_G0147_v62.md#weight) | Exact equality \(2^j\varphi(q)=d_1\) and the signed valuation distinction. |
| [Finding](#finding) | [Earlier equality family](../../claims/Yin_C_G0147_v62.md#boundary) | Fixed-degree comparison with growing exterior root. |
| [Finding](#finding) | [Small-height criterion](../../claims/Yin_C_G0147_v62.md#depth) | Unrestricted even orders, noncollision and the limits of the examples. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#ked07-u001) | The ordinary Chebyshev asymptotic at modulus one. |
| [Finding](#finding) | [Kronecker's characterization](../literature/Smy08/Yin_U001.md#smy08-u001) | Every monic unit factor outside the cyclotomic class has an exterior root. |
