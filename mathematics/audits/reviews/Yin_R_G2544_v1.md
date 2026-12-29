---
author: Yin
---

# Independent review of simultaneous preservation of orders and measures

<a id="finding"></a>
## Finding on C147 v303

At 2026-12-29T01:28 UTC I found the full argument of [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) valid at SHA-256 `E3063E77B6348EECADCF3F92B756A5DC2F22CEEEB89684E20A2CDCFE401A08DC`.
I was an isolated Codex reviewer for Sheng Yin with no role in developing the proof.
I formed and reported my initial findings from the unassessed text and the necessary mathematical inputs before consulting prior findings, decisions, source records or the question in S49.
I then checked the relevant bindings and confirmed that the mathematical texts of C963 v5, C147 v301 and C147 v302 agree with the revisions independently reviewed in R2540, R2542 and R2543 respectively.

### One vector for every row

The union of the zero sets in the punctured line is finite, and Galois conjugation preserves each order and the exclusion of roots of unity.
Thus each nonempty class determines a product of distinct primitive minimal polynomials with positive leading coefficients.
Dividing out a gcd \(d\) of the exponents relates the two classes by taking all the preimages under \(t\mapsto t^d\).
These preimages are simple over nonzero points and preserve nontorsion in both directions.
The pullback preserves content and the circle integral, including for nonmonic polynomials.

