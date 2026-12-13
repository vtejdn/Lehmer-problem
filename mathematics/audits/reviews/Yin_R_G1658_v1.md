---
author: Yin
---

# Independent review of the cost of additive lifts through Frobenius congruences

<a id="finding"></a>
## Whole-proof finding for C926 v24

At 2026-12-13T08:58 UTC I completed this independent review for Yin of the [fixed candidate](../../claims/Yin_C_G0926_v24.md#statement), lines 1–396, SHA256 `804F01758F4EF32080C75A99371D537EC8D91CCA0CF649FC5FB73AD429108850`.
I was the reviewing agent, outside the development of this proof, with no proposer discussion or defense.
I worked from the assigned text, the contracts, the mathematical inputs and the cited sources.
I formed my findings on the proof and its premises before comparing the project review findings listed below.

**I recommend acceptance of (1)–(9) and the accompanying deductions at their stated scope.**
I found no gap in the argument, unresolved necessary input or circular dependence.
The Gaussian exclusion for sums uses the centered independent case, and the posterior estimate isolates an expectation whose required lower bound remains open.
This finding makes no adoption decision and covers neither other revisions nor completion of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [common](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer problem.

### Substitution and the chain

The total logarithmic measure is positive since otherwise the integral monic polynomials on the full powered lists would have bounded coefficients and only finitely many possible roots, forcing a repeated power.
This is the unit case of [Kronecker's criterion](../literature/Smy08/Yin_U001.md#smy08-height-normalization).
Inversion pairs distinct conjugates, so \(d\) is even and at least two.
Degree preservation gives each full list as the roots of the corresponding minimum and gives total log measure \(b\mu\) at power \(b\).

For the coefficient map sending the roots of a monic polynomial \(P\) to their squares, the output at index \(i\) is \(c_i^2+2H_i(c)\) with integral \(H_i\).
Indeed the powered polynomial evaluated at \(X^2\) is \((-1)^dP(X)P(-X)\), with paired off-diagonal terms and the indicated diagonal modulo two.
This fixes integral vectors modulo two and gains one digit on differences divisible by \(2^u\) for \(u\ge1\), since corresponding entries have even sum.
Thus the first digit and \(k-1\) gains give [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) at \(a=2^{k-1}\), with no separability condition modulo two.
Evaluation at \(\beta^2\) kills \(Q\) modulo \(qO\), and the power-basis presentation gives compatible ring substitutions at all divisors, even the trivial quotient if \(m_0=1\).
Reduction modulo two gives squaring on elements, whereas \(F_q(2)=2\ne 4\bmod qO\) for \(q\ge4\).
The unit inverse belongs to \(O\), so intertwining holds for every integral power of \(T\).

The map of successive differences is additive and onto by choosing the coordinates in order starting at zero.
It gives exactly the index \(\prod_{j=1}^{n-1}m_j^d\), with no restriction at \(j=0\).
The diagonal powers and their inverses preserve \(L\) and its projected lattices by intertwining.
Every projection has full rank in its coordinate space by finite index.
Normality gives the singular values as the moduli of the conjugates, hence total expansion at most \(\sum_{j=0}^{n-1}2^j\nu=M_n\).
The irreducible degree-\(d\) polynomials have distinct measures and are therefore pairwise coprime.
The resulting polynomial projectors over \(\mathbb Q\) split every rational invariant subspace into whole coordinates.

### Why the last coordinate survives in (1)

The sum of \(k-n+j\) from \(j=1\) to \(n-1\) is \((n-1)(k-n/2)\), giving the stated \(c\).
The full and empty sets tie at zero excess, so a largest maximizer is nonempty.
When a tail is missing, the kernel for appending the next coordinate is exactly \(m_jO\) since the preceding coordinate is retained, and any such entry extends through the remaining congruences.
This remains true with gaps earlier in the projection.
Orthogonal quotient volumes add \(d\log m_j\) to the log volume at that step.
The tail mean is at least the overall mean including the initial zero, so appending the tail contradicts maximality or the tie break.
Deleting any nonempty \(J\subseteq I\) gives a primitive kernel in the \(J\)-space of log volume \(l(I)-l(I\setminus J)\ge d|J|c\).

I checked the [filtration](../../claims/Yin_C_G0926_v1.md#filtration) and [crossing argument](../../claims/Yin_C_G0926_v1.md#crossings) also for reducible actions.
Saturation minimizes volume in each rational span, and bounded basis wedges give finitely many such spans at fixed rank.
Orthogonal projection after quotienting by the intersection and saturation of the sum give submodularity, hence the unique nested primitive vertices by minimization against supporting lines.
Lifting sublattices within a segment gives semistable graded pieces.
Subtracting the primitive kernel ordinate bounds a rank-\(i\) quotient above in log volume by \(i\lambda_{\rm last}\), giving the corresponding dual lower bound by basis extension.

The two rational flags split by successive complements in their intersections.
The upward positions of the resulting permutation count each crossing rank, so summing their slope increases counts the jumps with precisely those multiplicities.
In exterior degree equal to their number, selecting all upward positions uniquely maximizes the increase.
Triangular factors can only decrease weight unless each factor stays in its own block.
The maximal block survives with decomposable factors and a nonzero integral scalar on the primitive tensor lines, since the entries are integral minors in adapted lifts.
Changing to orthogonal lifts has identity diagonal on the graded pieces and preserves this block.
The semistable wedge bounds on the pieces and their duals give norm at least the exponential of the weighted sum of jumps, bounded above by the exterior norm.
Degree zero covers the empty sum.

At the first nonzero invariant vertex, possibly the whole space, the initial mean is at least \(c\) by the kernel estimate.
If its last segment has slope \(\lambda_i\), then \(\lambda_i\ge c\) and every preceding cut has positive crossing rank.
Thus \(\lambda_i-\lambda_1\le M_n\) even if \(i=1\), giving \(\lambda_1\ge c-M_n=\log\gamma_n\).
The [v22 projection](../../claims/Yin_C_G0926_v22.md#projection) motivates the method.
The additional tail argument here is what ensures that the last coordinate survives.

### External estimates and their normalization

I accept the two inputs from Letwin, Reis and Rothvoss, [LRR26, arXiv:2610.29238v2, pp. 1–3](https://arxiv.org/pdf/2610.29238v2#page=2), at the following scopes.
I checked the definitions and statements, the two application proofs and the construction of the forward lift in [§3, pp. 11–14](https://arxiv.org/pdf/2610.29238v2#page=11).
In particular, at determinant at most one the trial matrix \(eI\) gives potential at least \(1/(2e)\).
Gaussian domination gives upper semicontinuity at singular supports and decay of the potential at both trace extremes.
Variation within the maximizing image gives (3.8), forcing the support to span that image.
The shifted covariance inequality and the density Hessian then give curvature at least \(2\pi/e\).
Projection onto the complement inherits weak stability of the dual by intersection, and summing along the fibres first gives the requisite constant periodization for the product density.
I did not re-audit the entire paper or the original proofs of its convex or spectral comparisons.

For [Corollary 4.4 (4.6), pp. 19–20](https://arxiv.org/pdf/2610.29238v2#page=19), the weakly stable lattice is \(D/\gamma\) itself, since its rank-\(i\) volumes are at least one.
The source applies the lift to its dual.
Pullback preserves the torus Rayleigh quotients, giving the stated min–max direction against the Gaussian spectrum.
At time \(1/(4\pi r^2)\), eigenvalues \(4\pi^2\|v\|^2\) give exactly the weights of \(\Theta_r\), and Gaussian frequency spacing \(2\pi/e\) gives the geometric ratio \(e^{-1/(2er^2)}\).
With \(r=t/\gamma\) the log bound is \(h\psi(\gamma^2/(2et^2))\).
All uses meet the dimension convention on p. 2 since \(h=d|I|\ge d\ge2\) or \(h=d\).
For the general sentence at lines 115–119, take the orthogonal sum of two copies of a rank-one scaled lattice of spacing at least one.
Every nonzero vector has length at least one and the covolume is at least one, so the sum is weakly stable.
Its Gaussian mass is the square of that in rank one, giving the same estimate per dimension.
Using \(h/d\le n\) proves the second half of (1) with the same \(I\) for all \(t>0\).

For [Theorem 1.2, p. 4](https://arxiv.org/pdf/2610.29238v2#page=4) and [§4.1, p. 15](https://arxiv.org/pdf/2610.29238v2#page=15), weak stability is required of the **dual**.
The even lift is centered, and periodicity, uniformity and subadditivity bound the covering radius by twice its expected norm.
Lemma 2.1(v) for the Euclidean ball supplies the factor \(1/\sqrt{2\pi/e}\), giving \(\sqrt{2e/\pi}\) overall.
In each normal metric of covolume one the single irreducible action has slope range at most \(\nu\) by v1 (2), with mean zero.
Thus the least slopes of \(O\) and \(O^*\) are at least \(-\nu\), the latter by the quotient bound.
The dual of \(e^{-\nu}O\) is \(e^\nu O^*\), as required.
Scaling back and using \(\mathbb E\|G\|_2\le\sqrt d\) gives exactly \(C\sqrt d\) with \(C=e^\nu\sqrt{2e/\pi}\).

### The minimum and the translated estimate (2)–(3)

In the Hermitian complexification, normality and simplicity make the embedding lines orthogonal and conjugate weights equal.
Counting both members of each complex pair gives the real Gram determinant \(|\det V|^2\prod_\sigma w_\sigma\) for the power-basis Vandermonde matrix \(V\).
Thus \(\prod_\sigma w_\sigma=|\operatorname{disc}Q|^{-1}=\rho^{-d}\) with no extra complex factor.
The product of the bases \(\rho w_\sigma|\sigma\beta|^{2r}\) is one by the unit norm.
Each new metric therefore has covolume one and is normal, with last norm exactly \(\|\beta^r z\|\).
Grouping the monomials of any representative of \(u\) by exponents modulo \(B\) supplies all the chains since \(2^{n-1}=B\).
Positive definiteness and discreteness give minima also for arbitrary fixed real centers.

For each sum retain one minimizing tuple and project each chain and its center together.
The surviving last coordinates recover the sum even if the choices of \(I\) differ across chains.
This injects the selected tuples into the product of projected lattices and can only increase their Gaussian weights.
The [periodization in v5](../../claims/Yin_C_G0926_v5.md#duality) has Fourier coefficients \(t^h e^{-\pi t^2\|y\|^2}/\operatorname{vol}D\), by unfolding and the [one-dimensional Gaussian transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) with parameter \(t^{-2}\), as in [C914 v26](../../claims/Yin_C_G0914_v26.md#uniform).
Polynomial lattice counting growth gives absolute convergence and local domination for the derivatives used below.
Positivity gives the centered maximum for each translate and the zero frequency gives the centered lower bound.
This proves (3) by multiplication over \(B\) factors for one fixed array \(b\) throughout the sum over \(u\).

### Both tails in (4)

Maximality gives \(q\le\mu^{-1/2}<2q\), hence \(1/(8q)<\nu\le1/(2q)\), including \(\mu=1/16\).
With \(n=\lceil\sqrt k\rceil\) in the allowed range, \(Bn=q^{o(1)}\) and \(M_n\le B/q=o(1)\).
In particular \(\log\gamma_n^2=2\log q-2\log q/n-(n-1)\log 2-2M_n=(2-o(1))\log q\).
The chosen \(t^2\) makes the argument \(2\log(Bn)\), so \(Bn\psi\le Bn/((Bn)^2-1)=o(1)\) there.
Every sum of cost at most \(R\) contributes at least \(e^{-\pi R/t^2}\).
By the zero frequency each atom of \(X\) has probability at most \(s^{-d}\).
For \(R/d=\gamma_n^2\log s/(8\pi e\log(Bn))\) this gives \(\Pr[J(X)\le R]\le\exp(-d\log s/2+o(d))\) and \(R/d\ge q^{2-\epsilon}\) eventually.

For the upper construction, changing an earlier entry by \(m_{j+1}O\) preserves the outgoing residue by substitution and the incoming one by divisibility.
All the reductions may therefore be made together.
Covering in the individual metric gives the stated bound after multiplication by the modulus.
Reducing the last entries for \(r\ne0\) changes their weighted sum by an element of \(aO\).
The opposite correction at \(r=0\) preserves the last congruence and gives norm at most \(\|u\|+(B-1)Ca\sqrt d\) by the last-metric identity.
The squared moduli sum to at most \(4a^2/3\) per chain before the last entry.
Using the squared triangle bound at \(r=0\) gives coefficient
\(4B/3+B-1+2(B-1)^2=2B^2-5B/3+1\le3B^2\), also for \(n=2\).
Consequently the deterministic overhead is \(o(dq^{2+\epsilon})\).
The two log Hessians at zero in v5 give \(2\pi\operatorname{Cov}(D_{O,s})/s^2\preceq I\) by positivity of the dual covariance after rescaling.
The mean is zero, so the trace gives \(ds^2/(2\pi)\) as an upper bound on the second moment.
Markov's inequality for the remaining \(2\|X\|^2\) gives a tail \(O(q^{-3/2-\epsilon})\).
Both arguments are uniform in the metric and need no relation between \(d\) and \(q\).

### What is lifted in (5)

I checked the ghost polynomial and the forward calculation of [Hesselholt, Hes05, Lemma 1 (Dwork), pp. 1–2](https://math.mit.edu/~larsh/papers/s03/wittsurvey.pdf#page=1).
Putting the divisors \(2^h\) into the ghost polynomial at \(2^i\) gives the displayed terms after indexing variables by \(h\).
The source assumes endomorphisms lifting Frobenius on the coefficient ring.
Here the citation identifies the calculation, and the proof uses only finite substitution, with no endomorphism of \(O\) lifting Frobenius assumed.

Write \(\ell-r=Bc'\) with \(c'\in\mathbb Z\).
The shift exponent at level \(j\) is \(2^jc'\), integral even for negative shifts.
The inactive levels are zero.
If activation is after level zero, then \(m_j=2^h\) at activation, so the entry vanishes at the required precision.
For \(y\) representing \(F_q(x)\), \(y-x^2\in2O\).
If two elements agree modulo \(2^iO\), \(i\ge1\), their sum is even, so the difference of their squares lies in \(2^{i+1}O\).
After \(b\) squarings one has \(y^{2^b}\equiv x^{2^{b+1}}\pmod{2^{b+1}O}\), including \(b=0\).
Multiplication by \(2^h\) gives \(m_j\) when \(m_{j-1}=2^{h+b}\), and gives \(q\) in the extra step with \(b=k-1-h\).
The shift doubles under substitution, and the last entry times \(\beta^r\) is exactly \(A\).

Thus for integral multipliers \(c_i\) the sum
\[
 \sum_i c_i 2^{h_i}\beta^{2\ell_i}x_i^{2a/2^{h_i}}
\]
is an element of \(O\) representing the substituted image of the sum modulo \(qO\).
The multipliers stay linear, including signs and zero.
This asserts neither squaring of the assembled sum nor a norm estimate for this extra lift.

For nonzero \(x\) on an active level, the product of the quantities raised to \(\theta_j\) in line 262 is \(|Nx|^{2a/2^h}\ge1\).
Their arithmetic mean \(D=\rho\|A\|^2/(4^h d)\) is at least one.
Concavity gives \(4^h d D^{\theta_j}/\rho\le4^h dD/\rho=\|A\|^2\), with equality at the last level.
Zero terms and inactive levels are immediate, and scaling the whole chain scales both squared norms by the same square.

### Number of samples and centering in (6)

The choices are independent across terms, including any random shifts and multipliers within their data.
For each realization at a fixed level only one chain per term can contribute before centering.
Summing its uncentered squares over \(r\) thus costs at most \(\|A_i\|^2\).
Subtracting the squared means after taking expectations gives the variance bound even when the centered contributions occupy several chains.
Independence kills cross terms for each coordinate, and summing over \(n\) levels proves (6).
Vanishing of those centered cross terms suffices for this step.
All expectations exist by (5) and the finite second moments.

The array \(b_{r,j}=\mathbb EZ_{r,j}\) of chain means is deterministic here.
The realized chains are feasible for their sum, so \(\mathbb EJ_b(U_0)\le n\sum_i\mathbb E\|A_i\|^2\).
The comparison weights in (3) have finite positive sum, and after normalization the displayed expectation bound gives finite cross entropy.
Summing \(p\log(q'/p)\le q'-p\) first over finite portions of the support for the normalized comparison law \(q'\) justifies the [countable inequality](../../claims/Yin_C_G0926_v5.md#entropy-proof).
This gives exactly \(\pi n/t^2\) on the separate energies and the additive \(dBn\psi\) term.

For independent centered terms the separate energies sum to \(\mathbb E\|U_0\|^2\).
Independent fair signs drawn independently of all term data give one such centering.
At \(t^2=ns^2\) the energy term cancels the penalty.
The argument of \(\psi\) is \(q^{3/2-o(1)}\), and the factor \(Bn=q^{o(1)}\) is absorbed using \(\psi(x)\le e^{-x}/(1-e^{-x})\).
For the Gaussian law the penalized entropy per degree is exactly \(d^{-1}\log\Theta_s(O)\ge\log s\).
This exclusion holds for every finite number of terms per input, without a growth restriction.
Centering only the sum does not justify the energy identity.
For example, opposite deterministic terms can cancel all their energy in the sum.
For correlated terms even centered random opposites can do this.
The relaxed minimum in (2) permits addition in the chains before taking norms and gives no reverse comparison to the separate energies.

### Posterior information in (7)–(9)

The observation is onto by varying \(Y\), and its kernel has rank \(2d\) and index \(q^d\), including for singular substitution.
For fixed \(u\) the second coordinates lie in a translate of \(qO\) with residue \(-F_q(u)\).
On \(S_K\), the two inequalities \(J(u)/K\le\|(u,v)\|^2\) and \(\|v\|^2\le\|(u,v)\|^2\) split the weight at width \(2s\) into an upper bound with denominators \(8Ks^2\) and \(8s^2\).
Use the centered maximum on that translate and (3) on the first factor.
The second factor has least slope at least \(\log q-\nu\).
The two arguments in (7) follow with denominators \(16eKs^2\) and \(16es^2\), respectively.

For the conditionally independent copy let \(P_U(U)\) denote the realized fibre mass.
Since \(S_K\subseteq\Gamma\) contains zero,
\[
 A_K(Z)=\frac{\sum_{w\in S_K}p(Z+w)}{P_U(U)}
 \ \ge\ \frac{p(Z)}{P_U(U)}>0 .
\]
This makes \(-\log A_K\) integrable since \(H(Z\mid U)\le H(Z)<\infty\).
Subtracting its expectation from \(H(Z\mid U)\) gives the expected log of the sum of ratios in line 355, nonnegative because of the zero term.
Writing the log as twice the log of a square root, using subadditivity of the square root and Jensen, bounds this expectation by
\[
 2\log\sum_{w\in S_K}\sum_z\sqrt{p(z)p(z+w)} .
\]
Nonnegativity allows the interchange.
Completing the square leaves a shift by \(w/2\) of \(O^2\) at width \(s\) and the factor \(e^{-\pi\|w\|^2/(4s^2)}\).
The centered maximum bounds the shift ratio by one and the resulting sum converges on \(O^2\).
This gives exactly (8) without treating \(S_K\) as a subgroup.

For fixed \(0<\delta<1\), the two arguments in (7) have orders \(q^{1/2+\delta-o(1)}\) and \(q^{3/2-o(1)}\) at \(s^2=\sqrt q\).
The bound on \(\psi\) absorbs \(2Bn\) and the second term with any fixed exponent loss \(0<\eta<\delta\), proving the explicit uniform interpretation of (9).
At \(s_0^2=4q\) the powers become \(\delta-o(1)\) and \(1-o(1)\).
For the lower side of [v9 (I)](../../claims/Yin_C_G0926_v9.md#entropy-proof), finite log sums of likelihood ratios for differences in \(\Gamma\) including zero are convex in the sampled pair and nonnegative.
Jensen at mean zero and increasing the finite sets give \(H(Z\mid U)\ge\log\Theta_{s_0}(\Gamma)\).
The zero frequency gives \((2\sqrt q)^{2d}/q^d=4^d\) as a lower bound for this mass, hence \(h_{q,s_0}\ge\log4\).

### Consequences and limits

If the [v9 test](../../claims/Yin_C_G0926_v9.md#test) had \(h_{q,s}\ge e^{-\epsilon_q\sqrt q}\) on the indicated subsequence with \(\epsilon_q\to0\), (9) would give at least \(\tfrac12e^{-\epsilon_q\sqrt q}\) for \(\mathbb E[-\log A_K]/d\) there eventually.
The factor two changes the exponent coefficient by only \((\log 2)/\sqrt q\).
This expectation records the log ratio of full fibre mass to mass within the allowed differences, averaged at the observed point.
The comparison at the larger width gives no smaller-width lower bound.

For the sufficiency interpretation I checked the quantifier over every shrinking sequence.
If the gap failed, take integer polynomials with positive log measures tending to zero and remove zero roots.
Below multiplicative measure two the content and the absolute leading and constant coefficients of all primitive irreducible factors are one.
Some unit factor thus has positive log measure at most that of the polynomial.
At a degree drop the [norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) gives a unit of strictly smaller degree and divides the positive log measure by \([L:\mathbb Q(\xi)]\), where \(L\) is the power field and \(\xi\) the relative norm into \(L\).
This follows by grouping extensions of each embedding of the power field, all giving the same modulus.
I accept the [Smyth bound](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at its recorded primary statement on p. 169.
The terminal unit eventually has multiplicative measure below the real root of \(x^3-x-1\), hence is reciprocal.
In v9 the images of the first \(d/2\) power-basis elements are distinct even powers in that basis modulo \(q\).
Thus the image has size at least \(q^{d/2}\), giving first-axis slope at least \(\frac12\log q\) while the second axis has slope \(\log q\).
The same crossing estimate gives least graph slope at least \(\frac12\log q-3\nu\).
The full-fibre square-root comparison in v9 (I) averages the squares of the conditional square-root sums, giving the upper log mass at \(2s\).
Consequently v9 (K) bounds \(h_{q,s}\) by \(2\psi(\sqrt q\,e^{-6\nu}/(8e))\), incompatible with the proposed lower bound.
The [v16 examples](../../claims/Yin_C_G0926_v16.md#scope) have either odd cyclotomic order, hence coincident powered minima, or a fixed quadratic unit with \(\nu=(q/2)\log\alpha\) growing.
Neither supplies a shrinking sequence.
Large cancellation and the unrestricted gap remain unresolved by v24.

### Source completeness and prior evidence

The direct source passages support the uses above, including the distinction between the finite calculation in (5) and the external estimates actually invoked.
I found no outstanding attribution affecting this argument.
After checking the premises I compared [R1126](Yin_R_G1126_v1.md#finding) for powering and descent, [R1491](Yin_R_G1491_v1.md#finding) with its [source correction](Yin_R_G1491_v1.md#source-recheck) for the filtration and crossings, [R1584](Yin_R_G1584_v1.md#finding) for Gaussian duality and countable entropy, and [R1606](Yin_R_G1606_v1.md#finding) for substitution, the two fibre bounds, the external estimate and the test.
I also compared [R1620](Yin_R_G1620_v1.md#finding) on complex coordinates, [R1634](Yin_R_G1634_v1.md#finding) on the examples' scope and [R1646](Yin_R_G1646_v1.md#finding) on projection.
Their relevant bindings agree with these uses.
The new selection of a projection, additive lifts, cost estimates and posterior restriction were checked directly here.
This is a mathematical review at the indicated source depth, without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [One-order experiment](../../claims/Yin_C_G0926_v24.md#statement) | Full hypotheses, definitions, conclusions (1)–(9), normalizations and limits, including the dyadic window. |
| [Finding](#finding) | [Chains](../../claims/Yin_C_G0926_v24.md#chains) | All allowed lengths, moduli, metrics and expansion parameters. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0926_v24.md#projection) | Index, automorphism, last-coordinate selection, kernels, invariant vertex and both bounds in (1). |
| [Finding](#finding) | [Gaussian estimate](../../claims/Yin_C_G0926_v24.md#gaussian) | LRR26 v2 (4.6), weak stability, rank convention and width scaling in (1), (3) and (7). |
| [Finding](#finding) | [Minimum cost](../../claims/Yin_C_G0926_v24.md#cost) | Embedding weights, covolumes, last norm, all sums, translated minima and attainment in (2). |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0926_v24.md#count) | Injection, orthogonal contraction, arbitrary fixed centers, product and constant in (3). |
| [Finding](#finding) | [Typical cost](../../claims/Yin_C_G0926_v24.md#typical) | Both tails in (4), uniformity, LRR26 v2 Theorem 1.2, dual scaling, construction and all constants. |
| [Finding](#finding) | [Shifted powers](../../claims/Yin_C_G0926_v24.md#powers) | Ghost attribution, active levels, signed shifts, representative independence, extra lift, integral multipliers and (5). |
| [Finding](#finding) | [Independent terms](../../claims/Yin_C_G0926_v24.md#sums) | Random assignments, variance, finite moments, countable entropy, centering, unrestricted finite counts and limits of (6). |
| [Finding](#finding) | [Actual posterior](../../claims/Yin_C_G0926_v24.md#posterior) | Conditional copy, reflected kernel, translated fibres, both scales in (7), expectation and factor two in (8). |
| [Finding](#finding) | [Growing window](../../claims/Yin_C_G0926_v24.md#window) | Uniform error in (9), exponent losses and both estimates at the larger width. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v24.md#limits) | Necessary expectation on the same subsequence, cancellation, singularity, comparison families and open scope. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full-list dyadic congruence (3), degree and measure, small-factor selection and descent for the v9 comparison. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction at two with arbitrary residue multiplicities. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit norm descent and multiplicity in total measure for the sufficient test only. |
| [Finding](#finding) | [v1 slope bounds](../../claims/Yin_C_G0926_v1.md#statement) | Normality, total expansion and the exact conclusions of (1)–(2). |
| [Finding](#finding) | [v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive vertices, quotient volumes, semistable pieces and dual bounds. |
| [Finding](#finding) | [v1 simultaneous jumps](../../claims/Yin_C_G0926_v1.md#crossings) | All cuts, extremal integral exterior component and norm argument. |
| [Finding](#finding) | [v5 Gaussian law](../../claims/Yin_C_G0926_v5.md#gaussians) | Scale, translates, dual and normalized covariance. |
| [Finding](#finding) | [v5 probabilities](../../claims/Yin_C_G0926_v5.md#probabilities) | Countable entropy in nats and centering. |
| [Finding](#finding) | [v5 least slope](../../claims/Yin_C_G0926_v5.md#slope) | Infimum over sublattices in their own spans. |
| [Finding](#finding) | [v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, maximum over translates, zero frequency and covariance upper bound. |
| [Finding](#finding) | [v5 cross entropy](../../claims/Yin_C_G0926_v5.md#entropy-proof) | Positive comparison probabilities on a countable space with finite cross entropy. |
| [Finding](#finding) | [v9 substitution](../../claims/Yin_C_G0926_v9.md#substitution) | Compatible quotient map and possible singular reduction. |
| [Finding](#finding) | [v9 lifts](../../claims/Yin_C_G0926_v9.md#lift-distance) | Full inverse image of the given residue in the order. |
| [Finding](#finding) | [v9 graph](../../claims/Yin_C_G0926_v9.md#frobenius-lattices) | Reflection, kernel and axis conventions. |
| [Finding](#finding) | [v9 slope](../../claims/Yin_C_G0926_v9.md#scaled-lattice) | Graph expansion and axis lower bounds used in the test. |
| [Finding](#finding) | [v9 observation](../../claims/Yin_C_G0926_v9.md#observed-sum) | Common metric and original lattice pair conditioned on a residue. |
| [Finding](#finding) | [v9 (I)](../../claims/Yin_C_G0926_v9.md#entropy-bounds) | Both mass comparisons and Gaussian widths. |
| [Finding](#finding) | [v9 fibre proof](../../claims/Yin_C_G0926_v9.md#entropy-proof) | Truncation, convexity, conditional square-root sums and completing the square. |
| [Finding](#finding) | [v9 (K)](../../claims/Yin_C_G0926_v9.md#precision) | Upper estimate used in the sufficient implication only. |
| [Finding](#finding) | [v9 external input](../../claims/Yin_C_G0926_v9.md#external) | LRR26 v2 Corollary 4.4, exponent and scaling. |
| [Finding](#finding) | [v9 weak stability](../../claims/Yin_C_G0926_v9.md#weak-stability) | All nonzero sublattice volumes, including full rank. |
| [Finding](#finding) | [v9 dyadic window](../../claims/Yin_C_G0926_v9.md#dyadic-window) | Precision choice, powered measure interval and small-width exponent. |
| [Finding](#finding) | [v9 second test](../../claims/Yin_C_G0926_v9.md#test) | Universal shrinking sequences, permitted common metrics, subsequences and the sufficient lower bound. |
| [Finding](#finding) | [v10 conventions](../../claims/Yin_C_G0926_v10.md#metrics) | Both embeddings of each complex pair and normal realizations. |
| [Finding](#finding) | [v10 volume](../../claims/Yin_C_G0926_v10.md#trace) | Real Gram volume and diagonal scaling for normal metrics only. |
| [Finding](#finding) | [v16 examples](../../claims/Yin_C_G0926_v16.md#statement) | Coincident cyclotomic minima and the fixed original quadratic measure only. |
| [Finding](#finding) | [v16 limits](../../claims/Yin_C_G0926_v16.md#scope) | Comparison with the shrinking window only. |
| [Finding](#finding) | [v22 projection method](../../claims/Yin_C_G0926_v22.md#projection) | Invariant coordinate spaces and quotient argument as method provenance only. |
