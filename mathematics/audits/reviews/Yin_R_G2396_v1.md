---
author: Yin
---

# Independent review of height bounds for a plane curve through a power

## Finding

I find both inequalities in [C944 v19, (1)](../../claims/Yin_C_G0944_v19.md#statement) proved throughout the stated range.
For fixed $M,N$ the smallness threshold for $[\mathbb Q(\alpha):\mathbb Q]h(\alpha)$ depends only on $N$, and the two height constants depend only on $M,N$.
The estimates are uniform in the positive exponent $Q$, the point, the rationally irreducible equation and the fields needed for its components.
The proof gives existence of the height constants without numerical values.
This finding covers the entire intermediate argument and gives no Task verdict.

I performed this review for Sheng Yin at 2026-12-27T21:41 UTC as a separately delegated agent in a fresh isolated context with no role in proof development.
I reviewed the working file `Yin_C_G0944_v19.md` at SHA-256 `D42C38B27EC09862FA7CB0DD053875E40FC7D0711DAD3B70D79742D156784EF0`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, earlier review passages and source records for the uses below.
I received no proposer dialogue or defense and used no earlier verdict to establish a step.

### The geometric component and the slope

Since $Y\nmid F$, every factor through the point has a nonzero term of $Y$-degree zero.
Fixing that coefficient to one makes associate conjugates identical.
A splitting field of the minimal polynomials of the finitely many factor coefficients works over both $\mathbb Q$ and $E_0$.
The subgroup fixing the normalized polynomial fixes its coefficient field pointwise, so its index is $t=[E_0:\mathbb Q]$.
The restrictions supply $t$ distinct embeddings, exhausting them by separability even if $E_0$ is nonnormal.
Unique factorization gives divisibility by the product of the distinct conjugates.
The product and quotient are invariant, and rational irreducibility forces the quotient to be a nonzero scalar.
This proves (2) with multiplicity one, also when the point belongs to several components.

Partial degrees add, giving $tm_0=m$ and $ts=n$ with $m_0,s>0$.
A common affine line for the conjugate supports would put all exponent sums in a parallel line, where cancellation could only remove terms.
The change $Y\mapsto\lambda Y$ preserves absolute irreducibility and support and sets the second chosen coefficient to $v\lambda^s=1$.
Adjoining one root of $T^s-1/v$ gives $[E:\mathbb Q]\le ts=n$ independently of the size of the splitting field or the degree of the point.
An arbitrarily large field containing these coefficients can therefore be replaced at the norm step by the field in (3).

Primitivity over $\mathbb Q[X]$ follows from rational irreducibility and positive $Y$-degree.
Over $\mathbb Q(X)$ all $n$ roots $y_i$ are distinct and nonzero.
For $a_n=[Y^n]F$, the first block in the descending Sylvester matrix eliminates the high powers with diagonal $a_n$.
The remaining block acts by multiplication modulo $F$, so evaluation gives
$$
 B=a_n^n\prod_i\bigl(Zy_iF_Y(X,y_i)+XF_X(X,y_i)\bigr).
$$
Every linear coefficient is nonzero and the factor at $\eta$ vanishes for $Z=\kappa$.
The $2n$ columns have $X$-degree at most $m$, and the product has $Z$-degree $n$.
Reduction modulo a prime dividing a reduced denominator contradicts primitivity in both polynomial divisions.
This gives (4) even for $r<n$ and gives $F\mid\mathcal L_G(F)$.

Writing $F=HJ$, the product rule supplies a factor $J$ from each derivative modulo $H$.
Homogeneity gives $J^r$, cancellable in the domain modulo $H$ by (2).
Both Euler derivatives commute with the scaling, proving (5).
The bounds $2mn+rm_0,rs$ follow termwise and suffice for the quotient, with zeros allowed throughout.
The divisions take place at generic roots, so singularities of the given point create no exceptions.

### Variation with moving coefficients

I checked the splitting argument in C944 v14 over an arbitrary algebraically closed field of characteristic zero.
After removing the term of degree $d-1$, either all lower coefficients vanish or the substitution using the minimum $\gamma$ gives integral orders $b(\operatorname{ord}_S a_i-i\gamma)\ge0$, with equality somewhere.
This works for negative $\gamma$ as well.
A single root of the reduction would force it to be $(V-c)^d$ with $dc=0$, contradicting the surviving lower coefficient.
Grouping whole multiplicities gives coprime monic factors of smaller degrees.
In the correction equation reduction modulo $P_0$ determines $P_1$ and the residual degree below $d$ gives $\deg Q_1<\deg Q_0$.
At precision $a$ the quadratic error has order at least $2a\ge a+1$.
Compatible corrections converge coefficientwise, and taking a common multiple of the two inductive indices allows the original translation and scaling to be undone in one Laurent field.

For a separable generator the differentiated minimal polynomial gives a unique derivative and kills the defining ideal, so each extension agrees under embeddings.
At $X=\xi+T^e$ the operator $D=(eT^{e-1})^{-1}d/dT$ sends $X$ to one.
Thus $\delta_0-(\delta\xi)D$ fixes $X$ and gives the correction $-(\delta\xi)\kappa_{P,T}/X$ in the logarithmic variation.
For any integer $j$ and unit $v(T)$ the logarithmic variation under $\delta_0$ of $T^jv$ is $\delta_0v/v$, which is regular.
At infinity this suffices because $X=T^{-e}$ is fixed.
At zero and at roots of the normalized $A$, the centre is algebraic over the constants and its separable minimal polynomial forces $\delta\xi=0$ even at a multiple root of $A$.
Elsewhere $X,A(X)$ are units and negative order of the slope would give a unique lowest term in its monic equation.
The lower coefficients of $G$ may vary under $\delta$.

Each substitution embeds the base field and preserves all $s$ distinct generic roots as Laurent series.
The invertible matrix of their powers diagonalizes multiplication by $\delta\theta/\theta$ even when some diagonal values agree.
A finite pole of a characteristic coefficient would persist with order multiplied by $e$, and a polynomial of positive degree would have a pole at infinity.
The characteristic polynomial therefore splits over $k$, forcing $\delta\theta/\theta=c\in k$ in the field of the curve.
Differentiation, primitivity and both partial degree bounds give (6), including the zero numerator.
This is the point reached before reciprocity is used in v14.
Here the two unit coefficients give $b=0$ and $sc=b$, hence $P^\delta=0$.
Any transcendental coefficient over $k_A$ could be differentiated to one in a transcendence basis, with unique extension through the algebraic part by separability.
This proves the required algebraicity.

### Uniformity and evaluation

The derivations used for (8) act on the field of sequences modulo eventual equality.
Individual algebraic entries admit only the zero derivation over $\mathbb Q$.
The countable closure and nested diagonal choice settle each fixed equality on a tail, so every nonzero class has a reciprocal there.
The finitely many coefficients of any given polynomial occur at one finite stage, and its actual degree persists eventually.
The recorded lists then split it, with zero padding harmless.
This gives an algebraically closed field of characteristic zero.
The degree bounds allow fixed support and normalization positions, and (9) persists with $\widetilde A$ monic and $r>0$.
A factorization over this field would specialize on one tail by finitely many coefficient identities and one surviving term of positive degree in each factor.
Absolute irreducibility excludes it.
Only the polynomial identity is needed from the slope equation.

For each coefficient $f$, clearing nonvanishing denominators over $\mathbb Q(\mathbf a)$ gives one fixed integral relation.
One nonzero coefficient in $T$ and the root equality persist together, so the specialized polynomial has positive degree even after a drop.
Multiplication by $b_\ell^{a_f}$ uses at most $a_f$ primitive entries or leading coefficients per monomial.
Its coefficient norm is bounded by $C_f\exp(a_f h_{\rm pr}(A_\ell))$, including constant $A_\ell$.
The rational normalization of $A_\ell$ removes its integer content.

The local weights sum correctly under extension by counting extensions of each embedding, counting complex pairs twice.
At a prime of ramification index $e$ and residue degree $f_0$, the $ef_0$ embeddings with valuation $\operatorname{ord}/e$ give the ideal norm contribution $f_0\operatorname{ord}\log p$ before division by the global degree.
Together with the archimedean norm this gives the product formula, extending from integers by quotients.
This checks rescaling, inversion, conjugacy invariance and the primitive rational formula.

For a root of modulus above one, division by the leading coefficient and the $(d-1)$st power of its modulus costs at most a factor $d$ at infinity and one elsewhere.
The same upper bound for the local maximum with one holds for smaller roots since the coefficient maximum includes the leading coefficient.
The product formula cancels that coefficient and the archimedean weights sum to one, proving (7).
This replaces the rational root estimate of v14 for arbitrary algebraic entries in varying fields.
Summing the finitely many scalar height bounds on a common tail bounds the projective height because the local maximum is bounded by the product of the scalar maxima with one.
Even a subsequence-dependent constant contradicts divergence of the ratio on every subsequence.
This proves the uniform existence assertion in (8).

If $H_1(x,Y)$ vanished identically, then $X-x$ would be a factor, impossible since $s>0$ and $H_1$ is absolutely irreducible.
Its root $z$ forces positive actual degree at most $s$.
Evaluation costs $m_0h(x)+\log(m_0+1)$ by the local triangle inequalities, and (7) adds at most $\log s$.
This proves (10) also at $x=0$ and when the leading coefficient vanishes.

### The relative norm and the rational equation

For degree $d\le B$ and height at most one, the elementary symmetric sums after multiplication by the leading coefficient have modulus at most $2^d\exp(d)$.
This leaves finitely many primitive polynomials and roots.
For a nonzero root of height zero the positive powers stay in this finite set, so two agree.
Taking the minimum of one and the positive heights in the set therefore gives the stated $\mu_B>0$ uniformly over all fields of degree at most $B$.

For $K=E(\alpha)$, divisibility of the minimal polynomial over $E$ gives $d_E\le[\mathbb Q(\alpha):\mathbb Q]$ regardless of intersections of fields.
Multiplication on the power basis diagonalizes over the $d_E$ embeddings fixing $E$.
Thus $\omega=\operatorname N_{K/E}(\alpha)$ has degree at most $B$ and height at most $d_E h(\alpha)\le\mu$.
It is torsion before taking any power $Q$.
Bounded degree supplies the torsion conclusion that C345 v588 obtains under a strict record condition.
It requires neither $E\subseteq\mathbb Q(\alpha)$ nor a unit hypothesis on $\alpha$.

The element $z=\alpha^Q/\lambda$ lies in $K$ regardless of $x$.
Counting all embeddings with repetitions of their values on $z$ gives
$$
 d_E h(\lambda)=h(\omega^Q\lambda^{-d_E})
 =h(\operatorname N_{K/E}(z))\le d_E h(z).
$$
Here torsion has modulus one at every place and the height of a power scales by the absolute exponent.
Consequently $h(y)\le 2h(z)$, and $B=N$ suffices by (3).

Undoing the scaling multiplies each local maximum by at most $\max(1,|\lambda^{-1}|_\nu)^s$.
In the conjugate product each coefficient involves at most $((M+1)(N+1))^t$ summands, with this factor needed only at infinity.
The rational scalar cancels globally and the conjugate vectors have equal projective heights.
The cost is at most $t h_{\rm pr}(H_1)+n h(\lambda)+t\log((M+1)(N+1))$ since $ts=n$.
Equations (8), (10) and (11) now give both bounds.

### Scope and attribution

For $L=h_{\rm pr}(F)\to\infty$ and $h(x)=o(L)$ the second bound yields $h_{\rm pr}(A)\ge L/(2C'_{M,N})$ eventually.
The comparison with C944 v9, (1) holds on the intersection with the hypotheses of v19.
For example, the family $Y-a(X+1)$ from v14 with integers $a\to\infty$ and $x$ a primitive root of unity of increasing prime order has $h(x)=0$, $[\mathbb Q(x):\mathbb Q]\to\infty$ and $h(y)\le\log a+\log 2$.
Here $L=\log a$ and $A=X+1$ has height zero.
Thus the v9 conditions alone would be insufficient.
The bounds leave the removed content of $A$, the specialized derivative and the exclusion of returns open.

I accept the height normalization in Smy08, arXiv math/0701397v2, printed pages 322–327, and the splitting field facts in Mil22, Kea Books 2022, Propositions 2.7, 2.24 and 3.2 and Theorem 3.10, at the scope of the linked source records.
The primitive leading coefficient in Smy08 is essential for the total measure of a possibly nonintegral $\alpha$.
The BGH21 convention agrees with the local degree calculation above.
The JT26 convention concerns actual degrees, and the block calculation verifies the formal exponent in C944 v11.
The coprime lifting statements recorded in ND26 U002 match the complete ring and factor hypotheses in v14.
I checked the full splitting argument directly, so the tame substitution comparison in v14 supplies no additional premise.
I found the recorded attributions adequate for these uses.
I used local inspection evidence without re-auditing original source proofs.
The selected v14 decision and R2388 concern the reciprocal absolutely irreducible case.
I checked the changed hypotheses and all steps used here independently.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0944_v19.md#origin) | I checked the two scaling obstructions and the role of the return problem. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v19.md#statement) | I checked both estimates, the total measure, the slope normalization and all quantifiers. |
| [Finding](#finding) | [Component](../../claims/Yin_C_G0944_v19.md#component) | I checked the orbit product, multiplicities, support, field degree and both unit coefficients in (2) and (3). |
| [Finding](#finding) | [Slope](../../claims/Yin_C_G0944_v19.md#slope) | I checked the elimination, primitive divisibility and passage through a geometric component in (4) and (5). |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0944_v19.md#input) | I verified (6) at moving centres, fixed roots, singular fibres and infinity without reciprocity. |
| [Finding](#finding) | [Unit coefficients](../../claims/Yin_C_G0944_v19.md#fixed) | I checked the two coefficient equations and algebraicity over the normalized leading coefficients. |
| [Finding](#finding) | [Local heights](../../claims/Yin_C_G0944_v19.md#local) | I checked the place weights, height operations and root bound (7). |
| [Finding](#finding) | [Sequence field](../../claims/Yin_C_G0944_v19.md#sequence) | I checked the contradiction setup for (8), algebraic closure, irreducibility and preservation of (9). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0944_v19.md#transfer) | I checked nonvanishing, denominator clearing, algebraic root heights and uniformity in (8). |
| [Finding](#finding) | [Point](../../claims/Yin_C_G0944_v19.md#evaluation) | I checked the actual fibre degree and the local evaluation costs in (10). |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0944_v19.md#norm) | I checked the uniform threshold and (11) in the compositum with all embedding multiplicities. |
| [Finding](#finding) | [Rational equation](../../claims/Yin_C_G0944_v19.md#product) | I checked inverse scaling, conjugacy and the coefficient bound for the product. |
| [Finding](#finding) | [Consequence](../../claims/Yin_C_G0944_v19.md#limits) | I checked the lower bound on the original scale and the common range with v9. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the recorded edition and inspection of printed pages 322–327. |
| [Finding](#finding) | [Smy08 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, local formula, degree factor and fixed degree finiteness. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | I identified the book edition and its pagination. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked existence, group orders and fixed fields over the two characteristic zero bases. |
| [Finding](#finding) | [C944 v8](../../claims/Yin_C_G0944_v8.md#statement) | I checked the definition of absolute projective coefficient height. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the embedding and ideal formula underlying the projective convention. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and the norm identity (16) used for the product formula. |
| [Finding](#finding) | [C904 v274](../../claims/Yin_C_G0904_v274.md#orbit) | I checked the valuation and leading coefficient conversions in (6) and (7). |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the prime ideal exponents and absolute height in Section 2 of the recorded v5 edition. |
| [Finding](#finding) | [C944 v14 slope](../../claims/Yin_C_G0944_v14.md#statement) | I checked the minimal polynomial convention and the scope of the reciprocal theorem. |
| [Finding](#finding) | [C944 v14 elimination](../../claims/Yin_C_G0944_v14.md#equation) | I checked the primitive divisions and degree calculation adapted to rational irreducibility. |
| [Finding](#finding) | [C944 v14 splitting](../../claims/Yin_C_G0944_v14.md#series) | I checked translation, ramification, coprime lifting and induction for Laurent series. |
| [Finding](#finding) | [C944 v14 derivations](../../claims/Yin_C_G0944_v14.md#derivations) | I checked the two extended derivations and the standing reciprocity assumption. |
| [Finding](#finding) | [C944 v14 branches](../../claims/Yin_C_G0944_v14.md#regularity) | I checked (4) and (5) for any annihilating slope equation with the given leading coefficient. |
| [Finding](#finding) | [C944 v14 constants](../../claims/Yin_C_G0944_v14.md#constant) | I checked the characteristic polynomial through (6) and identified the later use of reciprocity. |
| [Finding](#finding) | [C944 v14 sequences](../../claims/Yin_C_G0944_v14.md#sequence) | I compared the diagonal field and the transfer of irreducibility. |
| [Finding](#finding) | [C944 v14 heights](../../claims/Yin_C_G0944_v14.md#heights) | I checked the fixed equations and the point where v19 needs algebraic root heights. |
| [Finding](#finding) | [C944 v14 examples](../../claims/Yin_C_G0944_v14.md#examples) | I checked the common slope on conjugate components and the scaling of the linear equation. |
| [Finding](#finding) | [C944 v14 decision](../../claims/Yin_C_G0944_v14.md#decision-slope-height-on-a-reciprocal-curve) | I checked the selected scope and its link to R2388. |
| [Finding](#finding) | [R2388](Yin_R_G2388_v1.md#finding) | I compared the earlier scope and bindings with the calculation through (6) and the rational specialization. |
| [Finding](#finding) | [C944 v11](../../claims/Yin_C_G0944_v11.md#values) | I verified the formal Sylvester product in (4) for a separable first polynomial. |
| [Finding](#finding) | [C944 v9 elimination](../../claims/Yin_C_G0944_v9.md#orbit) | I checked the earlier determinant construction for an expression in a root. |
| [Finding](#finding) | [C345 v929](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the Sylvester map and its column count. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the actual degree convention recorded for Section 2 of the v1 preprint. |
| [Finding](#finding) | [C345 v216](../../claims/Yin_C_G0345_v216.md#lifts) | I checked the successive correction equation used with a formal parameter. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the recorded The26b Tags 04GM and 04GG(4) for completeness and coprime lifting. |
| [Finding](#finding) | [C345 v1000](../../claims/Yin_C_G0345_v1000.md#derivations) | I checked separable extension and the choice of a transcendental basis element. |
| [Finding](#finding) | [C917 v237](../../claims/Yin_C_G0917_v237.md#stabilization) | I checked scalar closure, root lists and diagonal stabilization of equalities. |
| [Finding](#finding) | [C345 v588 hypotheses](../../claims/Yin_C_G0345_v588.md#statement) | I identified the strict degree record and unit assumptions of the comparison. |
| [Finding](#finding) | [C345 v588 norm](../../claims/Yin_C_G0345_v588.md#norm) | I checked the earlier proper subfield calculation and the change to a varying coefficient field. |
| [Finding](#finding) | [C944 v9 range](../../claims/Yin_C_G0944_v9.md#statement) | I checked the extra degree and height assumptions in the comparison with (1). |
| [Finding](#finding) | [C345 v1010](../../claims/Yin_C_G0345_v1010.md#origin) | I identified the motivating return between two powers. |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I identified the cited active decision and its unrestricted contract as context. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted question and total logarithmic measure for scope. |
