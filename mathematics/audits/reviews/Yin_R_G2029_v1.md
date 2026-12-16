---
author: Yin
---

# Bounded orders and sharp orbit entropy for polynomial parameters in C933 v82

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T02:45 UTC I found both theorems of [C933 v82](../../claims/Yin_C_G0933_v82.md#statement), the applications through (29) and the stated limitations mathematically supported.
The multiplier is uniform at each fixed degree and rational bias threshold.
The entropy coefficient is sharp even at exact degree, and the extension test (27) concerns the full prescribed part of the specified coset at sufficiently large prime periods.
The source passages used support these conclusions.
I identify one error in a separate, unused quantitative estimate in the cited lecture notes below.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the fixed path and digest, the Task and allocation context and questions for scrutiny.
Before inspecting the candidate I verified SHA-256 `0740D700A8D1BB34B9A0433AA2932FB060B3174EFCA87B8BCCA47B6E002449C7`.
This finding covers the 59,346 working-file bytes on lines 1–921 before any decision append.
I read the applicable rules and mathematical scope, then the candidate, its necessary arguments and source passages.
I treated mentions of reviews in the mathematical inputs as pointers and formed my first findings before opening prior project verdicts.
I then compared the selected dependency decisions, findings, relationships, bindings and revisions against the uses here.
I found no local `mathematics/erratum.md` or applicable pending objection.
This is a mathematical review without proof-assistant verification, a change to the proof, or a Claim or Task decision.

### Conditional laws and the two inductions

The parameter cost uses independent draws within each initial law, with the subtraction in its own group.
Conditioning on one draw proves nonnegativity.
The v77 scalar theorem permits exactly this averaged hypothesis, finite randomized information and varying groups without a rank or exponent restriction.
At degree one its ratio is conditionally constant, and a nonzero marginal harmonic forces the corresponding ratio power to equal one by equality of the marginal means.
Averaging then gives the zero-or-unit alternative, sufficient for \(Q_{1,\delta}=1\) and \(b_1=0\).
At degree two a harmonic with mean \(c\) of modulus above \(\delta\) has equal powers in a proportion \(|c|^2\) of the pair laws.
Testing both powers in a closed arc gives mass at least \(|c|^2\) at each support point of that harmonic.
There are at most \(B_\delta=\lceil\delta^{-2}\rceil\) points and at most \(B_\delta^2\) possible ratios.
A nonzero moment of order at most \(B_\delta^2\) exists by the invertible power matrix on distinct nonzero points.
Degree one makes that ratio power constant, and its rotation permutes at most \(B_\delta\) support points.
This verifies the factorial in v77 (4) and the base cases of (1)–(2), including the separate cosine threshold.

For (4) a fixed shift leaves every degree bound intact, and subtracting the two shifted values is one difference at the translated argument.
The generated groups are nested, and every balanced integer combination of copies of the same top-degree monomial is marked at \(l-1\).
This holds on the entire parameter group even after restricting a conditional law.
Pullback under the transpose in (6) respects each generator at each further depth.
Thus the recursion admits power maps on the scalar class without changing the depth or the lower-degree constants.

Each space of laws in (5) consists of probabilities on a compact metric space, which can itself be a space of laws.
The normalized product kernels of v77 give uniform approximation by finite linear combinations of characters, since the mass away from any fixed neighborhood of zero tends to zero.
Thus character moments determine laws and convergence on each finite torus.
For fixed \(m\), marginal identities and membership hold almost surely precisely when the corresponding nonnegative continuous distances have expectation zero.
The barycenter and product law are continuous by testing on continuous functions and, for the product on a torus, on characters.
Projection of the compact feasible set and intersection over \(m\) give closed classes containing the point masses.
The classes decrease with depth by (5).
Equality of the resulting measures on closed events follows by continuous approximation of their indicators, without requiring such events to be continuity sets of a weak limit.

At depth zero, for each fixed finite exhaustion stage, a single use of the degree-\((l-1)\) theorem on \(|E_N|n\) maps costs \(o(n)\).
It controls the expected sum of the finitely many projected errors averaged over the \(n\) indices.
All degree-zero tests remain exact given the initial information.
On that compact domain the sum has a positive minimum away from its zero set whenever the region is nonempty.
The decreasing zero sets approach their intersection in maximum distance by compactness.
Bounding the upper limit of the infimum of normalized cost plus error for each fixed \(N\) and then increasing \(N\) gives one finite near-minimizer per length.
No combination of individually cheap observations is assumed cheap.

In (8), for fixed \(z,w\) the endpoints are independent draws at \(z,w\), and the independent middle variable has the law at \(z\).
The two consecutive differences determine their sum and the first difference, with an inverse transformation.
Conditioning the first difference further on both endpoints leaves the entropy of the middle variable.
On averaging over \(w\), each outer difference entropy is bounded above by the entropy of a difference of independent draws at \(z\), since the middle law stays fixed.
After subtracting \(H(T\mid Z,W)\) the upper bound is \(2D(T\mid Z)+I(T;W\mid Z)\).

At positive depth the potential includes every joint character of the parent vector.
By the tower identity each increment is a summably weighted mean square of changes of conditional moments.
The diagonal subsequence of budget suprema and the slowly increasing budget denominator give a potential tending to the infimum of their limits.
Every refinement of cumulative cost \(o(n)\) fits each fixed budget eventually, so its increment tends to zero.
Finite truncation of the character metric then gives preservation in mean distance.
Any copy with the same joint law with \(Z,W\) admits the same comparison because its further observations define an admissible randomized kernel given that copy and \(Z\).
Applying (8) and the depth-zero estimate with \(C=(Z,W)\) therefore already controls the parent's depth-zero error.

For each fixed \(m\), given \(C,T_a\), the difference vector \(J\) and the other \(m-1\) draws determine one another, including when \(a\ne1\).
The draws are independent given \(C\) before refinement.
Thus \(H(J\mid C,T_a)=(m-1)H(T\mid C)\) and subadditivity gives \(I(T_a;J\mid C)\le(m-1)D(T\mid C)\).
Another use of (8) allows the depth-\(h\) assertion on the entire translated vector with initial information \(C,J\).
Given this information \(T_a=T_1+J_a\), so the additional cost of \(U\) is the same for every copy.
All cumulative costs are \(o(n)\), and marginal preservation concerns the full earlier tuple, including correlations among its coordinates.
The tower property gives \(\mathbb E(\Lambda_i\mid C)=\rho_i^{\otimes m}\) exactly.
The refined law itself need not have independent blocks.

The compact minimization defining \(g_m\) has a continuous objective, an attained minimum and zero set precisely the parents admitting (5) for that \(m\).
The conditional distribution of \(\Lambda_i\) supplies a competitor of vanishing mean error.
The same parent works for every fixed \(m\), while the competitors may differ.
The bound \(g_m\le3\) controls the tail of the weighted sum uniformly.
This proves the distance assertion on the extracted subsequence, and near-minimizers of the nonnegative cost plus distance give (7) on the full sequence.
The argument takes each depth at all fixed finite dimensions, so the passage to \(am\) coordinates makes no circular use of a higher depth.

### Atomlessness, finite-valued tests and cancellation

In the exact classes fix \(0<\epsilon<\delta^2\) rational and \(Q=Q_{l-1,\epsilon}\).
The product barycenter at \(m=2\) and the upper bounds \(\epsilon,1\) on the real part of the mean ratio off and on the bias event give its probability at least \(p_0\) in (10).
By (4) the ratio is marked at \(l-1\), so the lower-degree dichotomy on this event makes its \(Q\)-th power constant as in (11).
Any nonzero moment at \(Qk\) forces the rotation in (11) raised to \(k\) to be one by the common marginals.
This would give independent draws equal \(Qk\)-th powers with probability at least \(p_0\).
For an atomless law each such power remains atomless by finite fibers, so all these moments vanish and \(X^Q\) is Haar.

In a realized child law, representatives of different components have pairwise correlations of modulus at most \(\epsilon\).
Their equal means give \(R^2\delta^2\le R+R(R-1)\epsilon\), hence \(R\le1/p_0\).
Each edge fixes the \(Q\)-th power of its ratio, so multiplication along paths fixes the same power relative to the representative.
For \(U=X^wY\) the resulting ratio has at most \(QN^2\) values if \(Y\) has at most \(N\).
The locations can depend on the law.
When \(c=\mathbb E_\rho U\ne0\), the mean squared error averaged over child laws is \((1-|c|^2)/m<1/m\).
One can select a good law before drawing any samples, then pass to a subsequence with fixed \(R\).
The representatives and coefficients now lie in a fixed product of circles and closed disks.
The marginal identities, each asserted independence from the full coefficient vector and the vanishing squared error in (15) pass to a joint limit by bounded continuous tests.
Independence of the entire vector of representative powers from the coefficients is unnecessary.

For every balanced list of two or four signs in (16), expand the products of the sample sums before taking the limit.
Conjugation distributes over the sums even for zero coefficients.
A nonzero limiting expectation gives a fixed rational \(0<\eta<1\) and for each sufficiently large \(m\) at least one summand whose expectation exceeds \(\eta\) in modulus, since the divisor is \(m^s\) and there are at most \(m^s\) terms.
Even with coincident indices this summand is a balanced product of copies of one monomial, marked at \(l-1\).
Its support has size at most \(Q_{l-1,\eta}\) under that law.
Returning to the representatives costs at most a factor \((QN^2)^s\), regardless of dependence or moving indices.
Laws supported on at most this many points form a compact image of a simplex times a finite product of circles.
The representative product therefore cannot have an infinite-range limit, proving (16).

Finite-range exponents form a saturated subgroup by finite fibers of every nonzero power.
Clearing denominators makes its rational span intersect the integer lattice in exactly that subgroup.
Thus a nonzero image in the ordered rational quotient detects infinite range.
For \(d\ne0\), the representative monomial in each two-factor term of \(F_d\) has image \(d\), so the term including its coefficients has zero mean by (16).
For \(d\ne d'\), the representative monomial in each term of \(F_d\overline{F_{d'}}\) has signs \(+,-,-,+\) and image \(d-d'\), including when \(d'=0\) or indices repeat.
The four-factor conclusion gives orthogonality.
For \(d\ne0\), pairing \(F_d\) with the sum \(\sum_{d'} F_{d'}=|c|^2\) now gives \(\mathbb E|F_d|^2=|c|^2\mathbb E F_d=0\).
Thus the \(F_d\) for the finitely many nonzero differences vanish simultaneously almost surely, as required in (17).
At a point with two or more contributing groups the extreme nonzero indices realize their difference uniquely by translation invariance of the order.
This contradicts that vanishing, leaving one group with sum \(c\), also in the one-group case.

