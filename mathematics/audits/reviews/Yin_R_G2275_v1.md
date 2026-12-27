---
author: Yin
---

# Independent review of the mean square criterion for torsion trace poles

## Finding

I found no mathematical gap in the full argument of [C345 v981](../../claims/Yin_C_G0345_v981.md#statement), including the mean square extension, the three geometric consequences and the rational example.
The gap in (2) holds for the embedding average of the total natural logarithmic measure.
The geometric conclusions apply to the integral norm polynomial and to the original polynomial when the trace polynomial is rational.
The proof leaves open the existence of the required simultaneous data for general inputs to Lehmer's problem.
This finding gives no Task verdict.

I reviewed the working file for Sheng Yin at `2026-12-27T06:59` UTC as an isolated agent with no role in proof development.
Its SHA-256 was `696D867A9507F85D5F3567536808E16AFF93FF7829E93B331A1672DC61CC776E`.
The assignment identified the two newly adopted inputs.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, before reading decisions, earlier findings or source inspection conclusions.
I then checked the fixed selections, the applicable scopes of R2271 through R2273 and the cited source records.
I used no development dialogue or separate defense.
The earlier reviews of C939 cover its pointwise hypothesis.
I checked the change to a mean square hypothesis independently against the current proof, including its explicit decrease of the common cap.

### Fields and initial bounds

All coefficients of \(A\) belong to \(\mathcal O_K\) since the nodes are integral and their elementary symmetric functions belong to \(K\).
In a cyclotomic field containing \(K\) and the lifts, the formula \(\lambda_y=-S(y)/A'(y)\) shows that the residues are defined and transform with the nodes, including at common zeros.
Each embedding of a subfield occurs equally often under restriction from a finite common extension in characteristic zero.
Thus even for a presentation field and an original field of incomparable conductors, passing to their cyclotomic compositum preserves the averages of functions of the conjugate data.
There is no need to put the individual nodes in \(K\) or to adjoin arbitrary roots of \(S\) to a cyclotomic field.

Fourier inversion bounds \(|\sigma F(t)|\) by \(\|\sigma F\|_A\) for each \(t\), so (3) bounds the conjugate mean square of each value by \(M^2\).
The stronger inequality on printed page 82 in Lox72 bounds this mean square from below by \(c_\alpha f_\alpha(N(\beta))\) for a cyclotomic integer \(\beta\) and fixed \(\alpha>\log 2\).
Since \(f_\alpha(n)\to\infty\), this gives a uniform length cap, including the empty sum for zero.
The squared house estimate alone would give no such inference from (3).

### The determinant and its law

At a given induction step choose \(D_0\) for the finite set \(\mathcal C\).
The union of all conjugates of its members is a fixed finite set of nonzero numbers.
For the enlarged conductor, restriction of units modulo \(N\) onto units modulo \(D\) is surjective by lifting at each prime power.
Partitioning the full mean in (3) gives a class \(\Omega_u\) with conditional second moment at most \(M^2\).
A single such class serves every permutation and every point of the period group.
On \(\mathbb Q(\zeta_D)\) all these automorphisms agree.

Fix a permutation \(\pi\) and write \(x_i=a_i+b_{\pi(i)}\).
At \(p^e\Vert N\) with \(p\mid D\) the matched pairs are independent and each sum is uniform on the lifts of \(u\bmod p^{v_p(D)}\).
All sums are units there.
At \(p\nmid D\) the change from the independent row and column variables to \((a_i,x_i)_i\) is bijective before conditioning.
Requiring only the matched sums to be units makes the \(x_i\) independent uniform units and leaves all rows independent uniform residues given the tuple.
An unmatched sum has the form \(a_i-a_j+x_j\) with \(i\ne j\), hence fails with conditional probability \(1/p\).
The conditional probability \(L_p\) of avoiding every failure lies between \(1-k^2/p\) and one by the union bound.

Under the local product law the density after imposing all restrictions is \(L_p/\mathbb E L_p\).
Its second moment is at most \(1+4k^4/p^2\) since \(\mathbb E L_p>1/2\) and \(\operatorname{Var}(L_p)\le(k^2/p)^2\).
The Chinese remainder theorem factors both laws, so the global density has squared norm at most \(\exp(4k^4\sum_{j\ge2}j^{-2})\).
The squared product of the \(k\) Fourier norms integrates to at most \(M^{2k}\) under the product law.
Cauchy–Schwarz proves (4), uniformly in \(u,D,N\), including arbitrary powers and numbers of primes.
The character factor in C939 (4) has norm one for each choice of rows and columns, even when the determinant term uses a different matching.
Expansion and the distinctness mask thus give the bound \(2^{\binom{k}{2}}k!C_kM^k\).

### Recognition, recovery and induction

The rank drops for fewer than \(k\) classes since the row powers agree within a class.
For \(k\) classes the determinant factors with coefficient \(\prod_h\sigma_u(c_h)\).
For a distinct test tuple, ratios in \(\boldsymbol\mu_D\) throughout require the same unique permutation on each side.
The signs multiply to one, the row powers are one and the column powers leave the fixed phase obtained with exponent \(u\).
At a prime dividing \(D\), a character nontrivial on the direction subgroup still has zero average on a translate.
At any other offending prime, conditioning all independent variables to avoid the forbidden sums costs at most \(k^2/(p-k^2)\) in absolute expectation for a character of initial mean zero.
One offending component suffices for each remaining term.

The bound on the number of terms and the finite union of conjugates give uniform error \(O_{k,\mathcal C}(1/P_0)\) after squaring the modulus.
The interpolation nodes for detection are zero and the possible nonzero squared products from that union.
For a fixed interpolating polynomial the Fourier algebra bound follows by summing absolute coefficients weighted by the corresponding powers of the squared norm bound.
This fixes the rounding tolerance before choosing \(P_0\), hence before \(D,N,u\).
In the iteration of Sanders's Lemma 10.2 the error after \(j\) steps is at most \(2^j(\epsilon_B+\eta)-\eta\), below \(\tau\) through \(n_0\), and each unfinished step decreases the norm by at least \(1/2\).
Thus the integer residual vanishes within the stated bound.
Changing representatives by \(D\)-th roots only changes the phase, so the indicator descends with its norm preserved.

The nonempty fibres have size \(k!\).
At the cutoff in C939 the remaining signed sum on a fibre has support and Fourier support whose size product is at most \((k!+\sum b_i)B_1|V|/b_*<|V|\), with the sum over retained terms.
Parseval and Cauchy–Schwarz force this remainder to vanish.
The retained sizes are uniformly bounded by the finite recurrence, so summing over \(V\) and dividing by \(k!\) bounds \(\|E\|_A\) on the original group.
For a progression of step \(h\mid m\), a lift \(v^j\) at \(t=c+hj\) extends using an \(h\)-th root of \(v\) of order dividing \(hN\mid mN\).
On common domains the equality of two graphs is a coset condition or impossible.
The resulting bounded partition has bounded indicator norms and constant signed multiplicities for the active tuples.

On a successful part the uniform additive comparison law for \(s\) exponents is now the class \(su\bmod D\).
Its average against \(r_{ij}^a\) vanishes there because \(r_{ij}^D\ne1\) and \(r_{ij}^N=1\).
This holds even when \(su\) is a nonunit.
The laws agree at primes dividing \(D\).
Elsewhere the lifts stay uniform and each nontrivial character modulo \(p\) has expectation \((-1/(p-1))^s\) for the sum.
Inversion and telescoping bound the total absolute discrepancy by \(\sum_{p>P_0}(p-1)^{1-s}\le2(P_0-1)^{2-s}\) for \(s\ge3\).
The extended character powers restricted to the progression have norm one, which yields C939 (7) with the part indicator \(B\).

Averaging the modulated functions now gives \(b=(I_k+V_0)\sigma_u(d)\) with \(\|b_i\|_A\le M\|B\|_A\) by conditional Cauchy–Schwarz.
For \(s\ge3k^2\) each nonzero path has a pair repeated at least \(s/k^2\) times and idempotence leaves one mask for (7).
The resulting majorant has ratio \(k(P_0-1)^{-1/k^2}<1\), and for \(k=1\) the matrix \(V_0\) vanishes.
The inverse therefore gives uniform bounds for the transformed coefficients.
At this stage \(D\) is fixed, so the finitely many possible images of \(\{0\}\cup\mathcal C\boldsymbol\mu_D\) allow uniform interpolation.
The restriction of \(\sigma_u\) is injective, so each level identifies its original scalar.
Sanders's integer theorem applies to these indicators and the original scalars expand in signed roots of unity.

Because \(E\) is integer valued, the full mean square for \((1-E)F\) is at most \(M^2(1+\|E\|_A)^2\).
Grouping within classes gives at most \(k-1\) terms with nonzero coefficients from a fixed finite set of sums of at most \(k\) members of \(\mathcal C\boldsymbol\mu_D\).
The common cap decreases to zero, with a new good congruence class allowed at each step.
Combining the identities on the integers permits larger individual periods.
The converse in C939 also implies the mean square bound on a common period by the norm one of each modulated coset indicator.

### From the quotient and moments to the gap

Monic division gives integral Laurent coefficients of \(Q\).
At each embedding the ordered integer frequencies are unchanged, so the period form of JKS24 Theorem 1.1(i) applies to the complex coefficients with weights \(1/(26(j+1))\).
For \(q_j\ne0\) its absolute norm is at least one, whence \(\mathbb E_\sigma|\sigma q_j|\ge1\).
The divergent harmonic sum in (5) bounds \(s\), and \(|\sigma q_j|\le U_\sigma\) gives the separate mean square bound needed for Loxton.
The zero quotient needs no terms.

The reversed denominator has constant coefficient one, so the expansion of \(J-S/A\) has integral coefficients.
By (1) the coefficient of \(X^{-j-1}\) in this difference is \(+\sum_y\lambda_y y^j\) for every \(j\ge0\).
The trace recurrence starting at \(2,X\) yields integral \(F(k)\) for all integers by symmetry.
Both choices of lift give the same value.
Coincident characters at \(y=\pm2\) contribute at most \(2|\lambda_y|\) each in the Fourier norm, and \(b=F(0)/2\) is integral by the zeroth power moment itself.
Thus \(\mathbb E_\sigma|\sigma b|^2\le C/4\) and (3) holds for the moments with \(M=\max(1,\sqrt C)\) whenever the hypothesis is feasible.

Summing the geometric series with weights \(\lambda_y\) gives \(b\) as the constant term inside the parentheses.
The positive progression starts with \(\eta_i^{r_i}z^{r_i}\), including \(r_i=n_i\) for residue zero.
The minus sign in (1) and the shift \(m-g\) give exactly (6).
Both \(A^\sharp\) and the right side have constant one and order zero at the origin, forcing \(W\) to have order zero and constant one even for \(m<g\).
For a common length bound \(L\) on \(b,q_j\), an upper bound before collection is \(2^l(2sL+L+l)\), including empty lists.
All torsion factors have measure zero at every embedding, including repeated endpoint factors of \(A^\sharp\).
Consequently (6) preserves the measure and carries each root of \(P^\sigma\) off the circle to \(W^\sigma\) with no coprimality condition.

I checked the simultaneous conclusion used from C904 v301.
The two Jensen differences have nonnegative values and averages bounded by the mean measure via the nonzero integral extreme coefficients after collection.
The saturated relation lattices have finite bases, placing every actual orbit point and every exponent image on the limiting sets on a common tail.
The sublevel estimate of v276 retains one coefficient and removes a term by differencing on an intersection of measure at least half the squared sublevel mass.
It gives integrable logarithmic tails uniformly on compact sets where the extreme coefficients stay nonzero.
Full support and continuous cutoffs force both limiting differences to vanish there on the orbit components.
For each actual point, integration over the exponent torus preserves the mean by translation, so the continuous nonnegative difference for translates vanishes also at the identity.
This justifies exclusion at every embedding on the tail even when extreme coefficients approach zero.

For a hypothetical positive sequence tending to zero at fixed \(C\), choose a common cyclotomic field for each member's data.
The bound before collection and equality of averages give exactly the hypotheses of the first assertion in C904 v301.
All roots of the monic \(P^\sigma\) must then have modulus one since \(P^\sigma(0)=1\), a contradiction.
The norm polynomial is integral by invariance and integrality, and additivity gives \([K:\mathbb Q]\mathcal M\) with all copies counted.

### Geometry and the endpoint example

Above the threshold on the maximum, nonnegativity gives a total gap of at least \(\log 2\).
Below or at it reciprocity and the root formula put each lift in the closed annulus of radii \(1/2,2\), giving the trace bound \(5/2\) even for complex traces.
Strict interlacing gives \(p_j=A(t_j)/S_0'(t_j)>0\) and \(\rho_l=-S_0(y_l)/A'(y_l)>0\) by counting the negative factors.
Expanding \(H_0\) and its inverse gives mass one, mean \(c\) and variance \(\sum_l\rho_l\le25/4\).
Multiplication by \(R\) gives \(\lambda_l=\rho_lR(y_l)\) and the stated negative divided differences.
For bounded excess, expansion bounds the coefficients and values of \(R\) and the divided differences on the trace interval uniformly, allowing repeated or complex remaining roots.

For case 2 the proper product \((J-S/A)H_0\) decays as \(X^{-2}\), giving the zero sum of its residues.
Its value at \(y_l\) is \(-\lambda_l/\rho_l\) since \(H_0'(y_l)=-1/\rho_l\).
Differentiation and subtraction at distinct zeros give unit row norms and zero cross terms.
The resulting real matrix is a contraction also on complex vectors, giving the interior bound \(5D_\sigma/2\) by Cauchy–Schwarz.
The zero sum bounds \(|p_eJ(t_e)|\) by \(D_\sigma\).
For either exterior extreme, evaluating the inverse at \(t_e\) and using the common sign gives the additional bound \(5D_\sigma\).
Thus \(B_\sigma\le15sU_\sigma\), sufficient after averaging the squares.
With \(g=0\) the residue mass is zero and the interpolation rows are empty.

In case 3 the positive weights give a unique level one above their largest node, at a root \(t\) of \(S\) even if it coincides with a zero weight node.
Since \(t-y\le t+2\) on the positive support, the mass is at most \(t+2\le9/2\).
The empty support gives zero mass and in either case \(J=1\).
For rational \(S\) every embedding gives the same measure, so the same threshold split applies to \(P\).

In the example, pairing inverse roots gives \(A'(2)=N\).
The nonendpoint sums of traces and squares are \(-1\) and \(N-2\) since squaring permutes the odd order roots.
The weights therefore sum to one, \(S(2)=-\lambda_2 A'(2)=-1\), and the first power moment is \(2/N-(1-1/N)=-1+3/N\).
This excludes integrality for \(N=p^3\).
The strictly decreasing sums give one root per gap and one above two, exhausting the degree.
The other weights contribute less than \(1/2\) there, so \(L-2\le2/N\) and \(\cosh x\ge1+x^2/2\) yields the claimed positive measure bound.
Multiplication by \((p-1)/2\) still gives a limit of zero.
If that power of \(P\) were integral, its monicity would make all roots integral, hence the rational coefficients of \(P\) integral.
Successive leading trace powers then force \(S\) integral, contradicting the moment.

I found the recorded source evidence sufficient for the indicated uses.
I accepted the established inputs at the statement and applicability level from the local inspections, including the stronger Loxton inequality and the centered Jensen formula with boundary zeros.
I did not reconsult the originals or independently audit the external proofs.
The bounded field and earlier interlacing arguments supply context and specific identities checked here.
The review covers the stated intermediate implications only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0345_v981.md#origin) | I checked which costs in the bounded field argument motivate the two new inputs. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0345_v981.md#statement) | I checked all fields, degrees, means, multiplicities and the uniform implication (2). |
| [Finding](#finding) | [Geometric conclusions](../../claims/Yin_C_G0345_v981.md#geometric) | I checked the simultaneous hypotheses and the measures for which the gaps are asserted. |
| [Finding](#finding) | [Mean square representation](../../claims/Yin_C_G0345_v981.md#mean) | I checked the initial length bound, field enlargement, induction data and choice of a good class. |
| [Finding](#finding) | [Product estimate](../../claims/Yin_C_G0345_v981.md#matching) | I checked (4), varying restrictions, detection, the power estimate, inversion and descent. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0345_v981.md#quotient) | I checked (5), the ordering of the support and the separate mean square estimates for its coefficients. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0345_v981.md#moments) | I checked integrality, signs, conjugation, the character sum and its uniform length. |
| [Finding](#finding) | [Cleared identity](../../claims/Yin_C_G0345_v981.md#clear) | I checked (6), the origin, the count before collection and the contradiction using every embedding. |
| [Finding](#finding) | [Geometric estimates](../../claims/Yin_C_G0345_v981.md#supply) | I checked the threshold split, variance, divided differences, complex interpolation and positive weights. |
| [Finding](#finding) | [Endpoint example](../../claims/Yin_C_G0345_v981.md#example) | I checked rationality, the two moments, the exterior root, the limiting measure and the obstruction to integrality of the power. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G0345_v981.md#scope) | I checked the limitation to simultaneous data and the case of the empty pole set. |
| [Finding](#finding) | [C939 v1 theorem](../../claims/Yin_C_G0939_v1.md#statement) | I checked the Fourier convention, common periods, the precise expansion and the converse. |
| [Finding](#finding) | [C939 v1 rounding](../../claims/Yin_C_G0939_v1.md#rounding) | I checked the iteration and the uniform tolerance for the finite set of squared products. |
| [Finding](#finding) | [C939 v1 induction](../../claims/Yin_C_G0939_v1.md#induction) | I checked the finite coefficient sets and the order of choices with the changed hypothesis. |
| [Finding](#finding) | [C939 v1 determinant](../../claims/Yin_C_G0939_v1.md#detector) | I checked rank, phases, the distinctness mask, local cancellation and the quotient with the new law. |
| [Finding](#finding) | [C939 v1 graphs](../../claims/Yin_C_G0939_v1.md#fibres) | I checked the signed remainder, projection indicator, character lifts and partition. |
| [Finding](#finding) | [C939 v1 powers](../../claims/Yin_C_G0939_v1.md#averages) | I checked (7) for the translated additive class and arbitrary prime powers. |
| [Finding](#finding) | [C939 v1 recovery](../../claims/Yin_C_G0939_v1.md#coefficients) | I checked the matrix inverse and the return from conjugated levels to the original scalars. |
| [Finding](#finding) | [C939 v1 descent](../../claims/Yin_C_G0939_v1.md#descent) | I checked the new norm bound and the decrease of the common cap on the original group. |
| [Finding](#finding) | [C904 v301 theorem](../../claims/Yin_C_G0904_v301.md#statement) | I checked the first conclusion for nonzero roots with repeated exponents and varying conductors. |
| [Finding](#finding) | [C904 v301 extremes](../../claims/Yin_C_G0904_v301.md#ends) | I checked the nonnegative Jensen differences and the norm bounds on their means. |
| [Finding](#finding) | [C904 v301 orbits](../../claims/Yin_C_G0904_v301.md#orbits) | I checked the finite components, exact tail containment and support of the limiting measure. |
| [Finding](#finding) | [C904 v301 directions](../../claims/Yin_C_G0904_v301.md#directions) | I checked saturation, preservation of distinct terms and uniform truncation on compact subsets. |
| [Finding](#finding) | [C904 v301 equality](../../claims/Yin_C_G0904_v301.md#equality) | I checked the cutoff argument and propagation of equality to every actual specialization. |
| [Finding](#finding) | [C904 v301 scope](../../claims/Yin_C_G0904_v301.md#scope) | I checked the distinction between root exclusion and the possible scalar contribution. |
| [Finding](#finding) | [C904 v276 tails](../../claims/Yin_C_G0904_v276.md#sublevel) | I checked (5) for complex coefficients and its scaling at a nonzero extreme. |
| [Finding](#finding) | [C904 v276 relations](../../claims/Yin_C_G0904_v276.md#moving) | I checked only the extraction and the basis argument for a saturated lattice. |
| [Finding](#finding) | [C345 v79 comparison](../../claims/Yin_C_G0345_v79.md#statement) | I checked the bounded degree and rational input assumptions in the earlier result. |
| [Finding](#finding) | [C345 v79 moments](../../claims/Yin_C_G0345_v79.md#product) | I checked the trace and Fourier identities used here and the earlier finite range comparison. |
| [Finding](#finding) | [C345 v79 norm](../../claims/Yin_C_G0345_v79.md#norm) | I checked the dependence of the earlier term count on the field degree for context. |
| [Finding](#finding) | [C345 v38 poles](../../claims/Yin_C_G0345_v38.md#poles) | I checked the alternating signs and the reciprocal expansion giving the variance. |
| [Finding](#finding) | [C345 v38 series](../../claims/Yin_C_G0345_v38.md#sparse) | I checked the geometric identity and the change to modulated progressions. |
| [Finding](#finding) | [C345 v40 interpolation](../../claims/Yin_C_G0345_v40.md#orthogonality) | I checked the proper product, derivative and row orthogonality used with complex data. |
| [Finding](#finding) | [C345 v40 exceptional root](../../claims/Yin_C_G0345_v40.md#endpoint) | I checked the first moment bound for either extreme. |
| [Finding](#finding) | [L464 v7 iteration](../../ledger/Yin_L_G0464_v7.md#rounding) | I checked the first paragraph's error recurrence, termination and bounded signed length. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, Haar probability and the root formula in the account of Section 1 of arXiv v1. |
| [Finding](#finding) | [Lox72 U001 conventions](../literature/Lox72/Yin_U001.md#normalizations) | I checked the unrestricted length and the conjugate mean square on printed pages 69–70. |
| [Finding](#finding) | [Lox72 U001 bound](../literature/Lox72/Yin_U001.md#mean-square) | I used the inequality on page 82 of the published proof for each value, quotient coefficient and total residue. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked Theorem 1.1(i) and the integer period statement on pages 3–4 of arXiv v2 for arbitrary complex coefficients. |
| [Finding](#finding) | [San20 U001 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the finite group average and dual counting convention in Section 1 of arXiv v5. |
| [Finding](#finding) | [San20 U001 rounding](../literature/San20/Yin_U001.md#near-integer-iteration) | I checked the tolerances, norm decrease and integer mass of Lemma 10.2 on pages 43–44 of arXiv v5. |
| [Finding](#finding) | [San20 U001 integer theorem](../literature/San20/Yin_U001.md#san20-u001) | I checked Theorem 1.1 on pages 1–2 of arXiv v5 for quotient and level indicators. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree and integer ring for arbitrary conductors in the 2017 notes on pages 6–7. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 on pages 83–84 for the unit action and the field degree in the example. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered formula (1.2) in Part I for both Jensen differences and boundary roots. |
| [Finding](#finding) | [R2271](Yin_R_G2271_v1.md#finding) | I compared the prior pointwise scope and its qualification about descent with the present common cap. |
| [Finding](#finding) | [R2272](Yin_R_G2272_v1.md#finding) | I checked the earlier coverage of the graph and recovery arguments under pointwise control. |
| [Finding](#finding) | [R2273](Yin_R_G2273_v1.md#finding) | I checked the earlier scope of the simultaneous root conclusion and its scalar limitation. |
