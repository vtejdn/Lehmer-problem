---
author: Yin
---

# Independent review of interpolation prices and the finite list in C147 v256

## Finding

At 2026-12-20T20:31 UTC I found Theorems 1 and 2, the discriminant estimate with its remainder and the stated consequences of [C147 v256](../../claims/Yin_C_G0147_v256.md#statement) mathematically supported.
I found no gap or unresolved mathematical premise at this scope.
I checked the entire working file through line 361 before any subsequent decision, with SHA-256 `B83676C277A37DE74F11596E0826A8463E67DF85F3843FF860BE690C9DBC62CE`.

I reviewed for Sheng Yin in a fresh isolated Codex context outside proof development and repair.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting earlier assessments and review conclusions.
I then compared the selected decisions, original findings, relationships, bindings and recorded source inspections with the uses below.

### Quotient norms and the varying exponents

The budget gives \(M=\lceil aW\rceil-1-\sum_R n_R a t^{(a)}_R\), including the loss of one when \(aW\) is integral.
Thus \(M/a\to w_t>0\), so eventually \(M\ge n\), and \(\deg U+M+1=ad+\lceil aW\rceil\).
The roots of the primitive irreducible \(Q\) are distinct, and the evaluation map on \(L\) is onto by interpolation.
Its kernel consists of the multiples of \(Q\) even if \(U\) already contains that factor.
Multiplication by nonzero \(U\) is injective, so minimizing in the coefficient two-norm gives a positive definite Hermitian quotient form.

The first \(n\) monomials evaluate to the columns of \(Z\).
Projection away from the complex span of the final block preserves real vectors because this block has a real basis.
The projected Gram determinant is therefore \(|\det Z|^2\det B\) in the real volume calculation, with no extra factor for a conjugate pair.
Each shifted copy of \(Q\) contributes a diagonal entry \(c_Q\) in the triangular change of basis, so the volume multiplier is \(c_Q^{M-n+1}\).
Dividing by the last block volume gives (9).

The dual norm of the \(i\)-th coordinate is \(\sqrt{(B^{-1})_{ii}}\), attained in the direction \(B^{-1}e_i\).
Its reciprocal is the least two-norm under that single constraint, hence at least \(p_{\beta_i}(U,M)/\sqrt{\deg U+M+1}\).
Orthogonalizing Gram vectors bounds the determinant by the product of the diagonal entries.
Applied to \(B^{-1}\) this gives the lower bound on \(\sqrt{\det B}\).
Applied to \(B\) it gives the upper bound because each single-node minimizer at allowance \(M-n+1\) times its Lagrange polynomial represents \(e_i\) at allowance \(M\).
The one-norms of those fixed polynomials have product \(K_Q\), independent of \(a\).
For \(n=1\) the Lagrange polynomial is constant and both allowances agree.

In (10) the lower limit uses both the nested interpolation spaces and \(c_Q\ge1\), followed by the infimum and continuity from v249.
For the upper limit the approximation from below gives
\[
 (1-\delta)(W-|t'|_d)\le (1-\delta)(1+\delta^2/2)w_t<w_t.
\]
At every positive coordinate of \(t'\) the limiting exponent left over per \(a\) is \(t_R-(1-\delta)t'_R>0\), and at all other coordinates no copies are required.
Hence the repetitions fit simultaneously with the fixed loss \(h\) for large \(a\).
For each node the repeated interpolant still has value one there.
The residual leading coefficient factor is at most one, and the missing prescribed powers cost at most the indicated sum of log lengths by submultiplicativity.
Taking \(a\to\infty\) before \(\delta\downarrow0\) makes that cost vanish on the fixed finite support.
Continuity also covers zero coordinates.

After multiplication by the prefactor in (9), the two determinant estimates differ from their respective \(P_Q^n\) bounds only by fixed factors, at most \(n-1\) powers of \(c_Q\) and a polynomial loss in \(a\).
This gives (11) on dividing the logarithms by \(a\).
Along the segment of length \(v\) the remaining mass is at least \(w_t-nv>0\).
A subsequence of steps with error bounded away from zero would have a further subsequence with \(j/a\) converging, where the rounded exponents divided by \(a\) converge to the same point as the unrounded ones.
Equation (11) and continuity exclude that error.
The lattice after each copy is exactly the next starting lattice, including its allowance reduced by \(n\).
The sum divided by \(a^2\) is therefore a Riemann sum with limiting value \(n\int_0^v\Phi_Q(t+z e_Q)\,dz\).
The two endpoint limits in v254 (8) give \(V(t)-V(t+v e_Q)\).
The derivative in v255 (11) includes the mass change \(-n\), proving (2) with the right derivative when \(t_Q=0\) and the two-sided derivative when \(t_Q>0\).

### Least solutions and the test at the designated factor

At \(t=r(s)\) the derivative of \(w_t s-V(t)\) in coordinate \(Q\) is \(n_Q(\Phi_Q(r(s))-s)\).
The maximum in v254 (4) gives the required sign and equality at positive coordinates, as in v255 (12).
For \(s>b\) a strict witness exists, and removing content, fixing the sign and increasing the exponent to the exact multiplicity of \(F\) cannot increase either charge.
The normalized cofactor gives \(|v|_d<W\) and \(U_{a_0}(v)=F^{a_0}H_0\).
The constant interpolant works for all \(Q\), including factors of \(H_0\).
At each coordinate of the minimum of \(t,v\), start from the vector retaining that coordinate and decrease only the others.
The nonnegative resultant increments of v249 (4) preserve feasibility.
Its box theorem applies with \(s>h_0\), so the least vector is the strict-height infimum and is dominated by \(t\), also when the initial cofactor has no factors.

The reflected logarithms have mean zero and positive part at most \(\log 2\).
Consequently \(I_{\mu_t}(Q)/n_Q\ge w_t m(Q)/n_Q-D\log 2\), bounding the supremum of prices from above.
The factor \(X\) has zero circle logarithm, so \(p(t)\ge c_t\).
The unique equilibrium measure is conjugation invariant, and the density bound makes all individual integrals finite.
For \(\tau=(P(t)-c_t)/w_t\ge0\), (2) gives \(I_{\rho_t}(Q)\ge-n_Q\tau\), and the definition of \(p_F\) gives the corresponding inequality at \(F\).
Factorization with multiplicities and the nonnegative logarithm of the absolute content give the test for every nonzero integer polynomial.
Thus \(E(\rho_t)\le2\tau\) applies with its full test hypothesis.
Since \(E(\mu_t)=w_t^2 E(\rho_t)\), this proves \(P(t)\ge V(t)/w_t\), and v254 (5) gives the rest of (12).

If \(p(t)<b\), leastness puts every \(r(s)\) below the same finite vector \(t\).
Their monotone limit has remaining mass at least \(w_t\), so continuity for each fixed \(Q\) gives \(p(r_*)\le b\) without interchanging a limit and a supremum.
The domination by \(D\sigma\) and \(D^2\sigma\otimes\sigma\) controls truncation of the single and pair logarithms, respectively, including circle zeros.
This gives continuity of \(c_t\) and \(I_{\mu_t}(F)\) on the finite set of coordinates at positive remaining mass.
In v255 (13), \(W(s-c)\ge C(s)\) and \(C(s)\le(s-b)w\) give \(I_\mu(F)\ge wb\).
The circle mean of \(F^aH\) is at least \(a m(F)\) and at most \(\log\ell(F^aH)\), so \(b\ge m(F)>0\).
Together with \(c_{r(s)}\le s\), these facts give \(p_F(r_*)\le b-w_t b/d<b\).
This strict inequality persists for small positive movements toward \(t\), where convexity gives the uniform bound \((1-\theta)b+\theta p(t)<b\) for every other test.
The resulting contradiction to (12) proves \(p\ge b\), and \(p(r(s))\le s\) gives (3).

Every minimizer likewise dominates all \(r(s)\).
Their union of supports is exactly the set with \(b_Q>b\) by v249 (6), and their remaining masses are bounded below by the remaining mass of any minimizer.
Conversely finite union and positive limiting mass allow passage to the monotone limit on those coordinates.
Each test passes there at \(b\), giving the least minimizer.
No strict witness at \(s=b\) is used.

### The deficit, the list and the count

For \(u=w/(nD)\) one has \(0<u<1\) since \(w\le W<D\).
Reflection keeps \(m(Q)\) including the leading coefficient, gives the uniform probability for a zero root and allows an atom at a circle root.
For each logarithm the change at radius \(e^{-u}\) has mean zero and is bounded below almost everywhere by \(-u/2\).
Its positive part thus has arclength integral at most \(u/2\), so the total increase against \(\rho_t\) is at most \(nDu/(2w)\).
The smoothed moments are \(e^{-uj}\sum_\beta u_\beta^j\), and absolute convergence gives the negative real energy pairing for the smoothed logarithms.
Both measures have finite energy, by bounded density for \(\rho_t\) and exponential decay for the smoothed measure.

The leftmost term in (7) equals \(-2I_{\rho_t}(Q)-nE(\rho_t)\).
Completing the square after smoothing leaves \(-nE(\rho_t-\omega_{Q,u}/n)\) and \(E(\omega_{Q,u})/n\), with error \(nDu/w=1\).
Squaring the moment damping requires radius \(e^{-2u}\) in v225 (21).
Each ordered off-diagonal pair costs \(u\) from the square root of that radius.
The reflected distance denominators and the factor \(c_Q^{2n-2}\) in the discriminant restore \(2(n-1)m(Q)\), leaving exactly \((2m(Q)+\log|\operatorname{disc}Q|)/n\) on the left.
The nonzero integral discriminant has absolute value at least one, with empty product one at \(n=1\).
Concavity gives \(1-e^{-2u}\ge u(1-e^{-2})\ge u/2\), and \((n-1)u<1\) makes the final bound strict.

At a positive coordinate of \(r(s)\) the first term becomes \(2n C(s)/w^2\).
For \(0<\delta<s-b\) the nonnegative concave rank on \([b+\delta,s]\) lies on or above the line from zero at \(b+\delta\) to \(w\) at \(s\).
Integration and \(\delta\downarrow0\) give \(C(s)\ge(s-b)w/2\) without requiring a zero right limit of the rank at \(b\).
The derivative of \(w\log(2\mathrm e^2 nD/w)\) is positive through \(W\).
Each \(b_Q\) is finite by \(H=1\), so for \(b_Q>b\) one may take \(s\uparrow b_Q\) through active values to get (8).
Equality \(b_Q=b\) needs no limiting argument.

For \(s\ge b+\varepsilon\) and an active factor, \(y=n\varepsilon/w<\log(Ay)\le\log A+y/2\).
This forces \(L_\varepsilon=2\log A>y>0\) and then \(\log(Ay)<L_\varepsilon\).
Keeping \(2m(Q)/n\) in (7) and using \(w\le W\) yields both strict cutoffs.
Reversal preserves circle modulus and does not increase degree, and the factor \(\sqrt{k\deg G+1}\) in the length estimate has zero limiting log cost per \(ak\).
This excludes each nonreciprocal factor individually, including \(X\).
The root product bounds each coefficient by \(2^n e^{m(Q)}\), proving finiteness.
When \(L_\varepsilon\le0\) no factor can be active, and the zero vector is allowed.

At \(s=b+\varepsilon\), v249 (6) gives precisely the strict exclusion set as the support of \(r(s)\).
Positivity of \(C(s)\) gives \(V(r(s))/w_{r(s)}<s\), whereas the price bound is weak.
Equations (12) and (3) give the respective lower bounds.
Multiplication by \(F^a\) identifies the counted cofactors bijectively with the closed lattice count including zero.
For every indicated \(s\) the unrestricted maximum is attained at \(r(s)\) in the list, giving (6) with no exchange of the limit and the maximum.

### Scope and source support

For fixed \(x,\varepsilon\), \(D=dx\) gives \(L_\varepsilon=2\log d+O_{x,\varepsilon}(1)\) and the stated \(O_{x,\varepsilon}(d\log d)\) degree bound.
The middle optimization in (5) uses no further integer tests once the list is fixed.
For the inner maximum one can restrict to measures dominated by \(D\sigma\) by v255, where the truncation bounds give continuity.
This does not assert continuity of the singular functional on all positive measures.
On the eventual first dyadic entries in v229 (8), \(k=a\) and \(G=F^aH\) give the lower bound on \((\deg G/(da))(\log\ell(G)/a)\).
The first factor is less than \(x\) and the second is positive, so taking the infimum gives the stated weak bound on \(xb\).
The finite list gives no contradictory uniform estimate and no complexity guarantee.
This key-step review makes no adoption or completion decision and establishes neither alternative for all nonzero integer polynomials.

I found the recorded sources sufficient for the uses below.
The mathematical texts of C147 v225, v226, v229, v246, v249, v254 and v255 through lines 605, 436, 354, 366, 495, 432 and 400 respectively match the digests of the cited independent findings.
I used the prior coverage only for the specified inputs and checked the interfaces here.
In particular, v254 proves its Gram integral by permutation expansion, and its selected decision records the Andréief attribution raised in R2076.
I verified the square Vandermonde identity by the alternating factors, total degree and leading monomial.
The later attribution edits to C917 v80 limit the use of R1613 here to the recorded source identifications.
I used the retained source inspections at the stated depths without a new audit of external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic gap, unrestricted alternative and separate review obligations for scope comparison only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active individual objective and scope of the assigned question only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, leading term, multiplicities and full-chain requirement for scope comparison only. |
| [Finding](#finding) | [C147 v256 context](../../claims/Yin_C_G0147_v256.md#origin) | Mathematical comparison with the initial witness box, prescribed covolume and reflected energy, without verifying development history. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v256.md#statement) | All hypotheses, normalization, (1)–(3), each derivative, leastness and both directions of the attainment criterion. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v256.md#cutoff) | All positive errors, reciprocal list, strict bounds in (4), three claims in (5), and closed counts and attainment in (6). |
| [Finding](#finding) | [Discriminant remainder](../../claims/Yin_C_G0147_v256.md#deficit) | All admissible vectors and irreducibles in (7), the active term and the bound (8) including degree one. |
| [Finding](#finding) | [Quotient calculation](../../claims/Yin_C_G0147_v256.md#proof) | Kernel, triangular determinant, real and complex volumes in (9), both Gram bounds and degree losses. |
| [Finding](#finding) | [Varying exponents](../../claims/Yin_C_G0147_v256.md#varying) | Lower and upper bounds for the limit in (10), finite support, slack, fixed losses and (11) with the leading coefficient. |
| [Finding](#finding) | [Differentiation](../../claims/Yin_C_G0147_v256.md#variation) | Uniformity over the steps, telescoping, scale, endpoint limits, sign and zero face. |
| [Finding](#finding) | [Least vector and missing test](../../claims/Yin_C_G0147_v256.md#least) | Feasibility, box comparison, full test pair, (12), strict margin at the limit, convexity and minimizers. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0147_v256.md#energy) | Boundary logarithms, smoothing error, moments, square completion, ordered pair contribution and strict constant in (7). |
| [Finding](#finding) | [Cutoff argument](../../claims/Yin_C_G0147_v256.md#list) | Rank integral, monotonicity, exclusion limit, both strict cutoffs, reversal, finiteness, empty list and restricted extrema. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v256.md#scope) | Fixed-parameter growth, inner measure optimization, conditional lower bound on \(xb\) and unresolved unrestricted question. |
| [Finding](#finding) | [C147 v249 interpolation](../../claims/Yin_C_G0147_v249.md#statement) | Matching domain and (1)–(4), positive minima even at a prescribed root, convexity and monotonicity off the tested coordinate. |
| [Finding](#finding) | [C147 v249 least element](../../claims/Yin_C_G0147_v249.md#least) | Box with \(h_0<s\), formula (6) on and off its support, and strict exclusion threshold. |
| [Finding](#finding) | [C147 v249 dependence](../../claims/Yin_C_G0147_v249.md#proof) | Resultant increment, division estimate, denominator multiples and continuity up to zero coordinates. |
| [Finding](#finding) | [C147 v249 intersection](../../claims/Yin_C_G0147_v249.md#intersection) | Common exponent and integral cofactor with nonvanishing evaluations in (12). |
| [Finding](#finding) | [C147 v249 realization](../../claims/Yin_C_G0147_v249.md#lifting) | Rational coordinates and simultaneous interpolation bounds used in (6), including constant residual cofactor. |
| [Finding](#finding) | [C147 v249 basis](../../claims/Yin_C_G0147_v249.md#basis) | Evaluation lattice index, prefix kernels, conjugate representatives and triangular rounding in (14). |
| [Finding](#finding) | [C147 v249 avoidance](../../claims/Yin_C_G0147_v249.md#avoidance) | Nonvanishing grid, exact multiplicities and strict degree margin under repetition. |
| [Finding](#finding) | [C147 v249 threshold](../../claims/Yin_C_G0147_v249.md#threshold) | Closure under minima, strict approximation and singleton exclusion at equality. |
| [Finding](#finding) | [C147 v254 setup](../../claims/Yin_C_G0147_v254.md#statement) | Strict ceiling, lattice, forced multiplicity infima in (1), positivity of remaining mass and finite support. |
| [Finding](#finding) | [C147 v254 rank](../../claims/Yin_C_G0147_v254.md#energy) | Pair factor in (2), strict rank limit and concavity on the open interval in (3). |
| [Finding](#finding) | [C147 v254 count](../../claims/Yin_C_G0147_v254.md#count) | Integral, closed count, full maximum and maximizing vector in (4), positivity and infimum in (5). |
| [Finding](#finding) | [C147 v254 dimension](../../claims/Yin_C_G0147_v254.md#proof) | Exact exponent, witness normalization, products and shifts, and convexity on compact subintervals. |
| [Finding](#finding) | [C147 v254 lattice](../../claims/Yin_C_G0147_v254.md#lattice) | Minima and count estimates in the occupied spans, error on scale \(a^2\) and integration. |
| [Finding](#finding) | [C147 v254 covolume](../../claims/Yin_C_G0147_v254.md#vandermonde) | Limit (8) for integer powers approaching each endpoint on fixed finite support, Gram integral and singular kernels. |
| [Finding](#finding) | [C147 v254 maximum](../../claims/Yin_C_G0147_v254.md#maximum) | Floored powers, strict witnesses, rank deficit, closed-count squeeze and comparison at \(b\). |
| [Finding](#finding) | [C147 v254 source note](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Selection of R2076 and subsequent identification of the determinant integral only. |
| [Finding](#finding) | [C147 v255 tests](../../claims/Yin_C_G0147_v255.md#statement) | Conjugation invariance, probability mass, charge and all nonzero integer polynomials in (1). |
| [Finding](#finding) | [C147 v255 energy](../../claims/Yin_C_G0147_v255.md#energy) | Pair identity (6) and \(E(\rho)\le2\tau\) for a bounded-density test pair with the full family of tests. |
| [Finding](#finding) | [C147 v255 equilibrium](../../claims/Yin_C_G0147_v255.md#proof) | Positive mass, maximum (7), uniqueness, symmetry, constant and contact inequalities. |
| [Finding](#finding) | [C147 v255 density](../../claims/Yin_C_G0147_v255.md#density) | Root reflection, total mass \(D\), averaged kernels and domination for every admissible vector. |
| [Finding](#finding) | [C147 v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Truncation and continuity on finite supports, (11)–(13), active equality, \(c\le s\) and \(I_\mu(F)\ge wb\). |
| [Finding](#finding) | [C147 v225 discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Equation (21) with radius \(e^{-2u}\), diagonal and ordered distances, nonmonic leading term and linear case. |
| [Finding](#finding) | [C147 v246 charges](../../claims/Yin_C_G0147_v246.md#statement) | Same degree and height normalization for individual exclusions. |
| [Finding](#finding) | [C147 v246 reversal](../../claims/Yin_C_G0147_v246.md#proof) | One nonreciprocal exclusion, including \(X\), with vanishing cost per exponent. |
| [Finding](#finding) | [C147 v229 domain](../../claims/Yin_C_G0147_v229.md#statement) | Arbitrary integral multiple with possible excess multiplicity of \(F\) in (1). |
| [Finding](#finding) | [C147 v229 first entry](../../claims/Yin_C_G0147_v229.md#records) | Equation (8) at the first dyadic crossing on shrinking strict records only, without assuming the sufficient construction. |
| [Finding](#finding) | [C147 v246 product span](../../claims/Yin_C_G0147_v246.md#spanning) | Shifts in (8) after removing the common divisor in v254, including the constant case. |
| [Finding](#finding) | [C147 v225 radial limit](../../claims/Yin_C_G0147_v225.md#energy) | Boundary convergence in arclength and uniform potential convergence for bounded densities. |
| [Finding](#finding) | [C147 v225 determinant](../../claims/Yin_C_G0147_v225.md#direct-energy) | Bound (15), conjugation symmetry, real rows and strict volume for the energy estimate used by v255. |
| [Finding](#finding) | [C147 v225 root formula](../../claims/Yin_C_G0147_v225.md#smoothing) | Reflected expansion (17), including zero and exterior roots. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | The coefficient six at two in (2) behind the conditional v229 bound only. |
| [Finding](#finding) | [C147 v226 Poisson integral](../../claims/Yin_C_G0147_v226.md#proof) | Interior evaluation of a reflected root logarithm and its boundary limit against a bounded kernel. |
| [Finding](#finding) | [C147 v229 convolution](../../claims/Yin_C_G0147_v229.md#source) | Radial logarithm loss for the regularization in v254, without exterior realization. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Square polynomial identity with powers beginning at zero in the prescribed covolume proof. |
| [Finding](#finding) | [C917 v80 Gram bound](../../claims/Yin_C_G0917_v80.md#differences) | Recorded identification of the diagonal product bound on a positive definite Gram matrix only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithm with multiplicities and leading term, excluding the height identification. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 polynomial discriminant convention for degree at least two, with degree one supplied by v225. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with integrable boundary zeros after separating any monomial. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk mass and reproduction for continuous data, with singular cases checked by the local radial limit. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Minkowski product bound in Theorem 1.3 for the closed symmetric section in the actual span in v254, at statement depth. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Absolute resultant convention including the leading power in v249. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Strict volume attribution in v225 and v249 only, with the strict argument given locally. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Recorded attribution of the Gram integral to preprint v1, page 2, (1.7), proved locally in v254. |
| [Finding](#finding) | [R2069](Yin_R_G2069_v1.md#finding) | Independent coverage of v249 interpolation and the realization and least multiplicity results through (6). |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 rank, count, covolume and maximizing vector, with its attribution question checked against the later decision. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of v255 energy, equilibrium, density, continuity, variation and the v254 count interface. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of v225 (21), radial and real determinant estimates and the conditional tower input. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent coverage of v246 single reversal and product span. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 (8), its tower hypotheses and normalization, and the convolution comparison. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the v226 reflected Poisson calculation including boundary logarithms. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Attribution only for Kra99 (2.1) and the Gram determinant inequality in Lin and Sinnamon, preprint v1, Section 1, (1). |