Within a possible contributing group all ratios to its fixed representative have finite range.
For each fixed choice of their values and of \(\widehat Y_a\), the equation requires equality of \((\widehat X_a^Q)^w\) and a function of \(A\) where the linear form is nonzero.
The first variable is atomless for either sign of \(w\ne0\) and independent of \(A\).
This equality event has probability zero by the shrinking arc bound.
The union over choices and groups is finite, and the argument never conditions independence on the chosen finite factors.

The induction in (12) starts with constant marked monomials.
For \(h\ge b+1\) and \(w=Qk\), \(k\ne0\), each coefficient in a child law uses only fixed rotations and the finite-valued ratios of the monomial \(Y\).
Those ratios are marked at \(b-1\), and the child depth is at least \(b\).
For each representative the same atomless biased marginal allows the previous assertion for all ratios jointly.
This supplies precisely the lemma's independence, so (18) holds for every integer product of the tuple.
Haar moments and character uniqueness give joint independence in (12).
Finally, with \(U=X\), child depth \(l\) permits \(b=l-1\) for the finite-valued ratios of \(X\) within all components.
The lemma now contradicts the bias at parent depth \(l+1\).
This use of arbitrarily many samples is entirely within exact classes after the original length limit.

### A multiplier uniform in the harmonic

On the compact scalar class with bias at least \(\delta\), an atom survives the fixed power \(Q\).
Thus the open sets of nonvanishing moments at \(Qk\) cover it, giving a finite cutoff \(K\) independent of the law.
For \(L=QK!\) the nonzero moment selected for each parent forces equality of the \(L\)-th powers on the event in (11).
The realized marginal on that event is still the specified law, which yields (19) on every closed arc.
Shrinking arcs at support points gives each mass at least \(p_0\), hence at most \(B=\lceil L/p_0\rceil\) possible values before the power.

