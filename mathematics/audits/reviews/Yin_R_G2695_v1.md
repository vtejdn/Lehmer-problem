---
author: Yin
---

# Joint height, disk degree and conjugates of the circle factor

<a id="finding"></a>
## Independent review of the disk factor and its reversal

At 2026-12-29T15:54 UTC I found all four sections of [C980 v14](../../claims/Yin_C_G0980_v14.md#height) mathematically supported, including (1)–(6) and the two examples.
The file before assessment had SHA-256 B400FC7DB3E4B6E194FA6AF5BC176C0CBB5E9030196B30DECD1CE8DF3DE8AF91.
I worked for Sheng Yin in a separate context and took no part in developing the argument.
I formed and reported my first findings from the fixed text and the relevant mathematical passages before checking the input decisions, earlier findings and source inspection records.
I received no separate development discussion or author defense.
This review covers the intermediate claim only.

### Height and inverse pairs

Reciprocity pairs exterior and interior roots with equal multiplicity, so the two factors have disjoint zero sets and \(G(0)=1\) fixes its normalization.
Every root is a unit since the endpoints of \(P\) are one.
Thus the leading coefficient \(g\) is a unit and the pair has coefficient maximum one at every finite place.
At each embedding the two log moduli are interchanged by \(z\mapsto z^{-1}\) on the circle, even when the coefficients cease to be real.
Their singularities are integrable, and twice their maximum is their sum plus the absolute difference.
For each factor \(1-\tau(\alpha)z\) the mean is \(\log^+|\tau(\alpha)|\), giving the submultiset bound and, by uniformity of each root's orbit in the irreducible case, \(A=k\mu/d\).
Since \(k>0\), the reduced quotient has a zero in \(\mathbb C^\times\), so the lower bound \(2T\ge\log\varphi\) gives (2).
Complex conjugation preserves the original exterior multiset, explaining the vanishing at that embedding.

For irreducible \(P\), two distinct roots have equal \(j\)-th powers for some \(j\ge1\) exactly when their quotient is torsion.
Excluding such a pair ensures that each positive power of a root retains degree \(d\).
Under the exclusion in the claim the block bound gives \(b\gg_M d/(\log(3d))^{212}\), sufficient for the size test with \(N=N(H)\) fixed independently of \(P\).
The monic divisors \(G/g,D\) have maximum degree \(k\) and relative multiplier \(g\), giving exactly the original pair.
The required width inequality \(2Nk\mu/d\le1/(16N^2)\) includes equality.
Each simple interior root and its exterior inverse give one common label, and no two interior roots have the same label.
Thus the union has size \(k\), giving (3).
In the separate rigidity estimate the improvement in (2) is \(2\delta\) for \(h(x)<\tfrac12\log\varphi\).
Its proof uses the power condition and the strict height test independently of block size.

Along a shrinking sequence under these hypotheses with bounded joint height, \(k\mu/d\le\mu/2\) eventually meets the test, and any degrees below the required threshold already bound \(k\).
Conversely \(|1-az|\le2\max(1,|a|)\) on the circle gives \(T\le k\log2+\mu\) with multiplicities and without irreducibility.
Shrinking strict records eventually satisfy the hypotheses by reciprocity and the norm descent, which excludes a lower degree even at equal measure.
For \(k=1\) the quotient is the reciprocal of \(R_1\) in C904 v287 with \(x\) the exterior root.
Exchanging the entries preserves the height, and the torsion scalar one attains the minimum in (13) there.
That limit is conditional on growing degree and bounded measure in the specified class.

### The family of fixed positive measure

The nonidentity automorphism sends \(b\) to \(1/b\) and exchanges \(G\) and \(R_kG/b^2\), so their product has integer coefficients, both endpoints one and the required reversal symmetry.
On \(|z|\ge1\) all terms of \(G\) below degree \(k\) together have modulus at most \((1+4b)|z|^k<b^2|z|^k\).
Thus the exterior roots have product of modulus \(b^2\), and replacing \(b\) by \(1/b\) decreases both coefficient sums in absolute value.
This gives (4) uniformly in \(n\ge2\).

The residue ring in the basis \(1,\omega\) is a field at two because \(X^2+X+1\) has no root in \(\mathbb F_2\).
Scaling to minimum coordinate valuation zero gives a nonzero residue, so products have additive valuations.
The same reduction for polynomials gives additive minimum coefficient valuations.
After making the translate monic, any two monic factors have minimum valuations at most zero summing to zero, hence both are integral at two.
The congruence \(b=5+8\omega\equiv1\bmod4\) and \(k=2^n\) give reduction \(z^k\) and constant term of valuation one.
Two positive-degree factors would both have zero constant term on reduction, a contradiction.
The disjoint irreducible factors over \(K\) are exchanged after monic normalization, proving irreducibility of \(P\) over \(\mathbb Q\).

At a root the two linear factors cannot vanish together.
When \(r=1/b\) the ratio is \(b^{-2}\), unequal to \(b^{-2k+2}\) since \(k\ge4\).
Otherwise the derivative numerator \(12b^3r(1-b^2r^2)\) is nonzero, giving injectivity of the fractional linear expression in \(\cos t\).
At \(z=-1/(2b)\) the value \(z^{k-1}(2b+b^2z)\) is negative, so a real root exists between that point and zero.
Its cosine is \(-1\), which determines it uniquely on its circle, and all roots of the other factor are exterior.
Transitivity would send any distinct pair with torsion quotient to two distinct roots of this modulus.
The family therefore meets the power hypothesis while \(k\mu/d=\log b\) stays fixed.

### The finite contribution and a second embedding

For \(P^2\) the normalized disk factor is \(G^2\) with leading coefficient \(g^2>1\) and reversal \(D^2\).
The stable transform has constant term one and degree below \(2k\) by cancellation.
Adding its padded reversal cancels \(1-g^2\) from the denominator, giving (5).
The quotient \(R_{2k}B/B\) is analytic through the circle, vanishes at zero and has boundary modulus one, so its modulus is strictly below one in the disk.
Thus \(F\) has no interior zero and reciprocity excludes exterior zeros.

At every finite place \(v\), monicity of \(F\) and integrality of \(G^2+D^2\) give \(0\le\log\|F\|_v\le-\log|1+g^2|_v\).
The weighted sum of the upper bounds is \(L_1(-g^2)\) because \(-g^2\) is a unit.
It has infinite order at the original embedding, and \(\log^+|\tau g|\le\mu\) gives \(h(-g^2)\le2\mu\).
The estimate for \(L_1\) therefore tends to zero without any degree restriction.

For the quartic the trace discriminant \(u_+^2-4\) has a negative conjugate, so adjoining \(\alpha\) doubles the quadratic trace degree.
The coefficient \(-4/u_+\) is integral since \(u_+u_-=-1\).
Its conjugate has modulus \(4(1+\sqrt2)\), forcing at least one root of modulus at least \(2(1+\sqrt2)\).
This is a bound for multiplicative measure at that embedding.

In (6) each exterior root is real by uniqueness, is nontorsion and has height \(\mu/d\).
This gives strictness in dimension one, including for negative exterior roots.
The splitting field average counts each conjugate equally.
The open set \(|w+w^{-1}|<1\) cuts out \(|\cos t|<1/2\) on the circle, of total length \(2\pi/3\).
Its limiting lower mass is at least \(1/3\) by weak convergence tested from below.
No conjugate is \(\pm i\), and on this set the middle coefficient has modulus greater than four, forcing a root of modulus greater than two.
All other logarithmic measures are nonnegative by monicity.
This proves (6) without integrating a singular test against the limiting measure.
The existence of a shrinking sequence with one disk root and the unrestricted gap remain unresolved.

### Evidence and limits

I checked the selected decisions and the relevant scopes of [R2683](Yin_R_G2683_v1.md#finding), [R2218](Yin_R_G2218_v1.md#finding), [R2219](Yin_R_G2219_v1.md#finding), [R2221](Yin_R_G2221_v1.md#finding), [R2225](Yin_R_G2225_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R2644](Yin_R_G2644_v1.md#finding) and [R562 v870](Yin_R_G0562_v870.md#finding).
The mathematical bodies through the final prose newline of C980 v2, C904 v282, v284 and v287, C933 v35 and C975 v2 match their cited review digests.
I checked the \(t=1\) use of C345 v730 against its auxiliary polynomial proof and the selected finding.
I used existing coverage for the underlying results, including the block theorem, sparse presentation and uniform separation, without repeating the full earlier proof chains.

The recorded source evidence suffices for the stated uses.
I used Den09 for total logarithmic measure, with the separate degree division for absolute height, and Hay59 (1.2) for the boundary convention.
Conrad's monic criterion over \(\mathbb Q\) identifies the Eisenstein argument by name.
The valuation argument over \(K\) is proved locally.
I accepted Bilu's published Theorem 1.1 at the recorded statement and topology.
I did not reopen the external originals or recheck their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0980_v14.md#height) | All hypotheses, multiplicities, (1)–(2), transitive average and the original embedding. |
| [Finding](#finding) | [Disk count](../../claims/Yin_C_G0980_v14.md#count) | Full implication (3), threshold dependence, strict improvement, both boundedness implications and inverse-pair comparison. |
| [Finding](#finding) | [Quadratic field family](../../claims/Yin_C_G0980_v14.md#family) | Every indicated power of two, (4), irreducibility and exclusion of all torsion quotients. |
| [Finding](#finding) | [Circle factor](../../claims/Yin_C_G0980_v14.md#embedding) | Formula (5), stability, coefficient cost, quartic and conditional lower limit (6). |
| [Finding](#finding) | [Disk normalization](../../claims/Yin_C_G0980_v2.md#equality) | Interior roots, multiplicities, leading coefficient and reversal. |
| [Finding](#finding) | [Stable transform](../../claims/Yin_C_G0980_v2.md#bound) | Formula (2) for the square of the disk factor and padded reversal. |
| [Finding](#finding) | [Absolute minimum](../../claims/Yin_C_G0904_v282.md#statement) | Reduced pair, all embeddings, finite normalization, scalar exclusions and absolute lower bound. |
| [Finding](#finding) | [Presentation size](../../claims/Yin_C_G0904_v284.md#statement) | Explicit integer in (3) depending only on the joint height bound. |
| [Finding](#finding) | [Orbit assumptions](../../claims/Yin_C_G0904_v287.md#statement) | Degree of powers, units, labels, uniform block growth and height convention. |
| [Finding](#finding) | [Disjoint factors](../../claims/Yin_C_G0904_v287.md#pairing) | Hypotheses, scalar, width, block threshold and union count in (8). |
| [Finding](#finding) | [Strict height test](../../claims/Yin_C_G0904_v287.md#rigidity) | Positive total degree and the absolute improvement in (11). |
| [Finding](#finding) | [Single pair](../../claims/Yin_C_G0904_v287.md#inverse) | Normalization, minimizing scalar and conditional comparison with (13). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Reciprocity, irreducibility and preservation of degree under every positive power. |
| [Finding](#finding) | [Absolute polynomial height](../../claims/Yin_C_G0975_v2.md#height) | Finite coefficient maximum and local degree weights in (2). |
| [Finding](#finding) | [Cyclotomic bound](../../claims/Yin_C_G0345_v730.md#statement) | Infinite order, normalized weights and the small-height consequence of (1). |
| [Finding](#finding) | [Auxiliary polynomial](../../claims/Yin_C_G0345_v730.md#auxiliary) | Nonnegative deficits and full weight of the order-one term. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and total measure with circle roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and integrable boundary logarithms. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict reciprocity threshold used for shrinking records. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pages 3–4 as attribution for the monic rational argument only. |
| [Finding](#finding) | [Bilu](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Published pages 465–467, strictness, orbit probabilities and weak convergence in dimension one. |
