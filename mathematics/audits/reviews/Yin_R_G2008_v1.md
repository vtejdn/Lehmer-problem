---
author: Yin
---

# Independent review of the binary residue and periodic Fourier bounds in C933 v66

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T00:30 UTC I found the full [statement of C933 v66](../../claims/Yin_C_G0933_v66.md#statement) mathematically supported, including the finite mask estimates, every stated Rényi rate and the periodic bounds for each fixed positive power.
I checked the opening summary, (1)–(16), the intervening assertions and the final comparisons and limits.
The improvement over v62 concerns the unconditional error at sufficiently small positive measure.
It leaves the extra sequential cost under conditioning open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the fixed path and digest, the Task and allocation context, the earlier version to compare and the questions to test.
Before inspection I verified working-file SHA-256 `910CBFB8C132040DCC73C178BB87084E57D0EDC4AE6863B1A761C8C80939220E`.
This finding covers the 27,558 bytes on lines 1–472 before any decision append.
I read the applicable rules and Task materials, worked through v66 and the mathematical passages it cites and formed my first findings before opening prior review findings.
I treated mentions of previous checks in the fixed text as references to verify.
I then checked the source passages, applicable decisions, earlier findings, relationships and bindings at the scopes below.
There was no local `mathematics/erratum.md` or relevant pending objection.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Positive Gaussian mixtures

The bit amplitude is the absolute cosine, and integration of the tangent bound up to the centered angle gives (7), with the endpoint handled by continuity.
For \(W>0\), the Jacobian of the stated change of variables is \(r^{d/2}\sqrt{\det W}\), so the density integrates to one and has covariance \((2rW)^{-1}\).
Writing \(v=(W')^{-1/2}u\) gives \((W')^{-1/2}W(W')^{-1/2}=I-vv^{\mathsf T}>0\) with \(\|v\|^2=p\).
Thus \(0\le p<1\), \(\det W/\det W'=1-p\), and \(p=0\) forces \(u=0\).
Since \(W'a=u\) and \(a^{\mathsf T}W'a=p\), the change of quadratic forms gives exactly \(t^2-2st+ps^2\) in (8).

For \(|t|\le1/6\) even the extreme prediction \(\theta=-1/2\) gives \(|t+\theta|\le2/3\).
On this range the nearest-integer distance is at least half the absolute value.
The choice \(s=-\theta\) leaves exponent \(-r(1-p)\theta^2\) in (10), so the central coefficient is at most \(\sqrt{1-p}\).
For \(0<p\le1/2\), the choice \(s=z/p\) on the outer interval starting at \(z=\pm j/6\) gives derivative \(2(|t|-|z|/p)\le0\) in \(|t|\) for the exponent divided by \(r\).
Here \((j+1)/6\le2|z|\le |z|/p\) includes \(j=1\) and \(p=1/2\).
The endpoint value gives the stated exponent \(-r(1-p)j^2/(36p)\).
These intervals and the central one cover the line, including shared endpoints.

Each branch has a center fixed by the old center and observation before testing the integration point.
Keeping every branch everywhere preserves the upper bound by positivity.
The positive coefficients for both tails are summable for every fixed \(r>0\), since \((1-p)/p\ge1\) in (9).
At any one step all output densities have the same finite peak independent of center, so finite mixing mass also bounds the mixture pointwise.
The representative and shifts are Borel measurable.
In (11) division by the old density leaves \(\sqrt{r/\pi}\exp(-r(s-t)^2)\), with integral one, and the original mixing density has integral one as well.
This works for all \(p<1\) in the allowed range, including the stationary \(p=0\) update.
When \(p=0\) the selected weight is also one.

The exchange of integrals and sums after (11) uses nonnegative product-measurable functions on finite center measures, countable branch sets with counting measure and Euclidean spaces with Lebesgue measure.
These spaces are \(\sigma\)-finite.
I checked and accept [Tao11, Theorem 1.7.15](../literature/Tao11/Yin_U001.md#fubini) at statement scope for both orders of integration.
Consequently the next center measure has mass at most (9) times the previous mass at a selected step and exactly the previous mass at an omission.
Iteration for each finite mask takes finitely many steps regardless of its gaps.

### Full polynomial and endpoint leverage

The first \(d\) columns identify the integral power basis and \(v_d=(-P_0,\ldots,-P_{d-1})^{\mathsf T}\) determines every remaining polynomial coefficient.
On the reciprocal degree \(2g\) perturbations of C910 v16 this map has rank \(g\).
The full sequence enters the Gram calculation even when particular digits are omitted.
This meets the observation requirement without claiming that a particular masked law determines the polynomial.

For \(l=N-d\) the two lists in the kernel argument are bases over the integers by monic division and the free last \(l\) coordinates.
The unimodular change of basis and the two block eliminations give the same determinant, including \(D_d=1\).
Appending the next shift gives the **squared** minimum residual \(\min_Q\|PQ\|_2^2=D_{N+1}/D_N\) for real monic \(Q\) of degree \(l\).
Shifting an admissible multiplier preserves the norm and proves nonincrease.
Reflecting precisely the exterior factors preserves the boundary modulus and gives leading coefficient of modulus \(e^\mu\) after multiplication by \(Q\).
The finite circle norm identity then gives \(s_N\ge\mu\) even with unit-circle or zero roots.

The Taylor map is square and injective because its kernel in degrees below \(d\) consists of multiples of \(P\).
Its rows on \(V_N\) are the coefficients of the powers at the specified orders, including the single unit entry at \(i=h\) for a zero root.
Each squared row norm is at most \(N^{2h+1}\max(1,|\beta|)^{2N}\).
The row Gram determinant equals \(|\det T|^2D_N\) since \(V_N\) is real.
Multiplication of the row bounds gives exactly the exponent \(\sum_\beta m_\beta^2\) and exponential \(e^{2N\mu}\) in (13).
The fixed nonzero determinant of \(T\) costs only a constant at fixed \(P\).
Thus the nonnegative excess sum in (12) grows at most logarithmically and its nonincreasing summands tend to zero.
The resulting leverage \(p_i=1-e^{-2s_i}\) is eventually at most \(1/2\) by the strict bound on \(\mu\).
No such cutoff uniform in \(P\) or at equality in the measure restriction is used.

### Masks and entropy

For \(s>0\) small, the geometric comparison with ratio \(e^{-r/(108s)}\le1/2\) proves (2), including continuity at zero.
For \(y=(e^{2s}-1)^{-1}\ge1\), splitting the exponential in the derivative bound in half absorbs \((j^2y)^2\) and leaves a summable multiple of \(j^{-2}e^{-rj^2/72}\).
This justifies the Lipschitz bound at every fixed \(r>0\), including at zero.
Substitution of the leverage into (9) gives (15), also at \(p_i=0\) by definition.

Discarding early weights costs at most a fixed number of terms in the logarithmic main term.
The initial Gaussian has a positive minimum on the closed cube.
Applying the two updates in index order advances the common matrix by one column at every step.
Since \(s_i-\mu\) is nonnegative and nonincreasing, the sum over any \(k\) retained indices is bounded by the first \(k\) excesses starting at \(d\).
The bound in (12) at \(d+k\) is \(O_P(\log(2+k))\) independently of the final index.
This proves (14) also for empty or entirely discarded masks.
The base \(e^{-\mu}(1+E_r(\mu))\) is positive, so increasing it by any fixed positive amount absorbs the polynomial factor.

Integer Fourier orthogonality gives the mass integral and the independent difference gives the exact collision integral with squared cosines.
For \(k>0\), the \(m\) shifted copies at spacing \(b>\max A\) are disjoint.
Independent membership in one maximal fiber has probability \(M_A(P)^m\) and forces a single total residue.
Independent pairwise equalities within the copies have probability \(e^{-mH_2(Y_A)}\) and force a collision.
Both give lower bounds on the respective probabilities for the union.
With \(P,A,b\) fixed, the error divided by \(m\) tends to zero.
This proves the finite, degree-independent conclusions with \(L_1\) and \(L_2\) respectively, without inverting multiplication by \(X\).
The second loss is strictly smaller for \(\mu>0\), and both vanish at zero.

For every finite law the power-sum comparisons reverse on passing through order one, as does the sign of \(1-q\).
They put the entropies between the min-entropy and log support, with Shannon's case following by averaging and concavity.
The normalized rows of \(W_n^{-1/2}V_n\) are orthonormal, and \(W_n\ge I\) bounds the added radius of a unit cube by \(\sqrt d/2\).
Packing the disjoint cubes gives the stated volume with factor \(\sqrt{D_n}\), hence the upper rate \(\mu\) by (13).
The two independent block values have additive entropy at every order.
The map \((a,b)\mapsto a+X^n b\) only merges masses, including if \(X^n\) has a kernel.
This gives subadditivity also at \(0,1,\infty\), and the fixed-block argument with bounded remainder gives convergence to the infimum.
The rate bounds in (4) hold at fixed \(P\) and order.

### Periodic characters and pressure

Multiplication on coefficient columns modulo \(X^n-1\) uses \(S^{\mathsf T}\), so annihilation of the relation lattice is exactly \(P(S)x=0\) on the torus.
The eigenvalues of \(S\) are all the \(n\)-th roots of unity.
The admissibility condition therefore gives real invertibility, finiteness and the inverse-matrix description of the dual.
A nonintegral coordinate of \(P(S)^{-\mathsf T}b\) separates a nonzero class.
Translation in either finite group gives orthogonality, and the double sum gives equal cardinalities.
The trivial character contributes one to the sum of the amplitude powers, so \(Z_{n,A}(r)\ge1\).
Character averaging bounds each atom by \(Z_{n,A}(1)/|R_n|\), giving the stated periodic min-entropy bound.

For \(n\ge d\), the monic forward recurrence identifies the character coordinates with \(v_i^{\mathsf T}c(x)\) modulo one.
The condition \(2\rho\sum_j|P_j|<1\) gives injectivity on \(U_n\).
In an overlap the periodic lift of the difference has every entry of modulus below \(2\rho\) by the full Gram norm.
Its image under \(P(S)\) has integral entries of modulus below one, including across the end of the period.
Invertibility forces the difference to vanish.
This proves disjointness independently of the mask.

For each choice of centered representatives the two squared distances are bounded above using the two opposite shifts of those representatives, even at a tie.
Their average removes the cross term.
The geometric mean is therefore at least \(e^{-4r\rho^2}F_A(c)\), since the partial sum of squared shifts is bounded by the full Gram norm squared.
Integration on the symmetric ellipsoid gives (16) with volume proportional to \(D_n^{-1/2}\).
Combining (13) and (14) gives \(n\mu-|A|\mu+|A|L_r(\mu)\) and an \(O_{P,r}(\log(2n))\) error uniform over the masks.
This includes the empty mask with \(Z_{n,\varnothing}=|R_n|\).
The finitely many admissible \(n<d\) cost only a fixed increase in the constant.
In the absence of roots of unity every period is admissible and division by \(n\) gives the full-mask upper limit (6).
No asymptotic for \(\log |R_n|\) is needed.
For \(P=X^d\), \(W_N=I\) for \(N\ge d\), the full-interval residue retains just the first \(d\) bits once available and the periodic group is trivial.

### Source checks and comparison limits

The total natural logarithm agrees with Smy08 (1)–(2) and the Den09 measure convention, with no division by degree.
The height wording flagged in Den09 does not enter.
The shift Gram symbol \(|P|^2\) is bounded, nonnegative and positive off a finite set with logarithmic mean \(2\mu\).
Den09 Theorem 2 gives the indicated optional geometric mean comparison.
The proof of (12) is independent of it.
The finite kernel, reflection, cosine, Fourier, merging and character identities are all derived in v66.
The prior reviews of their antecedents cover only the earlier domains.
In particular no distinct-root determinant, injective power action, lower energy bound or hyperbolicity assumption is transferred to the general result.

I checked the original pages for the positive definite matrix inequality and Gaussian density in Nay18, the entropy definitions in Li26 and the use of subadditivity in DGB16.
DGB16 treats log cardinalities and v66 supplies the argument for the entropy sequences here.
BV20 Proposition 13 uses the indicated singular-value construction in the nontrivial contracting case.
Its entropy estimates supply no numerical premise.
The Tonelli reference above identifies the integration step implicit in v66.
I found no unresolved source premise or attribution at the checked scope.
The cited external works were checked for the indicated statements and uses without a recursive audit of their proofs.

For comparison I verified that the 25,302 bytes in v62 lines 1–493 and 498–499 together reproduce the digest recorded by [R2003](Yin_R_G2003_v1.md#finding).
The intervening four source notes include the \(P=X\) qualification for the earlier number-field count.
The current v62 decision covers arbitrary monic inputs in (1), the three rates in the irreducible setting and additional conditioned and quotient conclusions.
For the same largest fiber, \(B(\mu)=\mu-\tfrac23\mu^2+O(\mu^3)\) by the expansion of \(g(\sqrt p)\) at \(p=1-e^{-2\mu}\).
By (2), \(L_1(\mu)=o(\mu^3)\), so (3) improves both terms of the earlier maximum for sufficiently small positive \(\mu\) and fixed positive cubic constant.
This compares the bounds without asserting that such measures occur.
The proof supplies no exponential replacement in v62 (6) with its prescribed-index entropy and state costs, nor in its general ideal-chain estimates.

The two finite entropy lower bounds in the original ring have no polynomial-dependent remainder.
The periodic remainder and the onset of the leverage restriction may depend on \(P\).
The conclusions allow rates to approach zero along a hypothetical sequence of positive measures tending to zero.
Neither alternative in the joint contract follows, and failure of a stronger entropy mechanism alone would not refute G0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v66 statement](../../claims/Yin_C_G0933_v66.md#statement) | Monic domain, (1)–(6), small-measure estimate, finite masks, collision bound, all orders, admissibility and periodic min-entropy. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v66.md#origin) | Opening summary, scope of the proposed improvement and attribution as stated in the candidate. |
| [Finding](#finding) | [One observation](../../claims/Yin_C_G0933_v66.md#proof) | Cosine bound, Gaussian normalization, leverage range, (7)–(10), moving centers and both tails. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Exact identity (11), measurability, convergence and mass for arbitrary positive mixing measures of finite mass. |
| [Finding](#finding) | [Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | All coefficient observations, leverage, integral kernels, squared residual, monotonicity and reflection in (12). |
| [Finding](#finding) | [Taylor coefficients](../../claims/Yin_C_G0933_v66.md#taylor) | Isomorphism, zero and repeated roots, complex determinant, (13) and both conclusions of (12). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Initial cube, cutoff, gaps, summable derivative bound, (14)–(15) and the enlarged exponential base. |
| [Finding](#finding) | [Individual fibers](../../claims/Yin_C_G0933_v66.md#masks) | Torus inversion, independent difference and disjoint repetitions removing both finite errors. |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0933_v66.md#rates) | Entropy comparisons, support volume, deterministic merging and existence of every rate in (4). |
| [Finding](#finding) | [Periodic quotient](../../claims/Yin_C_G0933_v66.md#periodic) | Shift convention, finiteness, duality, Fourier bound, recurrence, injectivity and disjointness. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_G0933_v66.md#integration) | Symmetric translation estimate, exact volume in (16), (5)–(6), empty masks and short periods. |
| [Finding](#finding) | [Inputs and limits](../../claims/Yin_C_G0933_v66.md#inputs) | Source roles, earlier estimates, scope of improvement, dependence on the polynomial and degenerate cases. |
| [Finding](#finding) | [C209 domain](../../claims/Yin_C_G0209_v1.md#statement) | Squarefree domain and nonzero constant in the earlier finite comparison. |
| [Finding](#finding) | [C209 kernel](../../claims/Yin_C_G0209_v1.md#argument) | Monic division, integral basis, determinant equality and shift isometry. |
| [Finding](#finding) | [C209 (2)](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Distinct evaluation rows and discriminant compared with the Taylor rows. |
| [Finding](#finding) | [C209 selection](../../claims/Yin_C_G0209_v1.md#decision-complete-retained-proof-adoption) | Earlier proof and scope of its Toeplitz input. |
| [Finding](#finding) | [C287 domain](../../claims/Yin_C_G0287_v1.md#statement) | Fair bits, nonzero algebraic integer and conventions for the comparison function. |
| [Finding](#finding) | [C287 (10)–(13)](../../claims/Yin_C_G0287_v1.md#endpoint-gram-mahler-entropy) | Endpoint ratio, integral kernel equality and monic residual at the original scope. |
| [Finding](#finding) | [C287 Fourier integrals](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | Inversion for collisions and maximal masses before the separate basis-block estimates. |
| [Finding](#finding) | [C287 (16)](../../claims/Yin_C_G0287_v1.md#explicit-mahler-binary-comparison) | Small-measure expansion of the earlier function B. |
| [Finding](#finding) | [C287 selection](../../claims/Yin_C_G0287_v1.md#decision-isolated-whole-review-adoption) | Actual finite inputs and scope of the earlier reviews. |
| [Finding](#finding) | [C235 domain](../../claims/Yin_C_G0235_v1.md#statement) | Nonzero algebraic input with an expanding embedding in the earlier rate theorem. |
| [Finding](#finding) | [C235 merging](../../claims/Yin_C_G0235_v1.md#renyi-rates) | Independent pair, merging and the distinction from preservation under nonzero scaling. |
| [Finding](#finding) | [C235 selection](../../claims/Yin_C_G0235_v1.md#decision-complete-retained-proof-adoption) | Scope of the earlier all-order argument. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer requirement of the support count. |
| [Finding](#finding) | [C281 (1)](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Number-field cell comparison only. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Scope of the earlier grid estimate. |
| [Finding](#finding) | [C345 v579](../../claims/Yin_C_G0345_v579.md#statement) | Unit and digit-order setting of the earlier maximum. |
| [Finding](#finding) | [Character phases](../../claims/Yin_C_G0345_v579.md#compactness) | Shift convention, recurrence, periodic characters and separation by the coefficient sum. |
| [Finding](#finding) | [C345 v579 selection](../../claims/Yin_C_G0345_v579.md#decision-periodic-fourier-limit-reviewed) | Domain of the earlier character argument. |
| [Finding](#finding) | [C345 v620](../../claims/Yin_C_G0345_v620.md#statement) | Hyperbolic unit and individual nontrivial amplitude bounds only. |
| [Finding](#finding) | [Centered cosine](../../claims/Yin_C_G0345_v620.md#recurrence) | Scalar estimate on the centered interval including half-integers. |
| [Finding](#finding) | [C345 v620 selection](../../claims/Yin_C_G0345_v620.md#decision-quotient-energy-reviewed) | Earlier energy and character hypotheses. |
| [Finding](#finding) | [C345 v621](../../claims/Yin_C_G0345_v621.md#statement) | Unit constant and hyperbolic setting of the earlier result. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0345_v621.md#evaluation) | Equality of boundary moduli for a linear factor, applied to exterior factors in v66. |
| [Finding](#finding) | [C345 v621 selection](../../claims/Yin_C_G0345_v621.md#decision-short-numerator-reviewed) | Earlier reflection argument and its domain. |
| [Finding](#finding) | [C933 v62](../../claims/Yin_C_G0933_v62.md#statement) | Exact maximum in (1), finite-mask domain and irreducible rate comparison in (2). |
| [Finding](#finding) | [C933 v62 law](../../claims/Yin_C_G0933_v62.md#law) | Contracting state, single-value conditioning, sign and difference laws and omissions. |
| [Finding](#finding) | [C933 v62 costs](../../claims/Yin_C_G0933_v62.md#cost) | Ranges and extra terms of (5)–(6) excluded from the new comparison. |
| [Finding](#finding) | [C933 v62 residues](../../claims/Yin_C_G0933_v62.md#application) | From conditional costs to the unconditional largest mass and three rate bounds. |
| [Finding](#finding) | [C933 v62 quotients](../../claims/Yin_C_G0933_v62.md#quotients) | Domain of the general ideal estimate (15) for comparison only. |
| [Finding](#finding) | [C933 v62 chains](../../claims/Yin_C_G0933_v62.md#chain) | Scope of (16) and limits of its application. |
| [Finding](#finding) | [C933 v62 sources](../../claims/Yin_C_G0933_v62.md#scope) | Later source notes and the separate zero-root case. |
| [Finding](#finding) | [C933 v62 selection](../../claims/Yin_C_G0933_v62.md#decision-largest-fiber-through-cubic-order) | Current comparison scope and adoption of R2003. |
| [Finding](#finding) | [C436 domain](../../claims/Yin_C_G0436_v1.md#statement) | Original difference law and coefficient constraints. |
| [Finding](#finding) | [C436 elimination](../../claims/Yin_C_G0436_v1.md#triangular-gram-collision-bound) | Constrained integer Gaussian elimination as comparison only. |
| [Finding](#finding) | [C503 domain](../../claims/Yin_C_G0503_v1.md#statement) | Nonzero algebraic integer with positive total measure. |
| [Finding](#finding) | [C503 packing](../../claims/Yin_C_G0503_v1.md#full-expanding-soft-return-comparison) | Fixed-input Gaussian comparison with original collision probability only. |
| [Finding](#finding) | [C345 v622](../../claims/Yin_C_G0345_v622.md#statement) | Fixed hyperbolic unit polynomial and least quotient energy only. |
| [Finding](#finding) | [C345 v638](../../claims/Yin_C_G0345_v638.md#statement) | Unrestricted numerator widths and finite energy comparison only. |
| [Finding](#finding) | [C345 v663](../../claims/Yin_C_G0345_v663.md#statement) | Unrestricted width in the small-measure lower limit only. |
| [Finding](#finding) | [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding) | Self-review of the finite kernel, evaluation and decreasing Gram determinant ratios in C209. |
| [Finding](#finding) | [R516](Yin_R_G0516_v1.md#current-greedy-renyi-finding) | Self-review of C235 merging and rate existence. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the nonzero-input grid count in C281. |
| [Finding](#finding) | [R537](Yin_R_G0537_v1.md#current-posterior-gram-finding) | Self-review of the original C287 Gram and Fourier arguments. |
| [Finding](#finding) | [R545](Yin_R_G0545_v1.md#f-g288) | Independent C287 finding, finite Gram residual and Fourier identities within the earlier hypotheses. |
| [Finding](#finding) | [R562 v716](Yin_R_G0562_v716.md#finding) | Independent check of the digit-order character correspondence of v579. |
| [Finding](#finding) | [R562 v757](Yin_R_G0562_v757.md#finding) | Independent check of the centered cosine bound and hyperbolic scope of v620. |
| [Finding](#finding) | [R562 v758](Yin_R_G0562_v758.md#finding) | Independent check of the factor reflection in v621. |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Independent v62 scope, cubic error, additional costs, residue application and zero-root qualification. |
| [Finding](#finding) | [R653](Yin_R_G0653_v1.md#return-projection-isolated-whole) | Independent coverage of the original constraints in C436 for comparison. |
| [Finding](#finding) | [R712 v2](Yin_R_G0712_v2.md#full-expanding-whole-self-finding) | Self-review of C503 at fixed input for comparison. |
| [Finding](#finding) | [R562 v759](Yin_R_G0562_v759.md#finding) | Earlier independent scope of the fixed minimum in v622. |
| [Finding](#finding) | [R562 v775](Yin_R_G0562_v775.md#finding) | Earlier independent scope of the arbitrary-width bound in v638. |
| [Finding](#finding) | [R562 v800](Yin_R_G0562_v800.md#finding) | Earlier independent scope of the limiting bounds in v663. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the C910 rank convention for context. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, multiplicities and unit-circle zeros. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar measure and one-variable logarithmic mean. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the inaccurate normalized-height wording. |
| [Finding](#finding) | [Den09 comparison](../literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 for the nonnegative symbol only. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Identification of arXiv:1704.05421v2 and the singleton-block case. |
| [Finding](#finding) | [Li26 conventions](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Rényi definitions at all orders in nats. |
| [Finding](#finding) | [DGB16 limit](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Subadditive sequence argument for log trajectory sizes. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary version and printed page correspondence. |
| [Finding](#finding) | [Tao11 product integrals](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for both orders with nonnegative measurable functions. |
| [Finding](#finding) | [BV20 comparison](../literature/BV20/Yin_U001.md#reusable-theorem-and-checked-proof-structure) | Alternative construction of a contraction with one deficient singular value. |
| [Finding](#finding) | [BV20 limitations](../literature/BV20/Yin_U001.md#bv20-u001-findings) | Boundaries of the earlier analytic and numerical claims. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2), arXiv:math/0701397v2. |
| [Finding](#finding) | [Den09 original](../../literature/pdf/Den09.pdf#page=1) | Page 1 of arXiv:0905.0604v1 for the logarithmic mean. |
| [Finding](#finding) | [Den09 Theorem 2](../../literature/pdf/Den09.pdf#page=3) | Toeplitz entries, positivity and geometric mean statement. |
| [Finding](#finding) | [Nay18 original](../../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Pages 1–2 for Hadamard’s inequality, Theorem 1.1 and the centered Gaussian formula. |
| [Finding](#finding) | [Li26 original](../../literature/pdf/Li26.pdf#page=1) | Page 1 of arXiv:2609.01529v2 for finite laws and endpoints. |
| [Finding](#finding) | [DGB16 original](../../literature/pdf/DGB16.pdf#page=9) | Printed p. 620, Lemma 2.2(a)–(b) and attribution to Fekete. |
| [Finding](#finding) | [Tao11 original](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pp. 200–201, PDF pp. 216–217, Theorem 1.7.15 and Remark 1.7.16. |
| [Finding](#finding) | [BV20 original](../../literature/pdf/BV20.pdf#page=14) | Proposition 13, pp. 14–16 of arXiv:1510.04043v4, for comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities of Smy08, Den09, Nay18, Li26, DGB16, Tao11 and BV20. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and selected objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted gap and limits of a sufficient test. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the two completion alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common objective only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 requirement to retain the arithmetic coefficients. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal domain of the observation comparison. |
| [Finding](#finding) | [C910 rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space and rank before compression. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the denominator detection criterion. |