Now the ratio has at most \(B^2\) values in almost every child, including outside that event.
On this compact set of ratio laws the maximum modulus among the first \(B^2\) moments has positive minimum by the power matrix argument.
A single smaller rational \(\eta\) works for all those laws.
Each witness order divides \((B^2)!\), so \(q=(B^2)!\,Q_{l-1,\eta}\) makes the ratio power constant in each law.
The rotation preserves the common support of the \(q\)-th powers, and its \(B!\)-th power fixes a nonzero point.
Averaging gives (20), with no measurable selection of a witness required.
By (6) the same compact class argument applies to the \(j\)-th power whenever its bias exceeds \(\delta\).
The second line of (1) follows separately from \(\Re\xi_j\ge2|c_j|^2-1\) and \(2b_l^2-1=b_{l-1}\), using the lower-degree dichotomy and equal nonzero means.
Equality at either bias threshold requires no sharpening.
The inclusion \(\mathcal A_{l+1}(D)\subseteq\mathcal B_l\) for the scalar bounds proves (2) by (7), with uniform equivalence of compatible metrics on this compact space.
It supplies neither an effective cutoff nor exact order at finite lengths.

### Periodic entropy, counts and weights

At an allowed period the eigenvalues of \(S\) are the \(n\)-th roots of unity, so \(P(S)\) is invertible over the reals.
Its torus kernel is finite and dual to the coefficient quotient with relations \(P(S)^{\mathsf T}\).
The v76 masked estimate uses the first inequality of v66 (16), before the cosine comparison.
I checked the Gaussian density ratio, the central branch for \(|t|\le1/6\) and the two tails at \(\pm j/6\).
At leverage \(p_i\le1/2\) the exponent on each tail is bounded above by \(-r(1-p_i)j^2/(36p_i)\) for positive \(p_i\).
Zero leverage requires no charge.
An omission uses the exact mass-one mixture, and all these sums and integrals are nonnegative and measurable.

The shifted polynomials and the kernel basis from monic division are related by a unimodular matrix, so they yield the same Gram determinant.
Its successive ratios are squared minimum residual norms, nonincreasing by shifting the monic multiplier.
Reflection of exterior factors preserves the norm and gives the lower rate \(\mu\).
The invertible Taylor map at all roots gives the determinant bound with polynomial factor \(n^{\sum m_\beta^2}\), including multiple, zero and neutral roots.
The sum of the logarithmic excesses through index \(n\) is \(O_P(\log(2n))\), and \(\mu<(\log2)/2\) gives the eventual leverage cutoff.
The summable derivative bound for \(L_r\) in v66 controls the error at fixed \(r\) on every mask.
In an overlap of the full Gram ellipsoids the periodic lift of the difference has integral image under \(P(S)\) of sup norm below one, hence vanishes.
Opposite translates cancel the cross terms, and the inverse volume costs at most \(n\mu+O_{P,r}(\log(2n))\) in the logarithm.
This gives the Gaussian bound \((n-|I|)\mu+|I|L_r(\mu)+O_{P,r}(\log(2n))\), including the empty mask and with the finitely many short periods absorbed in the constant.

Each coordinate inherits the degree bound since it is an additive projection.
As \(X\) is a function of \(T\), the observation costs \(I(X;W)\le I(T;W)=o(n)\).
The independent conditional draw preserves \(H(X\mid W)\) when revealed.
With this draw fixed there are at most \(q^{\min(n,d)}\) preimages by the monic recurrence, without any requirement that multiplication by \(q\) be invertible.
Dropping the draw from the conditioning of \(Y\) leaves \(H(Y\mid W)\) as an upper bound.
The uniform Gaussian estimate and v76 (15) apply to this law separately at each \(W\) with its chosen mask.
Dividing by \(n\) and using \(|I|L_r(\mu)/n\le L_r(\mu)\) leaves the coefficient \(4r/n\) on the masked sum.
The expected squared chord given \(W\) equals \(2(1-|c_q(\nu_i)|^2)\).
Division by \(16\) proves the distance bound in (21).

With \(q=J!\,Q_{l,\delta}\) fixed, \(d\log q/n\to0\).
The included set of laws is closed, and the factor \(2\delta>\delta\) forces \(|c_q|=1\) on its intersection with \(\mathcal B_l\).
Compactness controls the deficit near that intersection and (2) bounds the expected exceptional fraction.
On omitted coordinates the truncated sine powers have absolute coefficient sum one and constant term \(4^{-a}\binom{2a}{a}\).
The lower bound \(B_J-2\delta H_J\) holds even at infinite action.
The coefficient recurrence in v76 gives \((1-x)^{-1/2}\), and integrating after subtraction of one and division by \(x\) gives \(2\log(2/(1+\sqrt{1-x}))\).
Nonnegativity yields \(B_J\uparrow2\log2\).
On each subsequence with convergent extended costs, first let \(n\to\infty\), then \(r\to\infty\) by geometric domination, then rational \(\delta\downarrow0\) at fixed \(J\), then \(J\to\infty\).
The omitted fraction is bounded in expectation by one and by \(v_n/(B_J-2\delta H_J)\) for a positive denominator.
This proves (3) at both endpoints as well as finite positive limiting cost.

For (22) the linear coefficient is below every allowed \(k\).
For (23) the difference support controls the uniform parameter's entropy excess, and conditioning on the image loses at most \(\log M_B\).
For (24) substitution on the positive support gives \(H(X)=k\mathbb E E_n(X)+\log W_{\mathcal F}\).
This requires the stated lift of the actual weights, with no bound on multiplicity.
Zero total weight needs no lift.
A positive gain along a sequence forces positive lower limit of the normalized parameter cost for every such sequence of lifts, by extracting a subsequence if that cost approaches zero.
A subexponential cover loses at most its log size by selecting a largest member, with the same cost for counts and the required uniform hypotheses in each application.

