---
author: Yin
---
# Independent whole-proof review of Witt jet equalizers with bounded probe rows

<a id="finding"></a>
## Whole-proof finding

**The argument is valid in the stated scope.**
I found no unresolved mathematical premise in [Yin_C_G0928_v4](../../claims/Yin_C_G0928_v4.md#statement), including (5), (8), the implication (1) to (2) and the consequences under (9).
This finding supports selecting that exact proof in a separate Claim decision.
It makes no assessment selection or Task completion decision.

At `2026-12-13T06:24` UTC I reviewed the entire 357-line candidate for Sheng Yin as an independent Codex reviewer outside proof development, with no proposer discussion.
The inspected SHA-256 was `E1370B4372F4B48F1673AD3153308770AA8D4EA9D6EC76B139DDD4A1C100236B`.
I checked the statement, local derivations and original source passages before consulting the two source units and the limited v4 references in [the review of v11](Yin_R_G1671_v1.md#finding).
I used no earlier verdict to supply a proof step.
This is a mathematical argument review without proof-assistant verification.

### Statement and order of choices

Fix positive integers \(f,s,r,T,a\) with \(a\le r\), and positive reals \(C,\rho\) with \(\rho T\ge2r\).
The finite indexed list of integral \(f\)-tuples, the rational \(r\)-row matrices \(D_i\) of possibly different widths, the integral target and its rational \(r\times a\) matrix \(S\) precede the unbounded choice of certificate primes.
For \(P=p^{s-1}\), one \(a\times r\) matrix \(G\) of formal polynomials over \(\mathbb F_p\) of weighted degree at most \(CTP\) must work simultaneously for the whole list and the specified target.
The proof uses \(\operatorname{ind}_{z_i}(GD_i)>\rho TP\) entrywise and only \(G(z_*)S=I_a\) from the target jet.
Denominators exclude finitely many primes.
The matrices, labels and prime sets may change with \(T\).
The bound on the exceptional degree is uniform for bounded \(r,C/\rho\) at fixed \(f,s\), while the lower thresholds on \(p\) can depend separately on the scales for this \(T\).

### Witt translations and derivatives

For \(j\ge1\) the difference \(w_j-\phi(w_{j-1})\) is \(p^jX_j\), so the congruence persists under the three operations.
For \(i<j\), raising \(\phi(A_i)\equiv A_i^p\bmod p\) to \(p^{j-1-i}\) gives precision \(p^{j-i}\) by binomial expansion.
The factor \(p^i\) supplies the remaining precision for integral recursion.
The triangular ghost map is invertible over \(\mathbb Q\), so the ring identities descend as integral polynomial identities.
The recursion gives homogeneity for sums and negatives and separate homogeneity for products, with only \(X_j+Y_j\) involving the current slots in a sum.
Earlier slots already equal modulo \(p\) contribute differences divisible by \(p^{j+1}\) to ghost \(j\).
Comparing \(pX\) with the shifted slotwise powers leaves precisely \(p^{j+1}X_j\) in that ghost.
Repeated shifts of the unit give order \(p^s\), proving the integer identification by cardinality, with ordinary base reduction also for negative labels and \(s=1\).

Extracting coefficients after two translations gives (3) by associativity, with exactly the sum of the two weights by homogeneity.
Convolution gives the product rule.
Thus a derivative of weight \(v\) reduces the degree bound by \(v\) and can lose at most \(v\) in index.
These identities extend at the generic point since the constant term of a translated nonzero denominator is invertible there.
For a polynomial combination of derivatives of weight at most \(v\), differentiating the multipliers can only reduce the weight spent on those derivatives.
This gives the stated \(I_{u+v}\) inclusion with strict cutoff.
In (4) total weight below \(ku\) forces one of the \(k\) factors below \(u\), even when \(k\ge p\).

### Last-slot determinant and the constant in (6)

For the pure penultimate increment \(u\), cancellation in the last ghost leaves the change
\[
  \frac{x^p+u^p-(x+u)^p}{p}
\]
before reduction, irrespective of the earlier slots.
Hence \(D=\partial_x-x^{p-1}\partial_Y\) has weight \(P/p\).
The intermediate binomial terms vanish in the Leibniz rule for \(D^p\).
This derivation kills every generator except \(Y\), on which its value is \(-(p-1)! = 1\) by inverse pairing, also for \(p=2\).
A pure last increment is ordinary translation, so \(D^p=\partial_Y\).

Put \(d=\deg_Y F\le A\).
Over the fraction field omitting \(Y\), \(D\) differentiates coefficients within the field and preserves the degree bound in \(Y\).
A first dependence through row \(d\) would make the preceding span stable under \(D\), hence contain all \(\partial_Y^jF\) for \(0\le j\le d\).
Their degrees \(d-j\) are distinct since \(p>d\).
Consequently the coefficient determinant is nonzero.
Expansion at \(Y\) acts by a unit triangular column change, so the determinant remains independent of \(Y\), of weighted degree at most \((d+1)AP\).

The entry at \(i,j\) has derivative weight \((j+i/p)P\) by (3).
There are \(m=\min(d+1,1+\lfloor\delta/4\rfloor)\) columns with \(j\le\delta/4\).
If \(d/p\le\delta/2\), their entries use at most \(3\delta P/4\).
Distributing weight strictly below \(m\delta P/4\) over a determinant term puts strictly less than \(\delta P/4\) on at least one of these columns.
That factor belongs to \(I_{\delta P}(F)\) after differentiation, proving (6) even at integral cutoffs.
Truncation preserves addition, so the ideal for this determinant extends from the ring omitting \(Y\).
The other vectors keep their own addition laws and \(P\) stays fixed throughout the \(f\) removals.

For \(m=d+1\) the new ratio is \(4A/\delta\), including \(d=0\).
Otherwise \(d\ge1\), \(d+1\le2A\) and \(m\ge\delta/4\), giving
\[
 \frac{(d+1)A}{m\delta/4}\le32(A/\delta)^2 .
\]
Thus \(\max(1,A'/\delta')\le32R^2\) with \(R=\max(1,A/\delta)\) in both cases.

### Frobenius extraction and the output of (5)

With the updated constants, \(k=\lceil 2f/\delta\rceil\) gives \(k\delta/2\ge f\).
Separating exponents in \(F^k\) by their residues modulo \(p\) gives at least one nonzero \(H_I\), each of weighted degree at most \(kAP/p\).
In the quotient by the individual increment powers \(\Xi_{ij}^p\), translation leaves each \(H_I^p\) unchanged.
The triangular change to slot differences and its inverse preserve the ideal because both have zero constant term in the increments.
The ensuing ordinary shifts by \(U\) act by an invertible triangular matrix on the truncated monomial basis.
Only this basis change is needed for the shifts.
The comparison therefore gives polynomial multipliers and costs at most \(f(P-1)\) in derivative weight.

Frobenius commutes with coefficient extraction in the form \((\partial^{[\beta]}H_I)^p=\partial^{[p\beta]}(H_I^p)\).
For \(\operatorname{wt}(\beta)<k\delta P/(2p)\) the resulting weight is strictly below \(k\delta P/2+f(P-1)\le k\delta P\).
Together with (4) this proves (7) for generators and hence, by Frobenius, for every element of the shorter ideal.
The new scale is \(P/p\) with factors \(kA,k\delta/2\), giving the doubling after the \(f\) ratio updates.

At length one \(k=\lceil fp/\delta\rceil\) gives \(f(p-1)<k\delta\), and the chosen nonzero coefficient polynomial has degree at most \(fA/\delta+A/p\).
For \(p>A\) this gives the stated ceiling \(\lceil fx+1\rceil\) for the final ratio bound \(x\).
The base step supplies one \(p\)-th power and each of the \(s-1\) shortenings supplies one more, giving exactly the membership with exponent \(p^s\) in (5).
Evaluation gives the asserted zero set over any field extension.
At every removal only finitely many integers \(0\le d\le A\) can occur, so one threshold accommodates all intermediate bounds for fixed initial data.
The final \(p\)-dependent \(k\) introduces no further recursive choice.

### Stabilization and the common determinant

Let \(K=\mathbb F_p(X)\) and let \(W\) be the constant span of the coefficient rows of \(G\).
By linearity, the space \(V_j\) generated over \(K\) by derivative rows through weight \(jP\) lies in \(KW\), and \(G(z_*)S=I_a\) forces \(\dim_K V_0\ge a\).
Strict growth at every step gives \(\dim_K V_{r-1}\ge a+r-1\ge r\), settling also \(r=1\).
Otherwise at \(V_j=V_{j+1}\) the product rule and (3) give stability through weight \(P\), including rational coefficients.
On a generating basis normalized to the identity in pivot columns, each positive derivative in this range belongs to the space and vanishes on the pivots.
The pivot projection is injective, so these derivatives vanish identically.

Each normalized entry is a quotient of minors of weight at most \(rCTP\).
Once higher slots are absent, a pure increment in \(y=X_{ij}\) acts by ordinary translation.
The coefficients of orders \(1\) through \(p^{s-1-j}\) vanish, including the last order.
For a nonzero reduced quotient \(A(y)/B(y)\) over the other variables, \(A'B=AB'\) forces \(A'=B'=0\) by coprimality and degree.
Both polynomials then involve only \(y^p\), and the coefficient of order \(p\) tests the first derivative in that variable when this order is available.
Iterating through \(p^{s-1-j}\) forces exponents divisible by \(p^{s-j}\), without any perfection assumption on the coefficient field.
Reduction cannot increase either individual degree, and \(rCTP/p^j<p^{s-j}\) since \(p>rCT\).
Thus the entry is independent of \(y\), with zero entries automatic.
Descending through all slots gives constant rows.
The coefficients expressing each row of \(G\) are its polynomial pivot entries, so coefficient comparison gives \(KW\subseteq V_j\), proving (8).

Choose \(t=\dim W\) derivative rows independent over \(K\) as in (8).
Constant coordinates on \(W\) give a nonzero determinant \(F\) of weighted degree at most \(tCTP\le rCTP\).
For \(WD_i\ne0\) a column \(v\) of \(D_i\) defines a nonzero functional on \(W\).
Making it the first coordinate rescales this same determinant by a nonzero constant.
The first column consists of derivatives of \(Gv\) of weights at most \((r-1)P\).
By (3) and expansion along that column with polynomial cofactors,
\[
  \operatorname{ind}_{z_i}F>(\rho T-r+1)P\ge\rho TP/2 .
\]
This holds simultaneously for every exceptional index, even at \(\rho T=2r\).
Applying (5) with \(A=rCT\) and \(\delta=\rho T/2\) gives precisely \(B=\mathcal B(f,s,\max(1,2rC/\rho))\).

### Rational descent and alternatives

Finiteness fixes the exceptional index set \(E\) along an infinite subsequence.
The integer evaluation matrix in monomials through degree \(B\) has deficient column rank there, hence also over \(\mathbb Q\) by its maximal column minors.
This gives a nonzero \(b\) vanishing on \(E\), allowing \(b=1\) for \(E\) empty.
Outside \(E\), every coefficient row kills \(D_i\), including vacuous constraints of zero width.
At every occurrence of \(z_*\) the value condition kills \(D_i\) even inside \(E\).
Thus \(G(z_*)\) solves the same constant system modulo these primes.
After clearing denominators the coefficient and augmented ranks each stabilize away from finitely many primes.
This gives a rational \(M\) with \(MS=I_a\) and \(MD_i=0\) whenever \(i\notin E\) or \(z_i=z_*\).
This proves (2) without requiring \(b(z_*)\ne0\).

Concatenation enforces exactly the listed alternative differences.
With both target probes included, \(M\) takes the two coordinate values \(1/u_*,1/v_*\).
Away from the zero set this forces \(u_i v_*=v_i u_*\).
At a repeated target, a nonzero rational cross difference survives at all sufficiently large primes and contradicts even the value equations.
A left inverse alone imposes no such omitted difference equation.
Additional energy restrictions preserve the necessity of (2).

### Separated heights and multiplicity

The all-target hypothesis supplies a matrix separately at each selected target, with no common prime subsequence required across targets.
For an increasing subsequence with the stated annihilations, the earlier difference columns span a space \(V\) of dimension \(u<r\) since the current matrix kills \(V\) and maps \(S_{i,1}\) to \(I_a\).
If all current differences lie in \(V\), append a column of \(S_{i,1}\) outside \(V\) to \(u\) independent earlier columns.
A nonsingular row minor gives a cofactor row \(x\) killing \(V\) and nonzero on that appended column.
Its cofactors involve only earlier differences, with entries bounded by \(2e^{3h_{i-1}}\), so \(\|x\|_\infty\le u!2^u e^{3u h_{i-1}}\), including the coordinate choice for \(u=0\).

Since \(xD_i=0\), the rows \(xS_{i,\ell}\) coincide, so the same nonzero integer entry \(c\) works for every alternative and place.
Prime factorization gives \(\sum_v\log|c|_v=0\).
Integrality gives the local minimum bound at finite places and the ordinary triangle inequality costs \(r\|x\|_\infty\) at infinity.
The nonzero integral probes have norm one outside finitely many primes.
Consequently
\[
  0\le \log(r u!2^u)+3u h_{i-1}-\zeta h_i
    \le \log(2^r r!)+3r h_{i-1}-\zeta h_i<0
\]
by \(u\le r-1\) and (9).
Hence the span grows strictly at each step, allowing at most \(r\) selections.

An earlier index surviving a later target's deletion lies off that target's exceptional zero set.
Reversing the choices therefore gives exactly the required annihilations.
Each selected \(b_i\) covers its deleted zeros and \(Z_1-z_{i,1}\) covers the selected target, giving a nonzero product of degree at most \(r(B+1)\).
The empty product covers the empty list.
All repetitions of one tuple satisfy the same subsequence criterion by the target clause in (2), so there are at most \(r\) of them.
For \(f=1\) each deletion costs at most \(1+rB\) indices, yielding (10).

### Source completeness and limits

I checked the cited passages in the two retained OpenAI manuscripts dated 11 December 2026.
Their titles and dates match the [Ope26l](../literature/Ope26l/readme.md) and [Ope26m](../literature/Ope26m/readme.md) edition records for source commit `0a7d702ba75db81ba09de7600adeefcd637588c1`.
In [The abc conjecture, §§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9), Theorem 2.1 (2.2) supplies the model with all target differences.
The ring laws occur around Lemma 2.2, with the integer identification immediately after its proof on p. 11.
The lemma itself concerns substitution and energy, which v4 does not need.
[§3.3, Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15) gives the determinant and Frobenius method for projection, with separate dependence on degree and order.
The use of multiple columns to control their ratio in (6) is justified locally.

In [Vojta's conjecture and strong Bombieri–Lang, Theorem 3.1, pp. 16–17](../../literature/pdf/Ope26m.pdf#page=16), (3.2) concerns simulation and (3.3) requires only \(GS_1\) at the target along with the helper equations.
[§6.4, Lemma 6.3, (6.7), pp. 41–43](../../literature/pdf/Ope26m.pdf#page=41) gives a characteristic-\(p\) derivative-ideal identity with \(B_{\rm el}(X_0^P)\), cutoff \(2msP\) inclusive and multiplier bounds.
The local (5) uses \(b(X_0)^{p^s}\), a strict cutoff at \(\delta P\) and no multiplier-degree assertion.
I found the cited models and adaptations adequately identified.
The [first source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001) and [second source unit](../literature/Ope26m/Yin_U001.md#ope26m-u001) provide context only.
No external obstruction theorem, tensor estimate or companion Claim enters the proof.

The [strategy question](../../strategies/Yin_S_G0015.md#next-step) motivates a necessary condition.
This proof gives no converse, general height bound for \(M\), or uniform degree estimate from bounded aspect ratio alone.
For \(f>1\) even a hyperplane can contain arbitrarily many distinct integral labels.
The single-target helper test alone does not give (9) or the all-target hypothesis.
No conclusion on the [unrestricted Mahler gap](../../tasks/Yin_T_G0002_v1.md#contract), later versions or the full external papers is part of this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v4.md#statement) | All hypotheses and conclusions (1)–(2), degree recurrence, quantifier order, target repetitions, alternatives and two-row ratios. |
| [Finding](#finding) | [Source and scope](../../claims/Yin_C_G0928_v4.md#origin) | Exact cited models and proof methods, checked against both original editions at the passages above. |
| [Finding](#finding) | [Witt operations](../../claims/Yin_C_G0928_v4.md#witt) | Integral ghost recursion, homogeneity, reduction, integer labels and truncation. |
| [Finding](#finding) | [Invariant derivatives](../../claims/Yin_C_G0928_v4.md#derivatives) | Formal translation, index, strict ideals, generic rational functions, (3) and (4). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0928_v4.md#projection) | Full statement and proof of (5), power, degree, prime threshold and projected zero set. |
| [Finding](#finding) | [Last slots](../../claims/Yin_C_G0928_v4.md#columns) | Derivation, basis, determinant, all low columns, (6), mixed lengths and the factor 32. |
| [Finding](#finding) | [Shortening](../../claims/Yin_C_G0928_v4.md#shortening) | Truncated bases, Frobenius, (7), scale changes, length one and all rounding bounds. |
| [Finding](#finding) | [Coefficient space](../../claims/Yin_C_G0928_v4.md#span) | Full proof of (8), stabilization, pivot minors and rational descent through every slot. |
| [Finding](#finding) | [Exceptional labels](../../claims/Yin_C_G0928_v4.md#exceptional) | Common determinant, index and degree constants, fixed exceptional indices and both descents to rational coefficients. |
| [Finding](#finding) | [Separated heights](../../claims/Yin_C_G0928_v4.md#separation) | Entire consequence under (9), cofactor bound, placewise estimates, selection, total degree and (10) with repetitions. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0928_v4.md#limits) | Dependence on rows and fixed input order, limits of the single-target and multivariate conclusions and relation to the Task. |
