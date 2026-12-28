---
author: Yin
---

# Self-review of the reciprocal controls for trace recovery and prime powers

## Finding

At 2026-12-28T04:02 UTC I reviewed [C948 v6](../../claims/Yin_C_G0948_v6.md#statement) for Sheng Yin as the same Codex agent that developed its proof.
The candidate through the end of the implications section, before addition of the decision, had SHA-256 `812B0046BA02C78BA97D52BD530C36C7090D6D6E35057C088E83B4D83AEAEC1F`.
This is a self-review of an intermediate comparison, with no Task verdict.
I found no gap in (1) through (4) or their stated scope.

### Family and archimedean estimate

The input in C147 v179 is exactly the same polynomial with \(n=g\).
I checked the shifted Eisenstein argument, the unique largest conjugate argument giving preservation at each power and the consequent bound on all radii.
The two coprime odd exponents used in the equality argument remain coprime at \(g=2\).
The initial power sums vanish up to \(g-2\) by the displayed logarithmic derivative.
I used [R1436](Yin_R_G1436_v1.md#finding) for the unchanged limiting measure and checked that the uniform \(O((nl)^{-1/2})\) estimate in C147 v179 suffices in its (3) without either sign in its (4).

The degree of a trace is exactly \(g\) because the powers are distinct and inversion has no fixed points.
For each inverse pair the sum of the two squared distances of the argument to \(1,-1\), divided by four times its modulus, is the hyperbolic cosine of the logarithmic radius.
Counting the pair once therefore gives the total logarithmic measure.
For the weaker expression the nonzero summands are supported on the stated small-sine set.
The largest power index in the square is at most \(2q\lfloor h^{2/3}\rfloor=o(g)\).
The off-diagonal terms are bounded in average by \(O(H^2/h^2)\) after normalization by \(H^2\), and the diagonal is \(1/H\).
The square is bounded below there since \(H/h=o(1)\).
This gives \(O(gh^{-5/3})\) for the sum uniformly in \(a\).
For the trace return, a denominator of degree at most \(h-1\) gives a nonzero leading term at degree at least \(h\) in the cross difference, while \(2h-1<g\).

### Common factors and the exceptional prime

Substitution of \(X=Z^q\) multiplies \(P\) by a Laurent unit in the quadratic relation.
The determinant is a norm even when the quadratic splits, and a nonzero determinant makes the quotient finite over the ground field.
I checked the triangular cokernel argument and both Laurent endpoints.
The lower endpoint is at least \(-h|s|\) and the upper at most \(2(l+\epsilon)+h|s|\).
The simple zeros of the discriminant persist in characteristic at least five since \(h\) is a power of two.
The recurrence for \(U_{|s|-1}\) is monic even when the characteristic divides \(s\).
In characteristic three the two opposite shifts cannot both cancel.
If one cancels then the width of \(B\) plus the absolute shift is at most \(l+\epsilon\), so the remaining expression has width at most \(2(l+\epsilon)\).
In each component \(Z^{g\pm1}=-1\), hence a signed power of \(Z^q\) is \(Z\) in the whole quotient.
The argument therefore counts repeated factors and is unaffected by intersection of the two components at \(Z=-1\).

### The integral basis changes

In each interval of \(K+1\) columns, the successive new low and high endpoints give a triangular integral transformation with unit diagonal after the same reordering of the input.
For \(K=0\) the second list is empty, while odd \(K\) gives equal lengths.
Reversing the sign of the offset by shifting the second row index does not change the maximum \(t\), attained in the unshifted first row.
For \(2l+3<g\), \(2M\le l/h<q/2\), so each interval of divided exponents has span less than \(q\), including across the cyclic boundary.
Within an interval inversion of a Laurent polynomial identity separates the two rows in characteristic two since \(Z^s+Z^{-s}\) is nonzero.
Modulo two independence of the divided family lifts to the exact coefficient divisibility assertion by cancellation in the free integral group.
An undivided column of maximal exponent realizes the bound for a positive power, and exponent zero leaves only the unit modulus.
For the partial gcd the initial orders lie in two distinct classes modulo \(q\), so the extremizing second row survives before truncation even if it is zero modulo \(\bar P\).

For (2) I checked the longer interval separately.
There are exactly \(2L\) entries per residue in each original row, giving both center parities for each \(t<L\).
Replacing \(Z^{qb}\) by \(v^{qb}\) is triangular in the block index.
The lowest block is visible modulo \(v^q\) since \(d=2hq\).
The two families of even and odd initial orders give a basis over \(\mathbb F_2\), with \(T^{q/2}=0\) in this quotient.
Before truncation the order of the coefficient of \(v\) in \(Z^j\) is \(b_j-1\) in \(T\), by the quotient identity.
Its product with any nonzero polynomial of degree less than \(L\) survives since \(L-1+b_j-1=q/2-1\).
This also handles \(q=2\) and \(j=q/2\).
A dependence at length \(g\) gives a genuine rational witness because the degree of \(x\) is \(2g\).
The counts by valuation sum to \(q-1\) and their weighted sum to \((q/2)\log_2 q\).

Finally a nontrivial full modulus forces \(l\ge d/q\) in the asserted range.
Thus the little-oh estimate holds even on sequences alternating between trivial and nontrivial moduli.
For fixed \(\delta>1/2\), (3) rules out every odd prime uniformly when \(l=o(d)\).
The example does not have bounded total radial cost at the growing power and eventually loses to the quadratic comparison in the definition of a strict record.
It excludes a deduction from the weaker data only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | self-reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C948 v6 comparison](../../claims/Yin_C_G0948_v6.md#statement) | All quantifiers, (1) through (4), the mean and the two asymptotic tests. |
| [Finding](#finding) | [Traces](../../claims/Yin_C_G0948_v6.md#traces) | Elliptic distance, the finite square estimate and exact rational trace degree. |
| [Finding](#finding) | [Quadratic norm](../../claims/Yin_C_G0948_v6.md#norm) | Laurent quotient dimensions, nonsquare case and the split prime with multiplicity. |
| [Finding](#finding) | [Divided rows](../../claims/Yin_C_G0948_v6.md#dyadic) | The partial gcd, unimodular changes, separated intervals and exact exponent at two. |
| [Finding](#finding) | [Mean degree](../../claims/Yin_C_G0948_v6.md#full) | Full blocks, truncated basis and the limits for degrees and moduli. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0948_v6.md#limits) | The distinction between weaker confinement and a shrinking record. |
| [Finding](#finding) | [C147 v179](../../claims/Yin_C_G0147_v179.md#concentration) | Exact family and limiting logarithmic normalization. |
| [Finding](#finding) | [Family](../../claims/Yin_C_G0147_v179.md#family) | Irreducibility, degree preservation and logarithmic radii. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0147_v179.md#windows) | Only the initial vanishing interval. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0147_v179.md#measure) | Only the limit from the summable estimate in (3). |
| [Finding](#finding) | [R1436](Yin_R_G1436_v1.md#finding) | Inherited coverage of the original limiting measure, with no new independent verdict. |
| [Finding](#finding) | [C948 v5](../../claims/Yin_C_G0948_v5.md#statement) | Convention for local prime power tests, used for comparison. |
| [Finding](#finding) | [C345 v1017](../../claims/Yin_C_G0345_v1017.md#statement) | Ordinary degrees, used for comparison. |