### Full arithmetic input and exact degree

The last companion column lists the negatives of all nonleading coefficients, so its variation is injective on the \(g\)-dimensional space of reciprocal perturbations in C910 v16.
Only the definition of rank is used, without imposing preservation of degrees of powers on the general reciprocal input.
Inversion and the quadratic over the trace field give relative degree two and \(P=X^gT_P(X+X^{-1})\).
In the original order the principal index is the absolute field norm.
Expanding and contracting factors give \(n\mu+O_P(1)\) in its logarithm, and each neutral conjugate is nontorsion.
For these conjugates the nearest multiple of \(2\pi\) gives a nonzero two-logarithm form with fixed algebraic heights and coefficients \(O(n)\).
The recorded Wus02 bound gives at most \(O_P(\log(2n))\) further loss.
Only that norm calculation is shared with the maximal order.

In C899 v5 the squared absolute trace resultant is the norm in absolute value of \(\Phi_p(\alpha)\), so dividing the cyclic norm by \(|P(1)|\) gives the required rate.
The integral resultant bounds every common divisor, and the largest local exponents combine by the Chinese remainder theorem.
At large primes \(p\nmid P(1)\), and finitely many other bad characteristics are excluded by the fixed orders of the reduced units.
At unramified support a unique maximal weight is Frobenius-fixed and attainable to that depth by integer approximation.
In a tie twice the pairwise minima cover all weights.
Summing the logarithms of the residue field sizes above \(\ell\) and dividing by the field degree gives \(\log\ell\).
For independent representatives of inverse pairs CZ05 applies to their distinct pairs of powers in a fixed splitting field with heights \(p\mu/d\).
After reversing sign, the normalized finite-place contribution is bounded by the full sum, hence is \(o_P(p)\) by the arbitrary positive multiplier and finite exceptions.
For dependent representatives equality of positive heights gives a nontrivial torsion twist up to inversion.
The ideal of the two differences contains the twist to the \(p\)-th power minus one, of bounded nonzero norm eventually.
This gives \(2\log M=(p-1)\mu+o_P(p)\) for all prime orders tending to infinity.

For every maximizing residue, \(P(z)=\Phi_p(z)=0\) gives the surjection to the free rank-two residue algebra.
The first two coordinates in (25) recover the character label.
The index has logarithm \(o_P(p)\).
For the collision formula in v76, block concatenation gives subadditivity of the negative log collision probabilities.
Division into blocks of fixed length and a bounded remainder gives convergence of the normalized values to their infimum.
Within a fiber modulo an ideal of index \(B\), a nonzero difference has absolute norm at least \(B\).
The half-open cells of v76 (11) would give strictly smaller norm in one cell, counting both conjugates at complex places.
For the period ideal the cell count is polynomial at fixed \(P,k\).
Merging masses changes the sum of squares by at most the fiber size, and each bit difference contributes \(\cos^2(\pi x_j)\).
The second projection has the stated subexponential index, so the normalized log sum over the image of (25) has the full limit \(\Delta_k(P)\) for every choice of maximizers.

At every \(\ell\mid M\) the two lifts have order \(p\) once \(p\) is sufficiently large.
Frobenius fixes or interchanges them, giving \(\ell\equiv\pm1\bmod p\) and \(\ell\ge p-1\).
Thus \(M>1\) is eventually odd and \(a^2-4\) is a unit.
The triangular change of variables is bijective, and the \(l\)-fold difference along \((1,0)\) has second entry \(l!\), a unit eventually, including \(l=1\).
The next differences vanish, proving exact degree.
The uniform input has zero excess and the image entropy is \(2\log M\).
Each marginal is uniform on the full grid by the invertible matrix power.
The product at \(-1\) gives \(v_p=2(1-1/M)\log2\), so any smaller linear coefficient fails.

### Extension on a residue coset and the record quantifiers

In (26) both conjugate factors are units exactly on the norm-unit domain.
A scalar invertible in \(B_p\) has an inverse in \(R\) by taking the constant coefficient.
The difference numerator \(c(s-t)(z-z^{-1})\) shows injectivity even with zero divisors, so at most one point is deleted.
Shifting the origin to a point of \(\mathcal T_p\) preserves the extension problem.
When \(I^L=0\) the finite geometric inverse and its conjugate show that the full coset has unit denominators.
The expansion has degree at most \(L-1\) on the additive group \(I\) and retains the zero value if needed.
This covers \(I=0\), even a singleton with empty prescribed set after deletion.

Every additive subgroup is \(hR\) with \(h\mid M\), so \(I^L\ne0\) gives \(h^L\ne0\).
For a uniform starting point in the coset, primes dividing \(h\) see only the original admissible residue.
At all other prime divisors reduction is onto and at most two residues are excluded for each position.
There are at most \(\log M/\log(p-1)\) prime divisors and \(|I|\ge p-1\) in this case.
The probability of any excluded point is at most \(2(L+1)\sum_{\ell\mid M,\ \ell\ {\rm prime}}\ell^{-1}+(L+1)/|I|=o(1)\) for fixed \(P,L\), uniformly over cosets and admissible choices.
At the resulting progression subtracting consecutive reciprocal fractions introduces the factor \(-(j+1)h\) at step \(j+1\).
Thus (28) has the stated sign and factorial.
For large \(p\) all prime divisors exceed \(L\), and every factor besides \(h^L\) is a unit.
The additive injection preserves this nonzero difference, contradicting any extension even with values elsewhere in \(K_p\).
No assertion for the excluded small primes is needed.

For \(I=R\) the criterion fails eventually.
For qualifying cosets \(M\mid h^L\) gives \(|I|\le M^{1-1/L}\).
The same excluded-prime sum and the single deletion leave \((1-o_P(1))M\) parameters.
The logarithm of the number of cosets divided by \(p\) therefore has lower limit at least \(\mu/(2L)\).
On a qualifying coset the prescribed lift is unique by injectivity, and a subset of size \(|I|\exp(-o(p))\) has difference set contained in \(I\).
These give the stated distinct uses of (23) and (24).
The converse in (27) does not test arbitrary smaller subsets or other parametrizations.

