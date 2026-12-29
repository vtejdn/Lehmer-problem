---
author: Yin
---

# Independent review of the prescribed zero sum with many matrix multipliers

<a id="finding"></a>
## The cost of reaching zero

At 2026-12-29T23:43 UTC I found the full statement and proof of [C987 v20](../../claims/Yin_C_G0987_v20.md#statement) valid at SHA-256 `8E855CE30D744D9A35C3A41CAAA3A86B3B03E8708DDE9CADC726AACA3A658265`.
I reviewed the argument as an isolated agent for Yin with no role in its development.
I formed and reported my initial findings from the fixed text and the relevant mathematical passages of v14, v15, v17 and v2 before consulting assessments or prior findings.
I then checked the input conventions, comparisons and supporting records at the scopes below.

### Matrices and pressure

Every distinct pair belongs to exactly \(r\) of the \(d\) groups, so its fraction of the labels is \(r/d=l(l-1)/(m(m-1))\).
For this pair the \(r\) constrained differences can fill \(V\) and each remaining difference can independently fill a missing basis direction.
For any prescribed choice of one allowed difference in each of \(r\) distinct groups the free columns in those groups also permit a basis of \(V\).
These separate tests make each determinant a nonzero polynomial in the same free coordinates.
Their product therefore admits an integral specialization by successively preserving a nonzero coefficient in the remaining variables.
Any smaller selection extends to \(r\) groups, a point needed in the rank estimate.
Each \(\det(M_u+zI_d)\) is monic in \(z\), so one integer shift preserves all differences and makes all matrices nonsingular.
The shift contributes zero on every first return.

With \(m,l\) fixed, the centered exponential moment bound gives a tail probability at most \(2\exp(-cN/t)\) at each grid point.
The derivative times the grid spacing is below \(1/(2\sqrt t)\), and the logarithm of the number of tests is \(O_d(t)\).
Thus (2) fails with probability at most \(\exp(-c' t^3)\).
Outside the arc of radius \(t/H\) the normalized geometric sum has modulus at most \(1/(2t)\).
On the arc of radius \(1/(tH)\) every cosine is at least \(1-O(t^{-2})\).
Since all frequencies are positive, convexity also gives a lower bound of one for each integral.
Using \(\log H=t+o(1)\), these bounds put its logarithm within \(O(\sqrt t+\log t)\) of \(t(\lambda-1)_+\), uniformly even at \(\lambda=1\).
The product over the \(d\) independent coordinates gives the stated pressure after division of its logarithm by \(dt\).

### The two assignments

The group counts and balanced signs cost \(O_d(\log t)\) in negative log probability, and excluding repeated labels costs \(o(1)\) since \(dt^2/N\to0\).
For each retained signed list the sampled scalar entries are independent, and the first equation has rank \(d\).
The positive and negative sides of the joint equation are independent copies because their counts agree group by group.
Their common support has size at most \(B=(C_{m,l}tH)^{d+r}\), as all matrix entries are fixed before \(t\) varies.
Equality of the two sides gives the prescribed pair of zero sums with probability at least \(B^{-1}\) by Cauchy–Schwarz.

For \(\mathbb E Y^2\) the two assignments use the same scalar entries.
After removing column signs the projection onto the first block has rank \(d\).
Within its kernel the groups varying in the first assignment supply \(\min(r,d-h_1)\) independent second projections.
Within the kernel of both blocks, equal first colors with different second colors supply \(\min(r,d-h_2)\) independent third projections.
The two sets of groups may overlap because the last vectors vanish in both earlier blocks.
Conditionally on the first assignment using \(s\) colors in a group, failure of the last test has probability \(l^{s-t}\le l^{l-t}\), including when the first test also fails.
Combining this conditional estimate with the first failure probability \(l^{1-t}\) and summing over choices of exceptional groups gives
\[
 \mathbb E Y^2\le C'_{m,l}H^{-d-2r}
        \left(\sum_{h=0}^d(Hl^{-t})^h\right)^2 .
\]
Here fixing nonpivot entries leaves at most one solution for the pivots, and each lost rank costs at most \(H\).
The sum stays bounded since \(l\ge3>e\), proving (3).

### Selection and scope

The contribution from \(Y<H^d/(2B)\) is at most \(1/(2B)\) since \(Y=0\) off the first return and \(\Pr(R)\le H^{-d}\).
Cauchy–Schwarz on the remaining event gives probability at least \(\exp(-dt-o(t))\), uniformly over the retained lists.
This bound survives averaging over the original signed lists and subtracting the entire probability of failure of (2) for fixed \(d\).
One deterministic set of columns therefore works for a family of that mass, and the independent unrestricted draws pay exactly \((l/m)^a\) to enter the allowed sets.
The ordered word expansion counts each signing once, so at length \(a\) the likelihood ratio on returns is \(a^a/(a!Z(\mu))=\exp(a+o(a))\).
This yields family mass \(\exp(-o(a))\) and a uniform upper bound \(r/d-\log(l/m)+o(1)\) on \(-a^{-1}\log f_0\).

For each fixed \(0<p<1\), taking \(l/m\to p\) permits \(m>l\ge3\) and \(d\to\infty\).
At each stage one can take \(t\) even and arbitrarily large, with \(\mu=t^{-3}\) and \(d\log(2n)/a=\log(2dt^4)/t\).
No estimate uniform in the matrix entries or in \(m\) is needed before this choice.
At \(p=1/\sqrt2\) the strictly convex rate has minimum \((1+\log 2)/2\).
For any larger fixed \(\gamma\), the entire family eventually satisfies \(f_0\ge e^{-\gamma K}\) and \(K\ge\sigma a\) for every \(0<\sigma\le1\).
For each fixed \(0<\kappa<1/2\) and \(c>0\), eventually \(1/m\le1/2-\kappa\) and the family has probability greater than \(e^{-ca}\).

### Sources and limits

I checked the normalization in v1 by absolute convergence of the character expansion bounded by \(e^{n\mu}\), and the varying matrix and target conventions in v12 and v14.
The pair count in v15 motivates the construction, while v2 supplies a comparison with random integer columns under different geometric constraints.
For each fixed tolerance, v17 gives its atom estimate outside an exponentially small exceptional set.
At \(K=a\) with all occurrences retained and the corresponding \(q\) fixed, \(\sum_i\log(1+q\delta_i)\le q\sum_i\delta_i=o(a)\) under vanishing average translation cost.
Choosing the tolerance small would therefore give a rate arbitrarily close to one.
The new example rules out inferring that rate from small individual masses alone.
I found no missing substantive source or unresolved proof input.
I checked the selected assessments and relevant review bindings for these comparisons without reauditing the earlier theorems.
The strategy and Task references identify the question only.
This review covers neither laws on powers of a single matrix nor completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0987_v20.md#origin) | General matrices, small masses, translation comparison, pair proportions and the limits of the column model. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0987_v20.md#statement) | Every fixed interior \(p\), all sequence requirements, uniform pressure, exact length, family mass, uniform lower bound and strict obstruction for zero. |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_G0987_v20.md#matrices) | Every pair, every selection of differences, simultaneous integer choices and scalar shift. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_G0987_v20.md#columns) | Independent scalar entries, concentration on the full circle and both integral bounds over the full parameter interval. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0987_v20.md#moments) | Costs of balanced distinct lists, collision support, all three ranks, conditional failures including overlap and every bound in (3). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0987_v20.md#selection) | Truncation, averaging, pressure event, unrestricted law, ordered weights, diagonal choice, optimization and limitation to general matrices. |
| [Finding](#finding) | [Ordered expansion](../../claims/Yin_C_G0987_v1.md#statement) | Equation (1), Haar normalization and multiplicities of ordered signed words. |
| [Finding](#finding) | [Earlier model](../../claims/Yin_C_G0987_v2.md#statement) | Finite window, pressure and stronger column conditions for comparison. |
| [Finding](#finding) | [Earlier random columns](../../claims/Yin_C_G0987_v2.md#construction) | Uniform independent choices of interior entries before reflection. |
| [Finding](#finding) | [Matrix convention](../../claims/Yin_C_G0987_v12.md#statement) | Varying finite integral matrix sets, nonsingular differences and strict margin. |
| [Finding](#finding) | [Target test](../../claims/Yin_C_G0987_v14.md#statement) | Pressure, ordered law, prescribed target, length range and exponential threshold in (1). |
| [Finding](#finding) | [Allowed choices](../../claims/Yin_C_G0987_v15.md#statement) | Meaning of the restriction sets, their mass and the distinction between counting outputs and prescribing a target. |
| [Finding](#finding) | [Pair count](../../claims/Yin_C_G0987_v15.md#pairs) | Occurrences admitting a common distinct pair and the comparison with the squared allowed fraction. |
| [Finding](#finding) | [Translation cost](../../claims/Yin_C_G0987_v17.md#statement) | Scope of (2), common direction, fixed tolerance and the vanishing average cost comparison at critical length. |
