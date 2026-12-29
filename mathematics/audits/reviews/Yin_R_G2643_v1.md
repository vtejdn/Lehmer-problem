---
author: Yin
---

# Independent review of logarithmic sums over a relative orbit

<a id="finding"></a>
## Both product estimates

At 2026-12-29T11:03 UTC an agent outside proof development reviewed the [entire submission](../../claims/Yin_C_G0975_v1.md#statement) for Sheng Yin before its first assessment.
The SHA-256 digest of the submitted file was 5D3F7A607C9454BF6C787C90D33CF5E7B8CC33B2AF8C62BEBAEC4356B85603AD.
I formed and reported my initial findings from the fixed proof and the relevant mathematical passages before consulting source audits, assessments or earlier reviews of the inputs.
I received no development discussion, drafts or author defenses.
I find (1) and (8) proved with the stated constants and asymptotic consequences for arbitrary number fields, every nonzero algebraic element of relative degree \(N\ge2\) and independent targets at all places.
The review concerns these estimates alone and establishes no relation among rotated polynomials or completion of a Task.

### Local degrees and deletion

Separability gives a nonzero discriminant and at most one zero distance for any target, so \(d_{k+1}>0\) for every \(1\le k<N\), including ties among positive distances.
In the ordered product each root norm occurs \(2(N-1)\) times.
For \(F=K(\alpha)\) the multiplier \(w_v[F_u:K_v]\) equals \(N[F_u:\mathbb Q_{v_0}]/[F:\mathbb Q]\), also for a complex completion above a real one.
Thus the product formula gives (2) even with denominators, and only finitely many finite places can contribute because the discriminant and all the roots have absolute value one everywhere else.
Normalizing a lift by a coordinate of maximal absolute value works over every allowed valued extension.
The determinant identity then bounds each cross distance for \(i\le k<j\) by \(d_j\), giving \(2k\) copies of the retained sum after counting both orders.
The other terms of \(D_v\) are nonnegative at finite places.
At infinity the squared Vandermonde bound gives \(D_v\ge-N\log N\).
Complex conjugation preserves the supremum, and the total archimedean weight is one.
Taking the positive part after summing at each place preserves upper bounds by nonnegative quantities.
Deleting up to \(b\) additional terms costs at most \(b\log 2\) globally, since only positive logarithms can increase the negative sum on removal.

### Projective energy and the signs of the two bounds

The mean potential of unit circle measure \(m\) for the normalized kernel vanishes at every projective point, including infinity.
For the linear polynomial in the circle variable, a zero at the center gives the mean directly and a boundary zero has an integrable logarithm.
One can choose a chart omitting a point outside the finite union of circles, including the circle for \(m\).
In this chart each measure has bounded density on a compact Euclidean circle.
The positive part of the logarithm of the distance is bounded on their union.
For any fixed point the mean log distance against uniform probability on a circle of radius \(s>0\) is at least \(\log s\).
This bounds the integral of the negative part uniformly in the point on the union, proving absolute integrability for bounded densities even on coincident circles.
Subtracting the mass times \(m\) preserves the energy, after which all single-variable terms and the constant from the chart change vanish in the double integral.
The remaining planar energy is nonnegative by the zero-mass Dirichlet identity.

For \(r=d_{k+1}\le1\), interchanging coordinates preserves the determinant modulus and the norm and allows \(|t|\le1\).
Each \(M_i\) is positive even when the target equals a conjugate, since \(x_i=ty_i\) forces \(y_i\ne0\).
The first \(k\) maxima are at most \(r\), and each remaining maximum equals \(d_i\).
With one coordinate of modulus one fixed, the diagonal determinant has mean logarithm \(\log s_i\), and successive circle means bound the off-diagonal mean logarithms below by their center values.
The choice \(s_i=M_i/(2N)\) therefore contributes \(N\log(2N)+Q\) to the diagonal negative logarithms and gives \(G_\mu\le1\).
Varying either coordinate increases the maximum in the mixed logarithm by at most \(s_i\), costing at most \(1/2\) over all \(N\) circles.
In \(E(\mu-k\sigma)\) the norm terms combine to \(2(N-k)(G_\mu-kG_\sigma)\le2(N-k)\), and the mixed error costs \(k\).
The substitution \(Q\ge R+kL\) leaves \(k(k-1)L\) on the left, so the estimate remains valid at \(k=1\) without a lower bound on \(r\).
The local majorant is positive by the Vandermonde bound and hence covers both \(r>1\) and negative retained sums.
At finite places (3) also holds with the weaker factor \(2k-1\), giving (1) after summation.

For (8) the common radius \(1/N\) gives the diagonal cost \(N\log N\).
With nonzero product, averaging both variables now bounds the mixed energy above by \(-\sum_i\log d_i+1+Nr\).
Expanding \(E(\mu+a\sigma)\) and dividing by \(2a\) gives the additional terms \(a\log(1/r)/2+ar\) for all \(a>0\) and \(0<r\le1\).
This positive majorant covers a zero product as well.
The finite places contribute zero to the full positive logarithm and have nonnegative discriminant energy, so (2) bounds the archimedean sum as used in (8).

The numerator of (1) is at most \(3N^2H\), yielding the first ceiling bound and the stated \(o(N)\) criterion.
For \(H\to0\), write \(B=\log(2/H)\).
Then \(N\to\infty\) and \(B\le\log(2N)\), so \(a=N\sqrt{H/B}\ge\sqrt N\) and \(k=\lceil a\rceil\sim a=o(N)\).
With \(r=\sqrt H\), the two main terms of (8) divided by \(N\) are \(O(NH/a)\) and \(O(aB/N)\), both \(O(\sqrt{HB})\), and the remaining terms fit that bound.
The same estimate holds for (1) divided by \(N\) and for \(k\log(2N/k)/N\) since \(\log(2N/k)=O(B)\).
The last assertion budgets an additional error and gives no bound on an individual deleted logarithm.

### Sources and scope

I verified the height and Jensen conventions against the source units below and accepted their recorded scope without repeating the original source proofs.
I checked the complex coefficient hypothesis, normalized determinant (3) and Theorem 1 on printed pages 257–258 and 261 of [Mahler's 1964 paper in the 2019 reprint](../../literature/pdf/Mah64--reprint.pdf#page=6).
For a monic polynomial the theorem gives the same bound as the local row calculation.
The [relative discriminant review](Yin_R_G0562_v1298.md#finding) and [circle smoothing review](Yin_R_G0562_v194.md#moving-block-allocations) cover the earlier integral settings.
I checked the extension to general relative orbits and varying projective radii directly above.
The [disk review](Yin_R_G0562_v172.md#finding) covers the sign of the zero-mass energy used here.
I found no missing source input for these uses and did not recheck unrelated conclusions of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Both estimates](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Both estimates](#finding) | [Statement](../../claims/Yin_C_G0975_v1.md#statement) | All fields, relative degrees, targets, deletion counts, positive parts, further deletions and limits in (1). |
| [Both estimates](#finding) | [Discriminant and finite places](../../claims/Yin_C_G0975_v1.md#discriminant) | Ordered pairs, weights, denominators, finite support, Vandermonde bound and arbitrary valued extensions in (2)–(3). |
| [Both estimates](#finding) | [Projective energy](../../claims/Yin_C_G0975_v1.md#energy) | Circle integrability, change of chart, zero-mass reduction, variable radii, mixed term, (4)–(7) and summation. |
| [Both estimates](#finding) | [Full product](../../claims/Yin_C_G0975_v1.md#upper) | Every positive parameter and allowed radius, zero products, (8), simultaneous asymptotics and the deletion error budget. |
| [Both estimates](#finding) | [Absolute height](../literature/BGH21/Yin_U001.md#normalization) | Local degree weights and absolute values for any field containing the element. |
| [Both estimates](#finding) | [Relative discriminant](../../claims/Yin_C_G0901_v208.md#cost) | Comparison with the integral calculation of ordered pairs and relative multiplicities. |
| [Both estimates](#finding) | [Mahler reprint](../literature/Mah64/readme.md) | Theorem 1 for complex polynomials of degree at least two and its normalized Vandermonde estimate. |
| [Both estimates](#finding) | [Earlier smoothing](../../claims/Yin_C_G0345_v194.md#test) | Comparison of diagonal and off-diagonal circle means with the common-radius argument. |
| [Both estimates](#finding) | [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including boundary zeros, with the center-zero case evaluated separately. |
| [Both estimates](#finding) | [Signed energy](../../claims/Yin_C_G0345_v172.md#disk) | Nonnegativity for compactly supported real signed measures of zero mass and finite logarithmic energy. |