In (29) the distinct counted terms contribute at least \(\exp(p\gamma)\).
Along successful primes, a cover by \(\exp(o(p))\) images satisfying the uniform hypotheses of (23) at that common cost would have a largest member of log size at least \(p(ku+\gamma)-o(p)\), contradicting (23).
For a subexponential cover satisfying the uniform hypotheses of (24), a largest weight sum would likewise have logarithm at least \(p\gamma-o(p)\).
First fix \(P,k,\gamma\), then take unbounded prime periods.
The exact negation is eventual strict reverse inequality for every maximizing residue, shift, unit and \(u\ge0\).
For records the coefficient bounds at \(M(P)\le2\) give fixed-degree attainment, with the constant two available.
Failure of the unrestricted gap forces infinitely many strict decreases to zero.
Below \(\log2\), integrality and strict decrease give a monic minimizer up to sign with nonzero unit constant term.
Additivity rules out a proper factorization, and Smy71 gives reciprocity below \(\log\theta_0\) with \(\theta_0<4/3<\sqrt2\).
Positivity excludes torsion.
For \(\mu\le1/100\), \(e^{2\mu}-1\le3\mu\) bounds the geometric ratio for \(L_{2k}\) by \(e^{-k/(54\mu)}<1/2\).
With \(k=\lceil\log d\rceil\) chosen before the period limit, v76 (28) is then \(o(d^{-A})\) along a shrinking sequence for each fixed \(A>0\).
The negation of the sufficient assertion requires, for every \(A>0\) and integer cutoff \(d_0\ge2\), some eligible record of degree at least \(d_0\) with eventual strict failure for this power and \(\gamma=d^{-A}\).
It requires no convergence of the measures to zero and leaves contributions from other families possible.
Neither alternative of the unrestricted Lehmer contract follows from the exclusions.

### Evidence and source limits

I matched the pre-decision prefixes of v77, v76, v35 and C910 v16 to the digests in R2023, R2020, R1890 and R1668 respectively.
For v66 the first 472 lines reproduce the R2008 digest on restoring only the earlier attribution wording of line 171 in memory.
The current Tonelli reference fits the nonnegative mixtures on finite center measures, counting measure and Euclidean Lebesgue measure.
I used prior findings only on the inputs and scopes they identify.
R2023 covers the scalar theorem at degrees one and two and the weaker general threshold.
R2020 covers the mask and arithmetic estimates.
The original C281 cell check is self-reviewed.
I checked the ideal adaptation and the new arguments here directly.

I checked the original Sch21b, Tao10d and MT10 passages for the whole-group difference convention, independent middle variable and finite entropy identities.
The latter inequalities are also justified in v76 and v77.
I checked the metric and diagonal compactness proof in Wal18 §7.2, accepting the representation theorem at statement scope.
I used the recorded Wus02 theorem and specialization, checked the CZ05 and Smy71 statements against the retained originals and accepted those results for the indicated arithmetic uses.
I did not re-audit the original proofs of these external theorems.
I checked the stated source roles without independently repeating the reported literature search or independently reconstructing the reported history of discovery.

