---
author: Yin
---

# Review of discriminant descent through actual powers

<a id="finding"></a>
## The original discriminant controls every powered unit minimum

At 2026-12-11T11:01 UTC an agent for Yin independently reviewed all four sections of the candidate G0219 v2.
The reviewer received the candidate and the questions to check, took no part in developing the proof, and received no proof-development discussion, author explanation or earlier verdict on the candidate.
The comparison for algebraic integers, its equality classification for units, the two Mahler bounds and the squarefree padding example all hold in their stated ranges.

Write \(F_\beta(X)=\prod_{y\in A_\beta}(X-y)\) and \(G_\beta(X)=(X^k-\beta)/F_\beta(X)\).
The roots of \(P\) are distinct by separability, and transitivity gives every fiber the same cardinality \(h=d/n\).
For \(x\in A_{\beta'}\) with \(\beta'\ne\beta\), one has \(F_\beta(x)G_\beta(x)=\beta'-\beta\).
The complementary roots defining \(G_\beta\) are algebraic integers, and \(G_\beta(x)\ne0\).
Galois permutes the factors of \(I=\prod_{\beta'\ne\beta}\prod_{x\in A_{\beta'}}G_\beta(x)\), so \(I\) is a nonzero rational integer.
Multiplication over ordered distinct blocks gives exactly \(\Delta_Q^h/|I|\) for their absolute contribution to \(\Delta_P\), with one factor \(F_\beta(x)\) accounting for all second lifts.
Within a block each ordered difference supplies one radial factor of \(|a_\beta|\), giving \(|a_\beta|^{h(h-1)}|V(E_\beta)|^2\).
Across blocks these radial factors give \(|N_{\mathbb Q(\alpha)/\mathbb Q}(\alpha)|^{h-1}\).
The \(n\) squared Hadamard estimates then give \(\Delta_P\le |N(\alpha)|^{h-1}h^d\Delta_Q^h\), and taking \(d\)-th roots gives precisely the negative exponent in (3).
The ordered products also cover \(n=1\), \(h=1\) and \(k=1\).

For a unit, equality requires equality in every squared Hadamard estimate and \(|I|=1\).
In a maximizing block row orthogonality gives \(1+t+\cdots+t^{h-1}=0\) for each nonidentity ratio of nodes.
The \(h\) nodes therefore fill a coset of the \(h\)-th roots of unity, which forces \(h\mid k\) also when \(h=1\).
Products over the full blocks give \(P(X)=H(X^h)\) with integral coefficients in \(H\), and the \(h\)-th powers are distinct across blocks.
Conversely such a composition has full blocks for the \(h\)-th power map, followed by a degree-preserving power since \(\alpha^k\) already has degree \(d/h\).
At the first step all complementary polynomials are one.
At the second step the inclusion of the two monogenic orders in their common field multiplies the discriminant by the square of the index.
Consequently equality holds exactly when this index is one, including the equal-degree case.

For a prime \(p\) and \(h>1\), the ratio map on all ordered pairs of distinct roots in a common fiber is Galois equivariant.
Transitivity on the \(p-1\) possible ratios makes it surjective with equal multiplicities.
Counting the \(d(h-1)\) ordered pairs and using \(\Phi_p(1)=p\) gives the within-block contribution \(p^{d(h-1)/(p-1)}\) for a unit.
Together with the cross-block product this gives the positive exponent of \(|I|\) in (4), and the empty within-block product agrees at \(h=1\).
Concavity yields \(\log h\ge(h-1)\log p/(p-1)\).
The full step \(h=p\) has coefficient one and \(I=1\), and \(h\log M(x^p)=p\log M(x)\) follows directly from the common fiber cardinality.
Full steps consequently terminate in finite degree without changing either \(\mu\) or \(D\).

I checked the affine proof of the two-layer result for the actual powers.
If its second index is \(p\), a lifted nonzero translation modulo \(p\) has \(p\)-th iterate a translation by a nonzero multiple of \(p\) modulo \(p^2\), using oddness, so the first index is \(p\).
If both indices lie between \(2\) and \(p-1\), the invertible orbit cardinality gives a fixed barycenter modulo \(p^2\).
The translated orbit contains a unit because its image has more than one point, and the multiplier subgroup has order prime to \(p\), hence injects modulo \(p\).
The first index would therefore be one.
After the last full step the resulting unit or its next actual power thus preserves degree at \(p\), and its degree is at least two since a rational unit is torsion.
In the finite-prime estimate I checked that disjointness of the two root sets follows from nontorsion, the Frobenius congruence makes the resultant divisible by \(p^d\), and the nonzero symmetric product of divided differences makes the powered discriminant at least the original one at equal degree.
Hadamard on the combined \(2d\) roots gives the stated coefficient \(2-1/d\) before weakening to \(2\).
At a partial step the inverse measure factor is \(h/p\), while (4) bounds the new parameter by \(D_P/(h p^{-(h-1)/(p-1)})\).
These are the two separate factors of \(h\) in the second case of (5).
The cited earlier integer-moment argument bounds a powered parameter by \(e^\mu V\), while the inspected source reduction uses a root-of-unity twist at partial degree loss.
These comparisons agree with the cited passages.

For \(B\ge1\), Bertrand's theorem at \(\lfloor4B\rfloor\ge4\) gives \(4B<p<8B\), including integral \(4B\).
In both branches of (5) the logarithm exceeds \(\log2\), and \(h\ge2\) in the partial branch gives (1).
Hence \(D\to\infty\) on every shrinking sequence.
The ordinary prime number theorem gives a prime \(p\sim 2(1+\eta)D\) above the target for fixed \(\eta>0\), since every interval \((t,(1+\delta)t)\) with fixed \(\delta>0\) contains primes for sufficiently large \(t\).
In the degree-preserving branch \(\mu D^2\) grows at least linearly in \(D\), and in the partial branch it diverges along \(h\to\infty\) by the positive limiting lower bound \(\log(1+\eta)\) for the logarithm.
At fixed \(h\ge2\), \(p^{-(h-1)/(p-1)}\to1\) and \(D^2/[2p(p+1)]\to1/[8(1+\eta)^2]\).
Minimizing the resulting lower bound at \(h=2\) and then letting \(\eta\downarrow0\) gives \(\log2/4\).
Nonunits have \(M(P)\ge|P(0)|\ge2\).
The prime-distribution inputs were used at their recorded theorem-statement scopes.

Finally \(P\) is squarefree and has no root in common with any \(X^k-1\).
On the compact torus of its circle roots a convergent sequence of power tuples can be thinned so that successive index gaps tend to infinity.
The quotient of consecutive tuples tends to the identity, giving \(z^k\to z\) simultaneously for the gaps plus one, with \(|1-z|>0\) for each circle root.
If the torus has no coordinates, every sequence of increasing \(k\) suffices.
The interior factors then give \(o(1)\) in the log resultant, the circle factors give \(O(1)\), and the exterior factors give \(k\mu+o(1)\) in total.
The discriminant of \(X^k-1\) has absolute value \(k^k\), with squared resultant in the product discriminant.
In the logarithm of the normalized discriminant, \(\log(k+d)-k\log k/(k+d)\to0\), leaving the limit \(-2\mu\).
Thus the squarefree reducible examples have the asserted unchanged measure and eventually have parameter below one.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Bound on the original orbit](../../claims/Yin_C_G0219_v2.md#gap) | Effective and asymptotic bounds, minimal-polynomial convention, and the extension to nonunits. |
| [Finding](#finding) | [Power-basis discriminants](../../claims/Yin_C_G0219_v2.md#fibres) | Cardinalities, integral complementary product, every power in the discriminant formula, nonunit norm, both directions of unit equality and the order index. |
| [Finding](#finding) | [Prime fibers and constants](../../claims/Yin_C_G0219_v2.md#partial) | Ratio multiplicities, full and partial steps, normalized discriminant and measure factors, explicit prime endpoints and every limiting branch. |
| [Finding](#finding) | [Cyclotomic padding](../../claims/Yin_C_G0219_v2.md#padding) | Squarefreeness, simultaneous return for the circle roots, degree and resultant limit, and the implication for reducible inputs. |
| [Finding](#finding) | [Finite-prime determinant](../../claims/Yin_C_G0219_v1.md#finite-prime-discriminant-gap) | Nonzero integral nontorsion input of degree at least two, degree preservation, resultant and discriminant factors, and the single-prime constant. |
| [Finding](#finding) | [Successive actual powers](../../claims/Yin_C_G0904_v205.md#layers) | Both cases of the affine argument over the ring modulo the square of an odd prime, applied after the last complete degree drop. |
| [Finding](#finding) | [Bertrand interval](../literature/Erd32/Yin_U001.md#erd32-u001) | Strict endpoints for the integer argument at least four. |
| [Finding](#finding) | [Prime counts](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one and logarithmic error exponent two give the ordinary prime number theorem, sufficient for a prime asymptotic to each prescribed growing target from above. |
| [Finding](#finding) | [Integer-moment transport](../../claims/Yin_C_G0904_v205.md#transport) | Historical comparison with the estimate using the sum of absolute weights at the original nodes. |
| [Finding](#finding) | [The source reduction](../literature/Mat96/Yin_U001.md#reductions) | Historical comparison with the twist used at a partial drop in the inspected source passage. |
