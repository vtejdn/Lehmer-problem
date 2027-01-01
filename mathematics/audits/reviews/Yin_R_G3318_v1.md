---
author: Yin
---

# Absolute heights and repeated factors under monomial maps

## Finding

At 2027-01-01T13:10 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1028 v9](../../claims/Yin_C_G1028_v9.md#statement) with SHA-256 `643E2B47D44BEBC0F163AEC24DC275A908786ADE8BD8F09DC3C8D013C6D920A5`.
I was the delegated Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the applicable input decisions, their selected findings and the cited source inspections at the scopes below.
I received no proposer discussion or defense.

I found no mathematical gap in (A), (B), (5), the two pole implications, the direction bounds or the parameter estimates.
The conclusion concerns the stated intermediate comparison over algebraic coefficients.
The comparison permits nontorsion translating constants of arbitrarily small positive height and gives no conclusion about residues or orders after reduction.
This finding makes no Task assessment.

### Heights and injections

For a field extension, the valuation minimum scales by the relative ramification index and the log norm by the residue degree.
The sum of the products of these two indices over the primes above a given prime is the extension degree, which is also the number of extensions of each complex embedding.
The product formula therefore cancels scalar changes with exactly the indicated minus sign in \(\nu\).
Dividing locally by a coefficient of minimal order gives nonzero reductions whose product stays nonzero.
This proves finite additivity even with denominators.
At infinity, iterating the circle formula bounds the average below by the mean log modulus of one fixed extreme coefficient.
Inductively the leading coefficient vanishes only on a null set and has integrable logarithm, so bounded positive parts give integrable negative parts.
The finite term dominates the negative of that extreme coefficient mean by the product formula.
Thus \(0\le\mathcal H\le\lambda\), with additivity for \(\mathcal H\) and subadditivity for \(\lambda\).
Factoring into linear terms in a common field gives the stated root heights, with torsion roots contributing zero.

An exponent injection preserves the coefficients and Haar probability by the character test.
Euclidean elimination reduces it to basis changes, extra variables and powers.
Width additivity excludes a new factorization from an unused variable.
For powering, primitivity excludes new factors in the coefficient ring and separability gives disjoint simple preimages of distinct nonzero roots over an algebraic closure of its fraction field.
This proves the radical identity even when the image lattice is unsaturated.
In the cyclic step equality of weights forces \(g\mid j-j'\), hence equality of the two exponent pairs since every divisor has \(Y\)-width at most \(M<g\).
This preserves finite terms and handles \(M=0\) by injection after a shift, including the possible case \(a=0\).

### The leading coefficient and the two sides of the cyclic estimate

For \(q>0\), restricting the coefficient list cannot decrease the minimum order at any prime, so \(\nu(A_1)\le\nu(Q_1)\).
Consequently \(h_0\ge\mathcal H(A_1)\ge0\), and the circle formula gives \(\langle\log^+|y|\rangle=h-h_0\).
The grid \(t^g=X\) exhausts \(Y^g=X^a\) once via \(Y=t^a\), also for negative \(a\).
Its log product contains \(+g\log|A_1|\), so moving this term gives \(\langle u\rangle=g(h_*-h_0)\).
The common finite term is \(\nu(Q_1)\) in both differences.
Subtracting the signed sum from twice the positive part bound gives
\[
 \langle |u|\rangle\le 2q\log 2+2gh-gh_0-gh_* .
\]
Both discarded terms are nonpositive after averaging.
For example \(Q_1=Y-1/2\) gives \(h_0=\log 2\) even though \(m(A_1)=0\).
The pointwise inequalities
\[
 \tfrac12\le\max(1,|T|)/|T-1|\le1+|T-1|^{-1}
\]
give (7), in particular the lower bound \(-q\log 2\) directly by the triangle inequality.

The end coefficients, discriminant and nonzero specialization exclude null sets of parameters and then only finitely many base points.
Local analytic branches make the symmetric sums measurable.
The Sylvester rows give \(d_1=gN+q|a|\) as an upper bound in \(X\) and the root product gives degree \(q\) in \(U\).
If \(L(X,0)\) vanished identically in \(X\), the grid identity would force \(Q_1^*\) to vanish identically.
On the circle the conjugate root equals \(r^2/U\) or \(e^{-2i\phi}U\) on the respective levels.
At a regular \(X_0\) the two degree-\(q\) polynomials have only nonzero roots, so only finitely many products or quotients can make either level resultant identically zero.
Each remaining resultant has at most \(2qd_1\) base zeros and there are at most \(q\) branches over each.
Summing nonnegative changes of variable on monotone intervals counts all angular translates, while constant pieces have zero variation.
The bounds are uniform before averaging even though exceptional levels can vary with the parameters.
Concavity bounds \(q^{-1}\langle\log^+|\dot W'/W'|\rangle\) in (8) by
\[
 \log(1+Cqd_1)+2\log(1+2\log 2+2gh/q)\ll\log B'+h
\]
since \(qd_1\le (B')^3\).

Only terms differentiating each of the \(e\) copies once survive modulo \(Q_1\).
Distinct weights exclude divisibility of \(\Delta Q_1\) by \(Q_1\), so the resultant is nonzero before specialization.
Its degrees \(r,q\) in the two coefficient lists and the integral differentiation multipliers give \(\nu(\mathcal R)\le r\nu(Q_1)+q\nu(f)\).
The product formula for the resultant contributes \(+r\log|A_1|\) to its logarithm.
Writing \(L_f=\mathbb E_\sigma\log\ell(f^\sigma)\), I obtain
\[
 \langle\log|G_\sigma'|\rangle
 \ge -\nu(\mathcal R)-r\mathbb E_\sigma m(A_1^\sigma)-qL_f
 \ge -r h_0-q\lambda(f).
\]
Here the first inequality uses \(\mathcal H(\mathcal R)\ge0\) over all variables.
The normalized coefficient length is at most \((B')^{2e}\), so subtracting this signed lower bound from the positive part estimate gives
\[
 \langle\log^-|G_\sigma'|\rangle
 \le 2eq\log B'+q\lambda(f)+Mh+(r-M)h_0 .
\]
The last term is nonpositive, proving (9) and integrability.

Differentiating \(Q_1(X,y)=0\) gives \(XQ_{1,X}/Q_{1,Y}=i\dot y\) with the free variables fixed.
The two factorials cancel and \(ig\dot y+ay=iy\dot T/T\).
For \(|W'|\le1/2\), the loss from \(|T|^{-e}\max(1,|y|)^M\) is at most \(2^e(3/2)\le4^e\) since \(M<g\).
Using \(\dot T=W'(\dot W'/W')\) and \(|y^e\partial_Y^e f_\sigma'|\le M^e\max(1,|y|)^M\) then bounds \(|G_\sigma'|\) by \((4M|W'|\,|\dot W'/W'|)^e\).
On the other region \(e\log^-|W'|\le e\log 2\).
Thus the derivative bound introduces \(eqh\le Mh\).
Weighting the upper estimate by \(e_A/e\) uses
\[
 \sum (e_A/e)q\le\sum e_Aq\le M,\qquad
 \sum (e_A/e)h\le\sum eh\le\mathcal H(f)\le\lambda(f).
\]
Weighting the lower estimate in (7) by \(e_A\) costs at most \(M\log 2\).
This proves (B) with no factor for field degree, orbit size or number of components.

### Repeated roots and the norm

Noncollision preserves the coefficient lists over \(\mathscr R\) of the shifted \(Q_i\), hence their primitivity and positive projected widths.
The content in the free variables cancels between the radicals.
Separability and the coprimality identities over \(E(X)\) and \(E(Y)\) exclude repeated or common components after scalar extension.
At \(\beta\ne0\) the radical before substitution contributes \(\sum_i h_i(\beta)\) and the radical after substitution contributes one whenever this sum is positive.
The empty excess gives a unit.

For the other cases, the first derivative loses exactly one copy of each \(Q_i\) in the gcd, including every factor in \(X\) alone.
Removing the full content and the remaining powers therefore excludes a common vertical line.
After substitution \(t\,d/dt-w_0\) loses at most one order at \(\beta\), so division leaves at least \(\sum_i e_i h_i(\beta)-1-\sum_i(e_i-1)h_i(\beta)=u_\beta\) at each contributing root.
The kernel multiplier has degree below \(h_1\) since \(\deg_Y f_1=M-h_1\) and \(\deg_Y G_2\le M-h_1\).
Thus the rank is \(q_1=2M-h_1\), also for the original matrix by injectivity of multiplication by \(B_1\).

Modulo \(X-x\) the target retains one evaluation at each contributing root over \(x\) since \(t^g-x\) has simple roots there.
Their \(a\)-th powers are distinct by coprimality.
At least one specialized quotient is nonzero, bounding their number by \(M-h_1\), so interpolation works with degrees below \(q_1\).
A nonzero remaining quotient would survive reduction at some eigenvalue of \(X\).
This gives surjectivity onto the full quotient by \(H\).
Diagonalization over \(k_1[X]\) identifies the monic product of the diagonal entries with the characteristic polynomial on the cokernel.
It divides all maximal minors and is divisible by the characteristic polynomial on the quotient.
Triangularity of \(t^g\) at each root adds all the exponents \(u_\beta\) over the same \(x\).
The intermediate dimension \(q_1\) transfers divisibility to every original minor of this order, at least one of which is nonzero.

For \(H\) of degree \(d\) with leading coefficient \(c_d\), its norm is
\[
 (-1)^{d(g+1)}c_d^g\prod_\beta(X-\beta^g)^{u_\beta}
\]
over the contributing roots.
Primitivity survives because modulo each prime element of \(\mathscr R\) the nonzero reduction acts injectively in the algebra embedded by \(X=t^g\), using distinct exponent classes modulo \(g\).
Division over \(E\) and multiplicativity of content thus retain the leading coefficient in \(\mathscr R[X]\).
Powering and rotation preserve the archimedean means and finite maxima, giving \(g\mathcal H(H)\) for the norm height.
The minor length is bounded by the product of column sums, and its finite valuation minima are at least \(q_1\) times those of \(f\).
The shifted weights lie in \([0,D_*]\), so \(q_1\le2M\) gives (5) without a factorial cost.

### Uniformity through the quotient

After \(j\) choices, reverse rounding gives a representative of norm at most \(B\sqrt{1+j/4}\le R_*\) for each kernel vector of projected length at most \(B\).
Minimality makes the chosen projection primitive on its line.
Induction gives saturation, the same choices for every compatible kernel and \(D\le B^l\).
Every original support difference in such a kernel already belongs to \(\Lambda\) since \(W\le B\).
Consequently all intermediate full products retain the final coefficient list after any initial cancellations.
They are nonzero with \(\lambda\le J\), so all transported divisors are nonzero.
The identical construction applies to each simultaneous integral row with image log length at most \(J\), with zero images discarded consistently.

The projected lattice has volume \(D_I/D=T^h\) by basis extension.
The Euclidean minimum bound in its span and in the dual of reciprocal volume gives \(T\ge B/\sqrt h\) and \(\|v\|_2\le\sqrt h/T\).
The integral functional cuts the rank by one and preserves saturation.
For a row basis matrix \(P\) of \(I\), \(v=P^{\mathsf T}(PP^{\mathsf T})^{-1}Pv\) with \(Pv\) integral, so \(g\le D_I^2\) suffices.
Extending the saturated basis gives the integral lift \(b\).
Reduction by at most \(n\) complementary minor vectors of norm at most \(\sqrt n D_I\) gives the claimed bound on \(b\).
The complement coordinates cut out \(I\) on integer points, and the other coordinates restrict there to \(v,gv\).
The kernels are therefore \(I'\) before the cyclic map and \(I\) after it.

Since \(D_I\le(B\xi)^n\), the width bounds and \(g\le D_I^2\) give
\[
 M/g\le hW/(B\xi)<1,\qquad
 \log B'+\log(1+D_*)\ll n\big(\log(2nWB)+\log\xi\big).
\]
Using \((1+\log\xi)/\xi\le1\), the combined cost per step is at most an absolute multiple of
\[
 \frac{n^2W(1+J)\log(2nWB)}{B}
 \ll \frac{\eta(1+\log C_0)}{C_0 n^4 L_0^3}.
\]
As \(L_0\ge\log4\), one absolute \(C_0\) makes this at most \(\eta/(3n)\).
At most \(n\) steps give error \(\eta/3\) for any transported divisor.
Applying (B) to each current radical and (5) to its excess gives the same bound between the initial and final radical heights.
Applying the divisor estimate to the initial radical itself then costs at most \(2\eta/3\) in total.
Every image factor comes from a parent, so the final radical divides the transported radical and the excess height is nonnegative.
This also handles an empty flag and a trivial quotient.

### Poles, widths and the source of the lower bound

At a nontorsion root of multiplicity \(j\) in \(A_w\), absence of a second parent would give pole order \(j\operatorname{ord}_A D_0\) and covering order \(j\operatorname{ord}_A Q\) because \(Q\mid W_1\).
The latter is zero in the first case and strictly smaller in the second.
Hence the transported radical has order at least \(j+1\), leaving at least \(j\) after division.
The one-variable root heights and (A) give (10), even if all the roots are torsion.

Complementary minors span the real dual and have coordinates bounded by \(D\) by expansion of the Gram determinant.
A nonunit factor consequently has some positive integral width \(b\le Z\).
For rank \(r\ge2\) the restriction to its difference lattice is integral and nonconstant, and a factorization there would persist under inclusion.
C955 v1 (2) applies directly to the single absolutely irreducible factor.
I checked the source of this bound in C955 v1.
Writing \(q=p^r\) there, the \(q\) distinct translates give a nonzero discriminant of a product of degree \(qb\).
The squared pairwise resultants supply \(q(q-1)b\) factors of \(1-\zeta_p\) after local normalization.
The squared Vandermonde estimate at infinity and the normalized log norm \(\log p/(p-1)\) give
\[
 2(q-1/b)\mathcal H(A)\ge (q-1)\log p/(p-1)-\log(qb).
\]
For a prime \(4p_0<p<8p_0\) the losses \(r\log p\) and \(\log b\) are each at most \(p^{r-1}\log p/4\), giving \(\log p_0/(32p_0)\).
With \(L_Z=\log(2+Z)\ge\log 3\), Erd32 gives a prime \(\lceil2L_Z\rceil<p_1\le 2\lceil2L_Z\rceil\).
It meets the threshold since \(p_1^{r-1}\log p_1\ge2L_Z\log2>\log b\).
Thus \(p_0\le6L_Z\), and \(\log2/(192L_Z)>2\eta\) excludes this rank.

In rank one, factorization along the primitive generator gives the binomial.
Each coset sum vanishes at \(c\ne0\), so one fixed support point has a partner defining the direction.
This gives at most \(s-1\) directions and width additivity counts at most \(Z\) copies in each.
The diameter of \(V_0\) is at most \(W\) by the same additivity in every unit direction.
Thus the partner difference survives under every compatible map and bounds the nonzero integral image of \(\gamma\) by the span in (4).

As a boundary check take \(U_0=Y-2\), \(V_0=X-2^{1/m}\), \(W_0=Q=1\) and \(w=(1,m)\) for positive integers \(m\).
The image denominator divides \(t^m-2\).
The diameter is bounded by \(\sqrt2\) and the image has \(\lambda\le2\log3\) by subadditivity, so one can fix \(W,J\), choose small \(\eta\) satisfying (2) for \(D=1\), then take \(m>R_*\).
The kernel has no nonzero tested vector, and the disappearing factor has height \((\log 2)/m>0\).

Finally the three box diameters add to at most \(6\sqrt n R\), and at each embedding length costs at most the support size times the coefficient maximum.
With the stated growth assumptions \(\log W=O(k+\log n)\), \(L_0=O(\log x)\) and \(\log B,\log R_*=O(\log x)\).
Then \(D\le B^n\) gives both final bounds of order \(O(n\log x)=x^{o(1)}\), so \(\eta\log(2+Z)\to0\).

### Source evidence and limits

I found the recorded source evidence sufficient for the uses below.
I accepted the stated inputs through the local inspections and checked their applicability without re-auditing the original publications.
Den09 supplies the convention and Hay59 supplies the centered formula after removal of zeros at zero, including the boundary case.
The resultant identity is made explicit locally from the JT26 convention.
The Hen02 proof and the central binomial estimates of Erd32 remain outside the cited inspections.
The earlier project findings served to check the scope of the inputs after the independent reconstruction.
The rational row minima give a lower estimate for common pole orders, and the coverage hypotheses in this candidate are explicit assumptions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v9.md#statement) | I checked all map and divisor quantifiers, simultaneous rows, both coverage hypotheses and the size condition. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v9.md#origin) | I distinguished the rational row motivation from the actual pole hypotheses. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G1028_v9.md#heights) | I checked field extension, scalar invariance, additivity, logarithmic integrability and the root formula. |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G1028_v9.md#injections) | I verified preservation of height, coprimality and geometric squarefreeness. |
| [Finding](#finding) | [Cyclic substitution](../../claims/Yin_C_G1028_v9.md#cyclic) | I checked the width restriction, signed exponents, noncollision and the zero width case of (B) and (5). |
| [Finding](#finding) | [Branch integrals](../../claims/Yin_C_G1028_v9.md#branches) | I checked the grid, both signs in (7), the conjugate level counts and the normalized concavity estimate. |
| [Finding](#finding) | [Differentiated resultant](../../claims/Yin_C_G1028_v9.md#resultant) | I verified nonvanishing, all leading coefficient terms, (9) and the two multiplicity sums. |
| [Finding](#finding) | [Excess multiplicity](../../claims/Yin_C_G1028_v9.md#minor) | I checked full gcd division, the rank, surjectivity and all local powers in each maximal minor. |
| [Finding](#finding) | [Norm height](../../claims/Yin_C_G1028_v9.md#norm) | I checked primitive divisibility and the determinant bound at every place. |
| [Finding](#finding) | [Lattice flag](../../claims/Yin_C_G1028_v9.md#flag) | I verified the two kernels and the absolute error per step including its dependence on dimension. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G1028_v9.md#sum) | I checked both comparisons of radicals and the divisibility in (A). |
| [Finding](#finding) | [Pole orders](../../claims/Yin_C_G1028_v9.md#poles) | I verified the second parent argument for both hypotheses and the root height bound in (10). |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G1028_v9.md#directions) | I checked the lower bound in rank at least two, the primitive direction, the counts and (4). |
| [Finding](#finding) | [Box parameters](../../claims/Yin_C_G1028_v9.md#size) | I checked the height budget, asymptotics, eventual strict inequality and limits on the conclusions. |
| [Finding](#finding) | [C904 v275 local degrees](../../claims/Yin_C_G0904_v275.md#layers) | I checked (16) and the local degree count used for the normalized finite sum. |
| [Finding](#finding) | [C904 v309 coefficients](../../claims/Yin_C_G0904_v309.md#statement) | I checked the projective coefficient maximum at infinity and the matching finite convention. |
| [Finding](#finding) | [C904 v309 row orders](../../claims/Yin_C_G0904_v309.md#minima) | I checked the lower implication in (9) as motivation for the pole hypothesis. |
| [Finding](#finding) | [C147 v302 grid](../../claims/Yin_C_G0147_v302.md#fiber) | I checked the product over all preimages of a point on the base circle. |
| [Finding](#finding) | [C147 v302 variation](../../claims/Yin_C_G0147_v302.md#logder) | I checked the monotone intervals, radial weight and angular translates. |
| [Finding](#finding) | [C147 v302 derivatives](../../claims/Yin_C_G0147_v302.md#direction) | I checked the product rule and equality of the two factorials at a repeated component. |
| [Finding](#finding) | [C147 v305 comparison](../../claims/Yin_C_G0147_v305.md#statement) | I checked the integral comparison that motivates (B) and its width conditions. |
| [Finding](#finding) | [C147 v305 averages](../../claims/Yin_C_G0147_v305.md#averages) | I checked the exceptional sets and the free variable integrals before introducing finite terms. |
| [Finding](#finding) | [C147 v305 levels](../../claims/Yin_C_G0147_v305.md#variation) | I checked conjugation of coefficients in the level tests for complex fibers. |
| [Finding](#finding) | [C147 v305 elimination](../../claims/Yin_C_G0147_v305.md#resultant) | I checked how the unspecialized resultant and its positive part enter the absolute height argument. |
| [Finding](#finding) | [C147 v306 projection](../../claims/Yin_C_G0147_v306.md#statement) | I checked the excess for truncation at one copy of each parent. |
| [Finding](#finding) | [C147 v306 division](../../claims/Yin_C_G0147_v306.md#geometric) | I checked the division including factors in the base variable and the content. |
| [Finding](#finding) | [C147 v306 interpolation](../../claims/Yin_C_G0147_v306.md#minor) | I checked interpolation over each powered value and multiplicities on the quotient. |
| [Finding](#finding) | [C147 v306 norm](../../claims/Yin_C_G0147_v306.md#norm) | I checked descent of primitive divisibility and the column estimate on original entries. |
| [Finding](#finding) | [C147 v307 powering](../../claims/Yin_C_G0147_v307.md#injective) | I checked the reduction of injections to powering and independent extra variables. |
| [Finding](#finding) | [C147 v307 lattice](../../claims/Yin_C_G0147_v307.md#lattice) | I checked the denominator obtained from the Gram matrix and the complementary minor vectors. |
| [Finding](#finding) | [C147 v307 lifts](../../claims/Yin_C_G0147_v307.md#step) | I checked both injections for the step with exponent pair \((g,-1)\). |
| [Finding](#finding) | [C147 v308 lists](../../claims/Yin_C_G0147_v308.md#statement) | I checked (1) and the common data for all remaining integral rows. |
| [Finding](#finding) | [C147 v308 projected minima](../../claims/Yin_C_G0147_v308.md#greedy) | I checked reverse rounding, the tie rule, saturation and cancellation on the original supports. |
| [Finding](#finding) | [C147 v308 relative flag](../../claims/Yin_C_G0147_v308.md#relative) | I checked the projected covolume and the uniform control of the scale parameter. |
| [Finding](#finding) | [C147 v308 functionals](../../claims/Yin_C_G0147_v308.md#directions) | I checked the spanning functionals of bounded Euclidean length on the common quotient. |
| [Finding](#finding) | [C955 v1 height](../../claims/Yin_C_G0955_v1.md#height) | I verified the identical finite term and embedding average. |
| [Finding](#finding) | [C955 v1 directional inequality](../../claims/Yin_C_G0955_v1.md#statement) | I checked (2) for a single geometric irreducible in its difference lattice. |
| [Finding](#finding) | [C955 v1 translates](../../claims/Yin_C_G0955_v1.md#fibers) | I checked that distinct translated primes remain distinct after localization. |
| [Finding](#finding) | [C955 v1 finite discriminant](../../claims/Yin_C_G0955_v1.md#finite) | I checked the paired Sylvester rows, multiplicities and normalization of the cyclotomic norm. |
| [Finding](#finding) | [C955 v1 archimedean estimate](../../claims/Yin_C_G0955_v1.md#infinite) | I checked the squared determinant estimate and its integration for (1). |
| [Finding](#finding) | [C955 v1 prime choice](../../claims/Yin_C_G0955_v1.md#rates) | I checked the derivation of the constant in (2) for all ranks at least two. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum and the attribution to the centered Jensen formula. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition inspection of Part I, Section 1.2, pages 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [BGH21 places](../literature/BGH21/Yin_U001.md#normalization) | I checked integer ideal orders and absolute norms in arXiv 2108.09857v5, Section 2, page 4. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the recorded statement and proof of Lemma III.6.11, pages 162–163, for the unique factorization domains used here. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient power in the local account of arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | I checked the Euclidean specialization of Theorem 1.3, arXiv math/0204158v1, page 2, for each lattice in its span. |
| [Finding](#finding) | [Erd32 interval](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the endpoint conventions of the journal edition, Sections 4–5, pages 197–198, in both prime choices. |
| [Finding](#finding) | [R2203 v1](Yin_R_G2203_v1.md#finding) | I compared the local degree and norm calculation for C904 v275. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#finding) | I compared the coefficient normalization and the scope of the common order inequality for C904 v309. |
| [Finding](#finding) | [R2543 v1](Yin_R_G2543_v1.md#finding) | I compared the grid, variation and repeated factor checks for C147 v302. |
| [Finding](#finding) | [R2548 v1](Yin_R_G2548_v1.md#finding) | I compared the free variable and resultant checks for the integral case in C147 v305. |
| [Finding](#finding) | [R2549 v1](Yin_R_G2549_v1.md#finding) | I compared the full division and norm arguments for C147 v306. |
| [Finding](#finding) | [R2551 v1](Yin_R_G2551_v1.md#finding) | I compared the injection and kernel calculations for C147 v307. |
| [Finding](#finding) | [R2552 v1](Yin_R_G2552_v1.md#finding) | I compared the lattice and directional width checks for C147 v308. |
| [Finding](#finding) | [R2441 v1](Yin_R_G2441_v1.md#finding) | I compared the discriminant estimates and prime choice underlying C955 v1 (2). |