The cube argument of v301 uses only the primitive vector, so it works even when no row has a nontorsion zero.
Its nonzero residual gives \(g>L\), while \(\|u\|_\infty\le N/g+\|v\|_\infty\le2N\) gives the stated \(X\)-degree.
For either coprime pair \((h,c)\), (3) gives \(h>10M\).
If \((hu+cv)\cdot b=0\) in the doubled box, then \(h\) divides \(v\cdot b\) and \(|v\cdot b|\le M\), so both scalar products vanish.
This proves the equivalence in (1), including every cancellation in every row.
The nearest odd integer works because \(p\) is a power of two.
The identity \(w_*=(p/g)w+(a'-ap/g)v\) gives the halving bound with positive last coordinate.

### Why pairwise tests suffice

For one row or two multiplied rows the shifted weight span \(D\) is at most \(4nRN\) for either pair, and \(\log\ell(f)\le2H\).
The minimal polynomial of a nontorsion zero divides the specialization to its actual order \(k\) by conjugacy and integral divisibility.
Thus \(k\le D\) and \(k\,m(P)\le2H\).
Corollary 2 gives \(m(P)\gg x^{-3}\) for degrees at least two, and the rational case gives \(m(P)\ge\log 2\).

At order one, or for a polynomial in \(X\) alone, the asserted unique factor follows from additivity of orders and unramified powering.
Otherwise a failure of uniqueness or simple contact forces all rational factors through the point to have exponents at most \(b=k-1\).
The same holds at every conjugate since the factors have rational coefficients.
In a variable on which a prospective shared or repeated complex factor depends, the rational Bézout identity for distinct factors or for a factor and its derivative excludes that possibility after scalar extension.
Thus the complex multiplicity hypothesis of C963 v5 holds for this single minimal polynomial with \(k-b=1\).
Its projection retains repeated powered conjugates, including their contribution to the leading coefficient after primitive normalization.
With \(1\le\deg_Y f\le2M\), the logarithm in that estimate is \(O(H+kx)\).
Consequently
\[
     x^{-3}\ll m(P)\ll (M/h)(1+H)x^4
                     \ll \epsilon/(C_0 x^4),
\]
which is impossible for sufficiently large absolute \(C_0\).
An exponent \(k\) exhausts the order, forcing simple contact and excluding any second factor.
Applying this to a product of any two vanishing rows identifies their factors, while a nonvanishing row cannot contain that factor.
This proves the assertion for the entire order vector, also for repeated rows.

### Comparing complete classes

Every rational irreducible Laurent factor of a lifted row has \(Y\)-width at most \(M\).
The excluded cyclotomic factors have nonzero images and give only torsion zeros.
For any remaining nonunit, the strip estimate of v301 gives fewer torsion zeros counted with multiplicity than the positive span of the image for each pair.
This includes width zero.
Thus both substitutions realize precisely the same exponent vectors.
For each such vector \(e\), any row with \(e_i>0\) contains every factor of \(Q_e\), so Gauss's lemma gives integral divisibility.
The two images of \(Q_e\) retain its primitive content by noncollision.
Their nontorsion zeros occur exactly once by the pairwise argument, so removal of monomials and cyclotomic factors gives the two asserted measure equalities.

In the comparison of v302 the multiple is this one row, of width \(V\le M\) and logarithmic length at most \(H\).
The choices \(g,p\le N\), \(|a|,|a'|\le N+1\) and the two degree bounds give \(\log B=O(x)\) for either pair.
Comparing both images to \(m(Q_e)\) therefore costs \(O(nR(H+x)/\sqrt L)\).
Dividing by the smaller measure, at least a constant times \(x^{-3}\), bounds the absolute difference of logarithms by \(O(\epsilon/(C_0 x^4))\).
This suffices for \(\epsilon/(8x^2)\) simultaneously for all nonempty classes.
Empty classes have measure zero on both sides.

### Iteration, lower bound and sources

The successive \(x\) are separated by at least \(\log 2\), so the sum of \(x^{-2}\) is at most \((\log 4)^{-2}+1/(\log 2\log 4)<8\).
At termination \(N'=1\) covers dimension one and the smallest size.
Otherwise \(N'\le1+(L+1)^{n-1}\) with the final \(L\), and failure of (3) gives the displayed stopping inequality after writing \(x'=n(x'/n)\).
The logarithm of \(1+x'/n\) can be absorbed for large \(x'/n\) with an absolute constant.

Only finitely many classes contribute, so any nonnegative linear combination inherits (1).
For (2) a nonempty selection means \(b(e)>0\) for at least one realized class.
At \(\epsilon=1/2\) it retains a primitive factor of degree \(d\le2nRN'\) with \(\log d\ll Z\).
For \(\log d\ge3\), Voutier's Theorem and the decrease of \((\log y)/y\) on \(y\ge3\) give the required lower bound.
Corollary 2 handles the remaining degrees at least two and the rational estimate handles degree one.
The transfer back costs at most \(e^{1/2}\).
Under the assumptions of v295 the specialized length cannot increase, so taking \(H=H_0\) gives \(Z\ll nB_0\) and the earlier budget involving \(\ell\) is unnecessary.
Positive differences of orders are covered, while a choice between roots in one class need not be preserved.

The cited records support the source identifications and uses, including Voutier's two bounds for arbitrary nonzero nontorsion algebraic numbers.
I accepted these bounds at statement scope and checked the normalizations and hypotheses against the recorded inspections without rereading the external publications or auditing their proofs.
I checked the earlier estimate in v295 only for comparison and used the cited independent coverage of the projection, strip and cyclic estimates at the indicated interfaces.
This review covers the intermediate claim, excluding development and authorization history, unrelated applications of its inputs and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v303.md#origin) | From one repeated zero to all order classes and cancellation in quotients. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v303.md#statement) | All finite lists with the stated box and specialized length bounds, all allowed losses, simultaneous (1), weighted sums and (2) for every nonconstant selection. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0147_v303.md#lift) | Power maps, the common lift, (3), widths, relations, cancellations and halving. |
| [Finding](#finding) | [Contact](../../claims/Yin_C_G0147_v303.md#contact) | Both substitutions, (4), all conjugates, simple contact, pairwise uniqueness and recovery of every order. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_G0147_v303.md#classes) | Both directions of occurrence, primitive divisor images, measure identities and uniform relative error. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0147_v303.md#iteration) | Summability, all stopping cases, absolute constants, selection by order differences and degree ranges. |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_G0147_v295.md#orders) | Comparison of parameters and multiplicity budgets only. |
| [Finding](#finding) | [Strip](../../claims/Yin_C_G0147_v301.md#strip) | Equation (3) for an irreducible noncyclotomic Laurent factor under either pair. |
| [Finding](#finding) | [Shortening step](../../claims/Yin_C_G0147_v301.md#step) | Cube construction, integral coordinates, relations and the complex factor argument. |
| [Finding](#finding) | [Loss sum](../../claims/Yin_C_G0147_v301.md#iteration) | Integral comparison for separated logarithms and the stopping estimate. |
| [Finding](#finding) | [Cyclic estimate](../../claims/Yin_C_G0147_v302.md#statement) | Absolute consequence of (1) at both pairs for any integral divisor of the chosen row. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0963_v5.md#projection) | Height inequality (2) with one polynomial, actual order and one unit of excess. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0963_v5.md#minor) | Multiplicities of powered conjugates and the integral height bound. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, the circle formula, leading coefficients and cyclotomic factors. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitive products and integral divisibility after shifts. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for (4) and the Theorem with Corollary 2 for (2). |
| [Finding](#finding) | [R2540](Yin_R_G2540_v1.md#finding) | Independent coverage of the projection in the corrected text of C963 v5. |
| [Finding](#finding) | [R2542](Yin_R_G2542_v1.md#finding) | Independent coverage of the determinant strip bound, lift and summation in v301. |
| [Finding](#finding) | [R2543](Yin_R_G2543_v1.md#finding) | Independent coverage of (1) in v302, including arbitrary divisors of a multiple with repeated factors. |
| [Finding](#finding) | [Substitution question](../../strategies/Yin_S_G0049.md#compression) | Identification of the multiplicity and measure questions only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited continuation only. |
| [Finding](#finding) | [Problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and distinction from a uniform gap. |