In the retained 28 March 2010 HTML of Tao10, the proof of Proposition 1 cites uniform density and the proof of Proposition 9 gives the normalized product Fejér kernel.
These are adequate at the qualitative scope of v82.
The separate claim there that \(F_R f=f+O_d(1/R)\) for Lipschitz tests fails already for \(f(t)=\|t\|_{\mathbb T}-1/4\), rescaled to norm one if desired.
At zero the error before rescaling is the integral of \(\|t\|_{\mathbb T}K_R(t)\).
On \(j+1/4\le Rt\le j+3/4\) for \(1\le j\le\lfloor R/4\rfloor\), the integrand is at least \(1/(2\pi^2 Rt)\) by the displayed kernel formula.
The sum of these contributions is bounded below by a positive constant times \((\log R)/R\).
This concerns one estimate in that proof, with no conclusion here against Proposition 9 itself.
Neither the cited qualitative approximation nor the existing Tao10 unit's progression argument uses this rate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v82 statement](../../claims/Yin_C_G0933_v82.md#statement) | Both theorems, domains, (1)–(3), uniform quantifiers, infinite action and exact-degree sharpness. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v82.md#origin) | Opening comparison, intended extension beyond v77 and role of the two-coordinate test. |
| [Finding](#finding) | [Induction and compactness](../../claims/Yin_C_G0933_v82.md#proof) | Base cases, weak topology, product laws, barycenters and closed events. |
| [Finding](#finding) | [Monomial degrees](../../claims/Yin_C_G0933_v82.md#degrees) | Full-domain translated differences, nested groups and balanced products in (4). |
| [Finding](#finding) | [Recursive classes](../../claims/Yin_C_G0933_v82.md#laws) | Compactness, depth inclusion, the two distinct marginal requirements in (5) and functoriality in (6). |
| [Finding](#finding) | [Information assertion](../../claims/Yin_C_G0933_v82.md#information) | Simultaneous finite dimensions in (7) and the compact zero-set estimates. |
| [Finding](#finding) | [Depth zero](../../claims/Yin_C_G0933_v82.md#base) | One observation for a finite exhaustion stage and the infimum argument for all tests. |
| [Finding](#finding) | [Marginal preservation](../../claims/Yin_C_G0933_v82.md#potential) | Joint moments, diagonal budgets, randomized copies, (8) and the parent depth-zero condition. |
| [Finding](#finding) | [Several samples](../../claims/Yin_C_G0933_v82.md#replicas) | Conditioning on each possible sample, (9), translated parameter, child cost and product barycenter. |
| [Finding](#finding) | [Simultaneous tests](../../claims/Yin_C_G0933_v82.md#closure) | Attained minima, continuity, summable errors and recovery of the full sequence. |
| [Finding](#finding) | [Atomless case](../../claims/Yin_C_G0933_v82.md#offsets) | Bias event (10), rotations (11), Haar consequence and the hypotheses of (12). |
| [Finding](#finding) | [Correlation components](../../claims/Yin_C_G0933_v82.md#partition) | Measurable choices, (13)–(15), moving representatives, independence in the fixed-dimensional limit. |
| [Finding](#finding) | [Balanced moments](../../claims/Yin_C_G0933_v82.md#orthogonality) | Expansion and bounded support in (16), saturation, four-factor cancellation, (17) and the finite union argument. |
| [Finding](#finding) | [Finite-valued tests](../../claims/Yin_C_G0933_v82.md#independence) | Joint character criterion (18), successive depths and the final contradiction at depth \(l+1\). |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G0933_v82.md#uniform) | Both compact cutoffs, (19)–(20), factorials, all harmonics and the cosine threshold. |
| [Finding](#finding) | [Orbit entropy](../../claims/Yin_C_G0933_v82.md#entropy) | Conditional copies, mask uniformity, coefficients in (21), singular costs, subsequences and order of all limits. |
| [Finding](#finding) | [Counts and weights](../../claims/Yin_C_G0933_v82.md#tests) | Equations (22)–(24), multiplicity, actual weighted lifts, zero sums, positive gain and uniform covers. |
| [Finding](#finding) | [Arithmetic sharpness](../../claims/Yin_C_G0933_v82.md#sharpness) | Original observation, quotient (25), fixed-input rate, injective exact degree at all large primes and grid cost. |
| [Finding](#finding) | [Residue extension](../../claims/Yin_C_G0933_v82.md#residue) | Domain (26), both directions of (27), progression and deletion, (28), units, covering rate and restricted lifts. |
| [Finding](#finding) | [Pressure and records](../../claims/Yin_C_G0933_v82.md#records) | Success in (29), both negations, growing power, shrinking records and limits on implications for G0001. |
| [Finding](#finding) | [Sources and limits](../../claims/Yin_C_G0933_v82.md#inputs) | Direct dependencies, definitions, attributions, reported search scope and absence of a priority claim. |
| [Finding](#finding) | [C933 v77 statement](../../claims/Yin_C_G0933_v77.md#statement) | Earlier degree-dependent entropy bound and its normalization. |
| [Finding](#finding) | [v77 provenance](../../claims/Yin_C_G0933_v77.md#origin) | Origin of the distinction between parameter and image growth. |
| [Finding](#finding) | [v77 examples](../../claims/Yin_C_G0933_v77.md#tests) | Quadratic image growth at unit differences and the rational-domain caveat. |
| [Finding](#finding) | [v77 scalar theorem](../../claims/Yin_C_G0933_v77.md#proof) | Theorem 2 at degrees one and two, (4)–(5), initial laws and product approximation. |
| [Finding](#finding) | [v77 conditioning](../../claims/Yin_C_G0933_v77.md#conditioning) | Entropy triangle with independent middle variable and averaging in (6)–(7). |
| [Finding](#finding) | [v77 information budgets](../../claims/Yin_C_G0933_v77.md#maximization) | Scalar potential and comparison of both refined marginals. |
| [Finding](#finding) | [v77 pair law](../../claims/Yin_C_G0933_v77.md#coupling) | Limit in (8), barycenter, conditional means and cosine recursion (9). |
| [Finding](#finding) | [v77 bounded order](../../claims/Yin_C_G0933_v77.md#quadratic) | Arc test (10), finite ratio support, permutation and uniform factorial. |
| [Finding](#finding) | [v77 orbit estimate](../../claims/Yin_C_G0933_v77.md#mask) | Fiber loss, conditional chord variance and mask in (11)–(12). |
| [Finding](#finding) | [v77 harmonic test](../../claims/Yin_C_G0933_v77.md#harmonics) | Finite harmonic selection and limiting constant at degrees one and two. |
| [Finding](#finding) | [v77 scope](../../claims/Yin_C_G0933_v77.md#limits) | Earlier restriction above degree two and unresolved pressure. |
| [Finding](#finding) | [v77 decision](../../claims/Yin_C_G0933_v77.md#decision-polynomial-parameter-information) | Selected proof and R2023 at the stated scalar and application scopes. |
| [Finding](#finding) | [C933 v76 statement](../../claims/Yin_C_G0933_v76.md#statement) | Periodic groups, allowed periods, action and reciprocal quotient with the limits in (1)–(4). |
| [Finding](#finding) | [v76 provenance](../../claims/Yin_C_G0933_v76.md#origin) | Two-coordinate and collective weight question. |
| [Finding](#finding) | [v76 entropy domain](../../claims/Yin_C_G0933_v76.md#entropy) | Positive powers, Gaussian series and comparison with additive growth in the image. |
| [Finding](#finding) | [v76 weight test](../../claims/Yin_C_G0933_v76.md#collective) | Earlier distinction between counts and normalized weights in (9). |
| [Finding](#finding) | [v76 collision rate](../../claims/Yin_C_G0933_v76.md#proof) | Subadditivity, principal norm, ideal fibers and finite character normalization (10)–(12). |
| [Finding](#finding) | [v76 prime quotient](../../claims/Yin_C_G0933_v76.md#modulus) | All maximizing residues, trace roots, (13), subexponential index, injection and input rank. |
| [Finding](#finding) | [v76 masked estimate](../../claims/Yin_C_G0933_v76.md#masked) | Gaussian bound and entropy inequality (14)–(15) uniformly over masks. |
| [Finding](#finding) | [v76 conditional copies](../../claims/Yin_C_G0933_v76.md#translates) | Translation, monic recurrence and kernel in (17), also at short periods. |
| [Finding](#finding) | [v76 harmonics](../../claims/Yin_C_G0933_v76.md#higher) | Finite expansion (19), endpoint of the series and sharpness on the odd grid. |
| [Finding](#finding) | [v76 residue family](../../claims/Yin_C_G0933_v76.md#family) | Unit discriminant, parametrization, zero removal and prime-power counts (20)–(21). |
| [Finding](#finding) | [v76 counting criterion](../../claims/Yin_C_G0933_v76.md#test) | Allowed choices, arbitrary large primes, threshold (24) and strict failure. |
| [Finding](#finding) | [v76 record criterion](../../claims/Yin_C_G0933_v76.md#records) | Eligible records, (27)–(28), degree-dependent power and negation. |
| [Finding](#finding) | [v76 source roles](../../claims/Yin_C_G0933_v76.md#inputs) | Arithmetic, Gaussian, entropy and record inputs distinguished from comparisons. |
| [Finding](#finding) | [v76 decision](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Selected argument and R2020 for the specific inputs used here. |
| [Finding](#finding) | [C933 v66 theorem](../../claims/Yin_C_G0933_v66.md#statement) | Domain, (1), masks in (5) and full-period estimate (6). |
| [Finding](#finding) | [Gaussian update](../../claims/Yin_C_G0933_v66.md#proof) | Cosine bound, density normalization, leverage and both tails in (7)–(10). |
| [Finding](#finding) | [Omitted indices](../../claims/Yin_C_G0933_v66.md#omissions) | Identity (11), measurability and preservation of mass. |
| [Finding](#finding) | [Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Integral bases, decreasing residual norm, reflection and (12). |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0933_v66.md#taylor) | Taylor coordinates and determinant bound (13) with zero and repeated roots. |
| [Finding](#finding) | [Uniform masks](../../claims/Yin_C_G0933_v66.md#iteration) | Cutoff, summable derivative estimate and fixed-power errors in (14)–(15). |
| [Finding](#finding) | [Periodic centers](../../claims/Yin_C_G0933_v66.md#periodic) | Duality, invertibility, orthogonality and disjoint full ellipsoids. |
| [Finding](#finding) | [Integrated Gaussian](../../claims/Yin_C_G0933_v66.md#integration) | Symmetric translates, volume and the first comparison of (16) with short periods. |
| [Finding](#finding) | [v66 source account](../../claims/Yin_C_G0933_v66.md#inputs) | Elementary determinant and Gaussian calculations and the optional nature of the Toeplitz comparison. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Adopted periodic estimate, R2008 and the later integration attribution. |
| [Finding](#finding) | [C899 v5 rate](../../claims/Yin_C_G0899_v5.md#statement) | Reciprocal case of (1), maximum over integer residues, eventual prime classes. |
| [Finding](#finding) | [Common local roots](../../claims/Yin_C_G0899_v5.md#local) | Squared trace resultant, simultaneous maxima, Frobenius and normalization in (2). |
| [Finding](#finding) | [Local overlap](../../claims/Yin_C_G0899_v5.md#overlap) | Independent pairs in one splitting field and nontrivial torsion twists. |
| [Finding](#finding) | [C899 v5 decision](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | Selected all-prime estimate only. |
| [Finding](#finding) | [C345 v578 scope](../../claims/Yin_C_G0345_v578.md#statement) | Fixed nontorsion unit and the maximal-order quotient. |
| [Finding](#finding) | [Principal norm](../../claims/Yin_C_G0345_v578.md#quotient) | Growth at expanding, contracting and neutral embeddings. |
| [Finding](#finding) | [C345 v578 decision](../../claims/Yin_C_G0345_v578.md#decision-conductor-density-reviewed) | Selection of the norm argument and linear form. |
| [Finding](#finding) | [C281 cells](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Strict separation and count of real and paired complex coordinates. |
| [Finding](#finding) | [C281 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Original grid argument and the self-review boundary. |
| [Finding](#finding) | [C895 v2 logarithms](../../claims/Yin_C_G0895_v2.md#circle) | Nonzero form, field, heights and positive integer exponent in the power estimate. |
| [Finding](#finding) | [C895 v2 decision](../../claims/Yin_C_G0895_v2.md#decision-modular-trace-factor-reviewed) | Selected two-logarithm step in the signed resultant calculation. |
| [Finding](#finding) | [C336 v3 normalization](../../claims/Yin_C_G0336_v3.md#distances) | Inversion and reduction from a signed distance to a power distance. |
| [Finding](#finding) | [C336 v3 decision](../../claims/Yin_C_G0336_v3.md#decision-moving-seed-transfer-reviewed) | Adopted distance calculation only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Fixed-degree attainment, (9), all integer competitors, unit condition, reciprocity and shrinking sequence. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction alone. |
| [Finding](#finding) | [C910 v16 hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the denominator theorem and its power hypothesis. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Definition of rational affine rank and dimension of the reciprocal perturbations. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected rank convention for comparison. |
| [Finding](#finding) | [L208 approximation](../../ledger/Yin_L_G0208_v1.md#actual-coset-hyperbolic-density) | Qualitative product Fejér approximation on finite tori. |
| [Finding](#finding) | [L462 v42 resultant](../../ledger/Yin_L_G0462_v42.md#substitution) | Equation (2) at the positive sign, a fixed monic input and prime exponent. |
| [Finding](#finding) | [L462 v35 distances](../../ledger/Yin_L_G0462_v35.md#middle-span) | Conversion of individual distances to a resultant at fixed degree. |
| [Finding](#finding) | [R2023](Yin_R_G2023_v1.md#finding) | Independent v77 finding, original digest, scalar base cases, information costs, harmonic and arithmetic interfaces. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | Independent v76 finding and digest, prime quotient, masked Gaussian estimate, constants, weighted law and records. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 finding, prefix before attribution, Gaussian iteration and product integration. |
| [Finding](#finding) | [R2008 periodic estimate](Yin_R_G2008_v1.md#periodic-characters-and-pressure) | Uniform periodic Gaussian inequality, opposite shifts and volume. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | Independent fixed-base reciprocal rate, prime restrictions and pairwise losses. |
| [Finding](#finding) | [R562 v715](Yin_R_G0562_v715.md#finding) | Independent all-embedding norm estimate in C345 v578. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the original C281 cell count. |
| [Finding](#finding) | [R1107 v67](Yin_R_G1107_v67.md#modular-trace-factor-review) | Independent check of the two-logarithm input and its application. |
| [Finding](#finding) | [R556 v4](Yin_R_G0556_v4.md#moving-seed-transfer) | Independent coverage of inversion and distance comparison at integral powers. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 finding, digest and scope of the record deduction. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Positive minima, strict decreases and Smyth threshold. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent C910 v16 finding and digest for the rational observation convention. |
| [Finding](#finding) | [Li26 convention](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Finite Shannon entropy in nats with zero masses omitted. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure with multiplicity and conversion to absolute height for a minimal polynomial. |
| [Finding](#finding) | [Sch21b edition](../literature/Sch21b/readme.md#edition) | ArXiv v2 and the generating-set convention. |
| [Finding](#finding) | [Tao10d edition](../literature/Tao10d/readme.md#edition) | ArXiv v5 numbering and independent form. |
| [Finding](#finding) | [MT10 edition](../literature/MT10/readme.md#edition) | Madiman and Tetali, arXiv 0901.0044v2. |
| [Finding](#finding) | [Wal18 locator](../literature/Wal18/readme.md) | Identification of the compactness unit. |
| [Finding](#finding) | [Wal18 compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | Compact metric spaces and proof boundary for representation. |
| [Finding](#finding) | [Tao10 edition](../literature/Tao10/readme.md#edition) | Author HTML dated 28 March 2010 and formula transcriptions. |
| [Finding](#finding) | [Tao10 existing use](../literature/Tao10/Yin_U001.md#tao10-u001) | Qualitative character criterion and progression application only. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary text and page offset. |
| [Finding](#finding) | [Tao11 integration](../literature/Tao11/Yin_U001.md#fubini) | Both orders in Theorem 1.7.15 for measurable nonnegative integrands. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Positive definite comparison and singleton blocks. |
| [Finding](#finding) | [BV04 edition](../literature/BV04/readme.md) | Seventh printing and identification of the author copy. |
| [Finding](#finding) | [DGB16 scope](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Subadditive nonnegative log trajectory sizes as attribution. |
| [Finding](#finding) | [Wus02 edition](../literature/Wus02/readme.md#cambridge-2002) | Chapter and source statement locator. |
| [Finding](#finding) | [Wus02 input](../literature/Wus02/Yin_U001.md#wus02-u001) | Recorded theorem at statement scope. |
| [Finding](#finding) | [Modified heights](../literature/Wus02/Yin_U001.md#logarithmic-form) | Field degree, logarithm choices and growth of the coefficient height. |
| [Finding](#finding) | [Neutral conjugates](../literature/Wus02/Yin_U001.md#unit-circle) | Nonvanishing and polynomial distance from one under powering. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint locator and numbering. |
| [Finding](#finding) | [CZ05 input](../literature/CZ05/Yin_U001.md#cz05-u001) | Fixed field and ordinary units. |
| [Finding](#finding) | [Ideal gcd](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Finite exceptions and normalized finite-place deduction. |
| [Finding](#finding) | [Smy71 edition](../literature/Smy71/readme.md#published-1971-edition) | Identification and pagination of the scan. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded full-paper inspection and limits. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative bound on an irreducible monic minimizer. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant term and inapplicability of the coefficient lemma endpoint concern. |
| [Finding](#finding) | [Schauz](../../literature/pdf/Sch21b--arxiv-v2.pdf#page=2) | Definition 2.1 and (1) with all increments in the group. |
| [Finding](#finding) | [Entropy triangle](../../literature/pdf/Tao10d--arxiv-v5.pdf#page=5) | Theorem 1.10 (16) for additive groups. |
| [Finding](#finding) | [Difference form](../../literature/pdf/Tao10d--arxiv-v5.pdf#page=8) | Independent three-variable entropy inequality on p. 8. |
| [Finding](#finding) | [Chain rule](../../literature/pdf/MT10--arxiv-v2.pdf#page=4) | Lemma IV, conditioning inequality (5) and ordered sum. |
| [Finding](#finding) | [Entropy specialization](../../literature/pdf/MT10--arxiv-v2.pdf#page=5) | Submodularity of finite joint entropy with empty value zero. |
| [Finding](#finding) | [Walkden §7.2](../../literature/pdf/Wal18.pdf#page=63) | Printed pp. 62–65, metric, Theorem 7.2.1 and diagonal compactness proof. |
| [Finding](#finding) | [Representation](../../literature/pdf/Wal18.pdf#page=64) | Statement of Theorem 7.2.1 for normalized positive functionals. |
| [Finding](#finding) | [Compactness](../../literature/pdf/Wal18.pdf#page=65) | Proposition 7.2.4 and its proof through PDF p. 66, including iterated spaces of laws. |
| [Finding](#finding) | [Tao10 Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl) | Uniform density in the proof of the qualitative character criterion. |
| [Finding](#finding) | [Tao10 Proposition 9](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Product kernel and unit integral in the proof, with the separate Lipschitz error estimate excluded for the reason above. |
| [Finding](#finding) | [Discrete entropy](../../literature/pdf/Li26.pdf#page=1) | ArXiv v2, order-one formula. |
| [Finding](#finding) | [Mahler measure](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) for the product formula. |
| [Finding](#finding) | [Subadditive limit](../../literature/pdf/DGB16.pdf#page=9) | Printed p. 620, Lemma 2.2(a)–(b) for trajectories. |
| [Finding](#finding) | [Jensen inequality](../../literature/pdf/BV04.pdf#page=91) | Printed p. 77, (3.5) on the positive support in v76 (15). |
| [Finding](#finding) | [Log-sum-exp](../../literature/pdf/BV04.pdf#page=107) | Example 3.25 and the simplex boundary in the entropy comparison. |
| [Finding](#finding) | [Matrix and density formulas](../../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Pages 1–2, complex Gram determinant and real normal density. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 on printed pp. 200–201 and the counting-measure specialization. |
| [Finding](#finding) | [Place conventions](../../literature/pdf/CZ05.pdf#page=2) | Preprint pp. 2–3, (1.3), logarithm signs and absolute heights. |
| [Finding](#finding) | [Corvaja and Zannier](../../literature/pdf/CZ05.pdf#page=7) | Proposition 2 and (2.8) at multiplicatively independent powers. |
| [Finding](#finding) | [Smyth reciprocity](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses, product, strict threshold and conclusion. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities for the source checks. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active unrestricted objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and total positive measure without degree normalization. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common objective. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC, same-law test, rational parameter and order of limits. |
