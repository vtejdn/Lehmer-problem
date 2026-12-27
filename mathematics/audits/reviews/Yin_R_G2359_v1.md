---
author: Yin
---

# Width and coefficient height after compression over the abelian closure

## Finding

I find that both bounds in (1), the stronger bound (2) for relations without a proper vanishing subsum and the stated consequences follow from the specified inputs.
I found no gap in the synthesis, including for powers that lose degree over the rationals.
This finding takes the relative estimate of C944 v5, the geometric width bound and constructions of C944 v4 and the varying-field degree estimate of C944 v2 as hypotheses.
It covers their applications in v6 and leaves their proofs to the separate reviews.

I completed this initial independent review for Sheng Yin (Yin) at 2026-12-27T18:46 UTC as a delegated Codex agent in an isolated context with no role in proof development.
I checked the entire working [C944 v6](../../claims/Yin_C_G0944_v6.md#statement) with SHA-256 `3C52F8DFFD4AACCCFC65BE2C60FC62306894D932BD96CD2AA79755E2EF67E12F`.
I formed my initial findings from the candidate and the cited mathematical arguments and statements with assessment histories withheld.
I then checked the relevant selections, source evidence and the scope of the cited literature findings.
I used no development dialogue, author defense or earlier verdict on this synthesis.

### Compression and normalization

The measure is the natural logarithm of the multiplicative measure of the primitive minimum, including the leading coefficient.
Both extreme coefficients have positive integral absolute values bounded by \(\exp\mu\), so \(\mu<\log 2\) gives a unit.
The weights of the places over each rational place sum to one and refine additively under extension.
The product formula therefore preserves both vector heights under scaling, and the sum at infinity adds at most \(\log t\) to the projective height.
Individual root-of-unity twists preserve all local moduli and the joint field of ratios over \(\mathcal A\), since every root of unity belongs to \(\mathcal A\).

For a minimizing \(q\), the conjugate ratios over \(\mathcal A(\alpha^q)\) form a subgroup of the \(q\)-th roots of unity of order \(l\), since all those roots of unity lie in \(\mathcal A\).
Its elements fix \(z=\alpha^l\), and \(l\mid q\) gives the reverse inclusion needed for \(\mathcal A(z)=\mathcal A(\alpha^q)\).
The degree of \(\alpha\) over \(L=\mathbb Q(z)\) is at most \(l\) by its power equation and at least \(l\) by extension to \(\mathcal A(z)\).
Write \(K=\mathbb Q(\alpha)\cap\mathcal A\) and \(e=[K:\mathbb Q]\).
Galois base change for \(\mathcal A/\mathbb Q\) now gives
\[
 [\mathbb Q(\alpha):\mathbb Q]=elD,\qquad
 [L:\mathbb Q]=eD,\qquad
 [L\cap\mathcal A:\mathbb Q]=e .
\]
The inclusion \(L\cap\mathcal A\subseteq K\) gives equality, and \(h(z)=l h(\alpha)\) gives \(\mu=eD h(z)\).
For every positive \(g\), minimality forces the nested field \(\mathcal A(z^g)\) to have degree \(D\).
Thus \(D\le [K(z^g):K]\le [L:K]=D\), so \(K(z^g)=L\), also for negative \(g\) by inversion.
This argument permits a drop in \([\mathbb Q(z^g):\mathbb Q]\).

The abelian field \(K\) and nontorsion \(z\) meet the rational-base form of AD07 with relative degree \(D\).
Its positive lower bound for \(Dh(z)\) on bounded sets of degrees forces \(D\to\infty\) along every sequence with \(\mu\to0\).
The same bound gives \(e\ll(\log D)^4\) and \(h(z)\gg1/(D(\log D)^4)\) there.
For the power basis of \(L\) the local maximum is \(\max(1,|z|_v)^{eD-1}\).
The general determinant inequality of C944 v1 yields \(\delta_L\le\log(eD)+2(eD-1)h(z)\), and the relative discriminant norm gives \(\delta_K\le\delta_L\).
Thus \(\log e+\delta_K=O(\log D)\) without a choice of cyclotomic basis for \(K\).

### Energy in the fibres

For each \(1\le r\le X\) the \(D\) extensions of each embedding of \(K\) give distinct images of \(z^r\) by (4).
The minimum over \(K\) is monic integral, so its nonzero discriminant has absolute norm at least one.
Consequently the mean of the ordered log difference sums is nonnegative, with both embeddings of a complex pair counted.
This is the point at which the sign is available in the relative calculation.

Folding either exterior point into the disc gives the normalized distance bound by \(|1-\overline b_i b_j|\), with equality for points on opposite sides.
For \(|u|\le1\) the difference \(|1-\rho u|^2-\rho|1-u|^2=(1-\rho)(1-\rho|u|^2)\) is nonnegative.
The \(D(D-1)\) ordered pairs therefore cost \((D-1)/2\) at \(\rho=\exp(-1/D)\).
Restoring the diagonal costs at most \(D\log(1/(1-\rho))\).
The absolutely convergent logarithm series over all pairs gives a nonpositive sum of weighted squares, whose first term is \(-\rho|\sum_i b_i|^2\).
Averaging and dividing by \(D^2\) bounds the mean square of the folded mean by \(O(rh(z)+\log(2D)/D)\), since the mean positive log sum per fibre is \(Drh(z)\).

The mean radial error per point is at most \(2rh(z)\) by the unit product formula.
Cauchy–Schwarz thus gives the stated first moment for the phase mean.
If \(Xh(z)\to0\), summing only over the at most \(\binom t2\) positive differences and adding the radial term of mean \(2Xh(z)\) gives one embedding with all errors tending to zero.
At that embedding the normalized coefficient vector has squared norm one and length in \(\ell^1\) at most \(\sqrt t\).
The phase Gram matrix tends to the identity entrywise in fixed dimension, so the mean square tends to one even for varying coefficients.
For an exterior root, reversal at its inverse has the same modulus on the inverse phase as the original polynomial has on the phase.
On either side the squared change is at most \(t\min(1,X|\log|z_{\sigma,j}||)^2\le tX|\log|z_{\sigma,j}||\).
The resulting mean tends to zero, proving the contradiction in (6).

### Choice of the dependence and the primitive width

If \(Wh(\alpha)\gg_s\log D\) failed uniformly near zero for \(b=1\), taking both the threshold and the proposed constant to zero would give a sequence with \(Wh(\alpha)=o(\log D)\).
Scaling puts the coefficients in \(\mathcal A\).
Reduction of all exponents modulo \(l\) works for negative exponents too, since \(z\ne0\).
Independence of \(1,\alpha,\ldots,\alpha^{l-1}\) over \(\mathcal A(z)\) forces a relation in each occupied residue class.
Selecting a minimal dependent set of powers within one class and translating gives span \(X\le W/l\), hence \(Xh(z)=o(\log D)\).

The power basis over \(K\) stays independent over \(\mathcal A\) by equality of the degrees.
Consequently the selected powers have the same rank \(t'-1\) over both fields and a kernel generated by \(c\) over \(K\) with all coordinates nonzero.
A dependence of size two would put a nonzero power of \(z\) in \(K\), impossible once \(D>1\).
We can fix \(3\le t'\le s\) on a subsequence.
The embedding matrix of the power basis is Vandermonde and invertible, so \(t'-1\) independent evaluation rows suffice.
Their signed minors give one common projective representative of \(c\).
At a place in a splitting field each row contributes at most \(\max(1,|z'|_v)^X\) for its conjugate \(z'\).
The determinant costs at most \((t'-1)!\) at infinity and the coefficient sum costs a further factor \(t'\) there.
Summing with absolute weights gives \(h_1(c)\le\log(t'!)+(t'-1)Xh(z)=o(\log D)\).

Minimality excludes a proper zero subsum and also excludes a multiple root, since vanishing of the derivative would put the nonproportional vector \((m_jc_j)_j\) in the same one-dimensional kernel.
Writing the polynomial as \(P(T^g)\) gives a simple nontorsion root \(\beta=z^g\) of \(P\), with the same term values and primitive exponent list of width \(N=X/g\).
Its relative degree gives \(D\le N\), and the height lower bound gives \(N\le X=o(D(\log D)^5)\).
In particular \(\log N\sim\log X\sim\log D\) and \(D\gg N/(\log N)^5\).

### From ramification to the common plane

C944 v5 applies with \(t=t'\), root \(\beta\), width \(N\), coefficients \(c\), base \(K\) and \(d=D\).
The bounds on the base, degree and coefficient height give all of its (1), and the error in its (2) is \(o(\log N)\).
Since \(K(\beta)=K(z)=L\), the resulting bound on \(\delta_L-\delta_K\) applies to the field generated by \(z\).
For the monic minimum \(H\) of \(z\), the integral power lattice lies in the maximal order at each finite place, and the local index enters its discriminant as a square.
With \(e=[K:\mathbb Q]\) the finite weights and the tower formula give
\[
 D_K(H)\ \ge\ e^{-1}\log\mathrm N_{K/\mathbb Q}\mathfrak d_{L/K}
 =D(\delta_L-\delta_K)\ \ge\ (1-o(1))D\log D .
\]
This transfers the field estimate without identifying the two polynomial discriminants.

The equation at \(z\) has span \(X=D^{1+o(1)}\) and no proper zero subsum.
In C944 v4 the size parameter is \(D\) and every nonzero power has relative degree \(D\), excluding rank one.
After taking its subsequence, the rows have full affine rank and their pairing with \(w\) recovers the original exponents \(m_j\).
For \(w=Uv\) the lift \(z^v\) has the original term values under \(F_U\).
The factor \(G\) through this lift has \(X/C_{r,t'}\le w_G(v)\le X\) and irreducible pullbacks on every full-rank lattice containing \(v\).
Its support differences are \(D^{o(1)}\) in size and \(\nu(v)\ge D^{\rho/2}\).
These are the simultaneous plane hypotheses with varying \(K\).
The choice \(\rho'=\min(\rho/4,1/(8r))\) and \(\gamma=\rho'/(200(A_r+1))\) satisfies the strict bound of ND26 Theorem 6.1.

Write \(v=u+Bp\) for the plane columns and \(\delta=\gamma/(4r)\).
Separation by \(u\) at \(q=1\) preserves the entire coefficient list of the parent after the monomial shift, giving \(h_1(J)=h_1(c)\).
A factor of the removed content vanishing at \(z\) would make \(J(z,y)\) identically zero.
The distinct groups in \(y\), at least two by full rank and \(p\ne0\), would then give proper zero subsums.
Thus \(J_0(z,z^B)=0\), and \(H\) divides the nonzero specialization in \(K[T]\).
Removing content preserves the positive \(y\)-degree and leaves neither variable dividing \(J_0\).
On each cover the coefficient multipliers are units in \(K[x^{\pm1}]\), so primitivity promotes irreducibility over \(K(x)\) to Laurent irreducibility over \(K\).

The width error \(|B\deg_y J_0-w_G(v)|\le L_x=o(X)\) gives \(N_4=B\deg_y J_0\asymp_s X\).
For the fixed \(\sigma=\delta/2\), the bound \(L_x\le BD^{-2\delta+o(1)}\) implies \(1\le L_x\le BN_4^{-\sigma}\).
The single plane covers every \(q\le\lfloor N_4^{\sigma/1000}\rfloor\) since \(N_4=D^{1+o(1)}\) and the available range extends to \(D^\delta\).
The residue is \(B\bmod q\) throughout.
Now C944 v2 takes \((G,G_0,L,N,d)=(J,J_0,L_x,N_4,D)\), with \(1\le\deg_y J_0\le\deg_y J\) and squarefree \(H\) with \(H(0)\ne0\).
The height of the parent is \(o(\log N_4)\) and the discriminant lower bound is \((1-o(1))D\log N_4\) because \(\log N_4\sim\log D\).
Thus \(D/N_4\to1\), forcing \(Xh(z)\ll_s Dh(z)=\mu/e\to0\) in contradiction to (6).
The subsequence-dependent positive exponent \(\sigma\) suffices to contradict every proposed sequence of failures.

### Field of the ratios and ordered gaps

The joint field of the ratios is separable of degree \(b'\le b\) over \(\mathcal A\).
Multiplying the normalized Laurent polynomial over its embeddings gives coefficients in \(\mathcal A\).
The identity factor guarantees vanishing at \(\alpha\) irrespective of relations between the root and coefficient fields.
Each extreme term is a unique product with nonzero coefficient, so the resulting span is exactly \(b'W\) and the number of terms is between two and \(s^b\).
Applying the abelian bound and dividing by \(b'\) gives \(Y=Wh(\alpha)\gg_{s,b}\log D\).
Since \(W/l=Y/h(z)\ll YD(\log D)^4\), the additional logarithmic cost is \(O(1+\log Y+\log\log D)=O_{s,b}(Y)\) on the tail.

When no proper subsum vanishes, \(U_j=\sum_{i>j}a_i\alpha^{n_i-n_{j+1}}\) is nonzero for every \(1\le j<t\).
At places with \(|\alpha|_v\le1\) the displayed expression bounds its modulus by \(A_v(a)\).
At the other places the negative lower sum bounds it by \(A_v(a)|\alpha|_v^{-(n_{j+1}-n_j)}\).
The product formula in a common number field gives \((n_{j+1}-n_j)h(\alpha)\le h_1(a)\).
Summing yields \(Wh(\alpha)\le(t-1)(h_{\rm pr}(a)+\log s)\).
Uniform growth of \(D\) as \(\mu\to0\) absorbs the fixed additive term after shrinking the threshold.
A minimal vanishing sublist retains the ratio degree bound by division in the same field and can only decrease each local maximum.
Applying (2) to that sublist recovers the \(\log D\) bound for the full vector, and a common smaller constant works throughout (1) and (2).

The bounded-height gap follows for the specified nontorsion roots by contradiction with \(D\to\infty\).
Full preservation of rational degree forces \(l=1\) by the degree of \(\alpha\) over \(L\), and \(d=eD\) gives \(\log d\sim\log D\).
For a shrinking strict record the minimum is eventually an irreducible unit polynomial by strict decrease and additivity.
A proper power subfield would give a relative norm of smaller degree and positive measure at most \(\mu\), since all extensions of a given embedding have equal root modulus and each image of the norm is counted with the same multiplicity.
This contradicts strict decrease.
For a primitive integer vector the finite maxima are one, so exponentiating the projective estimate with \(b=1\) gives the asserted power of \(d\).

### Source evidence and limits

The cited local evidence matches the direct normalization, height and discriminant uses.
Smy08, arXiv math/0701397v2, supplies the total measure convention.
The AD07 ESI preprint estimate is used with the absolute constant justified in the rational-base passage through the auxiliary quadratic field, avoiding the exceptional discriminant-one substitution.
I relied on the recorded acceptance of Theorem 1.3 and checked the degree comparison in that passage.
For ND26, Hexagon 2612.05226v1, the local comparison (4.4) on p. 22 and the tower identity on p. 38 hold field by field.
The fixed-field, bounded-height theorem on p. 21 alone would leave the varying-field step unsupported.
The separate hypothesis from C944 v2 allows varying fields and sublogarithmic parent height.
I used only the geometric assertion and constructions of v4, independently of its conditional rational application.

I checked the cited literature review scopes against these uses, including the simultaneous choices on p. 37 and the qualification on the Witt input to the asymmetric estimate.
The Ser26 specialization at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` relies on a mathematical transcription, release correspondence and reported external kernel checks.
The export reference traversal supplies no type check.
I used local inspection records and did not re-audit the original source proofs, compile formal code or repeat external verification.
I found no missing direct source identification for the synthesis within this scope.
This intermediate review makes no adoption or Task decision.
The argument keeps \(s,b\) fixed and gives no procedure to extract such relations with bounded height from arbitrary integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Aim of v6](../../claims/Yin_C_G0944_v6.md#origin) | I checked which constructions the synthesis takes as inputs. |
| [Finding](#finding) | [C944 v6](../../claims/Yin_C_G0944_v6.md#statement) | I checked both quantified inequalities, the stronger subsum conclusion, torsion invariance of the bounds on the data and the stated consequences. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0944_v6.md#compression) | I checked the minimizing power, the intersection with the abelian closure, every remaining power field, the measure and both discriminant bounds. |
| [Finding](#finding) | [Fibre means](../../claims/Yin_C_G0944_v6.md#relative) | I checked the averaged discriminant, the ordered pair cost, simultaneous phase control and reversal outside the disc. |
| [Finding](#finding) | [Minimal dependence](../../claims/Yin_C_G0944_v6.md#dependence) | I checked residue classes, rank over both fields, the projective minor estimate, simplicity and the two exponent scales. |
| [Finding](#finding) | [Discriminant and plane](../../claims/Yin_C_G0944_v6.md#plane) | I checked the substitutions into v5, v4 and v2, including the return to the minimum of the compressed root before the gcd reduction. |
| [Finding](#finding) | [Coefficient bounds](../../claims/Yin_C_G0944_v6.md#coefficients) | I checked the field norm, the two extreme terms, logarithmic growth, ordered gaps and transfer from a minimal subsum. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0944_v6.md#limits) | I checked where the fixed term and degree bounds enter the conclusion. |
| [Finding](#finding) | [C345 v775](../../claims/Yin_C_G0345_v775.md#compression) | I checked (3) at a minimizing power and the preservation of the abelian intersection. |
| [Finding](#finding) | [C944 v1](../../claims/Yin_C_G0944_v1.md#fields) | I checked the general rational basis estimate (3) for the powers of the compressed unit. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the folding inequality and logarithm expansion with the damping parameter of v6. |
| [Finding](#finding) | [C345 v1000](../../claims/Yin_C_G0345_v1000.md#rows) | I checked the local determinant estimate for the common vector of signed minors over a splitting field. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked degree preservation at strict records by the norm and the multiplicity of its conjugate images. |
| [Finding](#finding) | [C944 v5](../../claims/Yin_C_G0944_v5.md#statement) | I matched every hypothesis of (1) at the primitive width and applied (2) to the common relative field. |
| [Finding](#finding) | [C944 v4 width](../../claims/Yin_C_G0944_v4.md#statement) | I checked the use of (1) for the lifted equation and its factor through the chosen point. |
| [Finding](#finding) | [C944 v4 coordinates](../../claims/Yin_C_G0944_v4.md#coordinates) | I matched the fixed term count and original compressed span in (6) and checked the rank exclusion. |
| [Finding](#finding) | [C944 v4 lattice](../../claims/Yin_C_G0944_v4.md#lattice) | I checked the lift in (7), the width in its actual direction and the quantifier over full-rank lattices. |
| [Finding](#finding) | [C944 v4 plane](../../claims/Yin_C_G0944_v4.md#plane) | I checked the common plane, removal of content, cover primitivity, coefficient list and size conversion in (8)–(10). |
| [Finding](#finding) | [C944 v2](../../claims/Yin_C_G0944_v2.md#statement) | I checked the divisor, cover range, varying field, parent height and finite discriminant hypotheses for asymptotic degree recovery. |
| [Finding](#finding) | [C944 v2 normalization](../../claims/Yin_C_G0944_v2.md#local) | I compared the relative discriminant identity in (2) with the normalization used at the original compressed width. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the positive leading coefficient, absolute weights and total logarithmic measure convention. |
| [Finding](#finding) | [AD07 Theorem 1.3](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the logarithmic exponents and the condition on the discriminant of the auxiliary base. |
| [Finding](#finding) | [AD07 rational base](../literature/AD07/Yin_U001.md#rational-base) | I checked the constant loss under quadratic base change and the relative degree in the application to the compressed unit. |
| [Finding](#finding) | [ND26 U003 conventions](../literature/ND26/Yin_U003.md#nd26-u003-statement) | I compared the height and finite discriminant definitions and the field and height restrictions of Theorem 4.1. |
| [Finding](#finding) | [ND26 U003 local comparison](../literature/ND26/Yin_U003.md#nd26-u003-local) | I checked the index direction and the denominator in (4.4) for the minimum of the compressed unit. |
| [Finding](#finding) | [ND26 U003 tower](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative degree multiplier on both logarithms in (7.1). |
| [Finding](#finding) | [ND26 U004 constants](../literature/ND26/Yin_U004.md#nd26-u004-bertini) | I compared the recurrence for the constants used to choose the plane exponents. |
| [Finding](#finding) | [ND26 U004 simultaneous plane](../literature/ND26/Yin_U004.md#nd26-u004-plane) | I checked the dependence on the dimension, the direction and the varying coefficient field in Theorem 6.1. |
| [Finding](#finding) | [ND26 U004 covers](../literature/ND26/Yin_U004.md#nd26-u004-covers) | I checked the lattice condition for the direction and the common choice of columns over the whole cover range. |
| [Finding](#finding) | [ND26 U004 qualifications](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | I checked the stated limits of the supporting geometric inspection. |
| [Finding](#finding) | [ND26 review scope](../literature/ND26/readme.md#independent) | I identified the fixed source reviews and their separate roles in the stated qualifications. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the limits of the two-step transcription, the reported external checks and the export traversal. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the qualification on the Witt specialization and its dependence on the reported verification. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the scope of the asymmetric estimate over arbitrary number fields used within the v5 hypothesis. |
| [Finding](#finding) | [R2340 v1](Yin_R_G2340_v1.md#finding) | I checked the fixed-field scope of the earlier ramification argument and the closed-disc qualification. |
| [Finding](#finding) | [R2338 v1](Yin_R_G2338_v1.md#finding) | I compared the source finding on (4.4) and (7.1) with the field discriminant comparison in v6. |
| [Finding](#finding) | [R2339 v1](Yin_R_G2339_v1.md#finding) | I checked the source finding on simultaneous covers over varying fields and its geometric evidence limits. |
| [Finding](#finding) | [R2341 v1](Yin_R_G2341_v1.md#finding) | I checked the scope of the fixed-polynomial assembly as context for the use of the common plane. |
