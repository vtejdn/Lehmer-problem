---
author: Yin
---

# Independent review of the collision deficit and entropy obstruction in C933 v76

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T01:37 UTC I found the full [C933 v76 argument](../../claims/Yin_C_G0933_v76.md#statement) mathematically supported at its stated scope.
This covers both theorems, the family assertions, (1)–(28), the proposed sufficient condition and its negation.
The proof leaves the supply of low-cost subsets in (24) open.
It establishes neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed path and digest, Task and allocation context, the issues to test and the identity of MT10.
Before opening the candidate I verified SHA-256 `E585254D92BFB150FD9973EE9601813547AFA1EAACEA61A774E18F68D6E8A806`.
This finding covers the 38,950 working-file bytes on lines 1–628 before any decision append.
I read the applicable rules and Task scope, the candidate, the needed mathematical passages and source evidence.
I treated mentions of reviews within these texts as pointers and formed my first findings before consulting prior project verdicts.
I then compared the allocation, selected decisions, earlier findings, relationships and bindings with the uses below.
I found no local `mathematics/erratum.md` or relevant pending objection.
This mathematical review makes no adoption or completion decision.

### Collision probability and the maximal modulus

For fixed \(P,k\), two independent block collisions imply the concatenated collision.
The negative log probabilities are subadditive and between zero and \(nk\log 2\).
A bounded remainder after division into equal blocks proves convergence to the infimum in (2).
Monic division gives the power basis of \(O=\mathbb Z[\alpha]\) and the quotient by \((\alpha^n-1)O\).
Multiplication by \(\alpha^n-1\) has determinant equal to the field norm on both \(O\) and the maximal order.
Only the absolute determinant is transferred between the two orders.
The expanding factors give \(n\mu+O_P(1)\) in the logarithm and the contracting factors have bounded logarithms.
Irreducibility and nontorsion exclude every torsion conjugate.
At a neutral conjugate the nonvanishing logarithmic form in Wus02 gives a polynomial lower bound for the distance to one after powering, and two is an upper bound.
This proves (10) at every period.

In one fiber modulo \(J\), a nonzero difference \(y\) has \([O:yO]\ge [O:J]=B\).
Half-open cells give strict bounds \(cR_\sigma\) on differences, with a square of side \(cR_\sigma/\sqrt2\) accounting for both complex embeddings.
Their product is \(c^d e^{(n-1)\mu}=B\), so a cell contains at most one distinct evaluation from the fiber.
The projected intervals have length at most \(knR_\sigma\), giving (11), polynomial in \(n\) for the period ideal by (10).
Merging \(l\) masses multiplies their sum of squares by a factor between one and \(l\) wherever the mass is positive.
The dual of the coefficient quotient by \(P(S)^{\mathsf T}\) has kernel condition \(P(S)x=0\) for every monic input at an allowed period.
Each independent bit difference contributes \(\cos^2(\pi x_j)\), including zero at a half-integer.
Thus (12) gives \(\log Z_n(2k)=n\mu+\log\operatorname{Col}(Y_{n,k})+O_{P,k}(\log(2n))\).

Reciprocity makes \(\alpha\mapsto\alpha^{-1}\) extend to a nonidentity automorphism of \(\mathbb Q(\alpha)\) fixing the trace field.
The defining quadratic bounds the relative degree by two.
This gives \(d=2g\) and \(P=X^gT(X+X^{-1})\).
In C899 v5 the squared absolute trace resultant is the absolute norm of \(\Phi_p(\alpha)\), also obtained from (10) by dividing by the fixed \(|P(1)|\).
The resultant bounds every common divisor and the Chinese remainder theorem realizes the maximal local exponents simultaneously.
At large primes the finitely many bad characteristics disappear by the fixed orders of the reduced units and \(p\nmid P(1)\).
At a unique largest valuation Frobenius fixes the trace root, so approximating it in \(\mathbb Z_\ell\) realizes at least that depth.
For a tie, twice the sum of pairwise minima covers all the valuations.
Averaging over the primes above an unramified \(\ell\) gives the weight \(\log\ell\).

For multiplicatively independent representatives of inverse pairs the \(p\)-th powers remain independent and give distinct pairs in one fixed splitting field.
The finite-place part of CZ05 (2.8) after reversing sign is the logarithmic ideal gcd divided by the field degree.
The height is \(p\mu/d\), so the arbitrary positive multiplier and finite exceptions give \(o_P(p)\) overlap.
For a dependent pair, equal positive heights force \(x_j=\zeta x_i^{\pm1}\) for a root of unity \(\zeta\).
The twist is nontrivial since distinct inverse pairs were used.
Modulo \((x_i^p-1,x_j^p-1)\) the two powers are one, so this ideal contains \(\zeta^p-1\), of bounded nonzero norm eventually.
These checks include \(g=1\), where the overlap sum is empty.
They give (13) for all large prime orders, independently of the maximizing representative.
Frobenius fixes or exchanges the two lifts of a common trace root, both of order \(p\), so \(\ell\equiv\pm1\bmod p\) and \(M\) is eventually odd.

The identities \(z^{-1}=a-z\) and \(P(z)=\Phi_p(z)=0\) give the surjection \(R_p\to B_p\).
Monic quadratic division gives exactly \(M^2\) elements even over a composite modulus.
The pulled-back dot products in (3) separate \(b\) on \(1,z\), so their image is precisely the annihilator of the kernel.
With \(t=|R_p|/M^2\), the collision probability after projection lies between the original residue collision probability and \(t\) times that probability.
Multiplication by the respective group sizes gives \(1\le U_p(k)\le Z_p(2k)\le tU_p(k)\).
Since \(\log t=o_P(p)\), this proves both limits in (4).

The last companion column contains all nonleading coefficients up to sign and has trivial kernel on the \(g\)-dimensional space in C910 v16.
Only its rank convention is needed.
A distinct reciprocal competitor at the same degree gives a distinct monic integral trace polynomial by the symmetric Laurent recurrence.
Coprimality with \(T\) then forces a fixed nonzero Bézout integer to be divisible by unbounded \(M_p\) if the same pairs recur.
This checks identification from varying periods without assuming degree preservation under powers or identification from one quotient.

### Masked sums and noisy observation

I checked the Gaussian estimate before the last cosine comparison in v66 (16).
The two integral bases of the relation lattice give the same Gram determinant and shifting the multiplier shows that the squared residual minima are nonincreasing.
Reflection of exterior factors gives the lower bound \(s_i\ge\mu\) in the notation of v66.
The invertible Taylor map, with one row per order below each multiplicity, gives the polynomial factor \(n^{\sum m_\beta^2}\) in (13) of v66 even at zero or neutral roots.
Thus the total excess of the logarithmic ratios is \(O_P(\log(2n))\) and the leverage is eventually at most \(1/2\) by the strict measure restriction.
The central branch in (10) of v66 and both tails at \(\pm j/6\) give the factor with logarithm \(-s_i+L_r(s_i)\), including the zero leverage case by continuity.
At an omitted index (11) of v66 integrates a translated Gaussian of mass one.
The nonnegative measurable mixtures on finite center measures, counting measure and Euclidean Lebesgue measure satisfy Tonelli's hypotheses.
The summable derivative bound for \(L_r\) and the fixed initial cutoff give the stated uniform integral estimate.

The full Gram ellipsoids are disjoint because the periodic difference lift has integral image with each coordinate of modulus less than one under \(P(S)\), which is invertible over the reals.
The two opposite shifts cancel the cross terms, including ties at a half-integer.
Dividing by the ellipsoid volume costs at most \(n\mu+O_{P,r}(\log(2n))\) in the logarithm.
This gives (14) with the Gaussian itself, uniformly in the mask.
The empty mask and the finitely many allowed \(n<d\) cause no exception.
In particular \(s_n\le n^{-1}\log|K_n|\le\mu+o(1)\) in v76.

For every law, conditioning on \(X\) makes the observations independent translates with joint entropy \(mH(X)\).
Their unconditional joint entropy is at most \(mH(X+X')\), giving (16) and \(D_n\ge0\).
The second draw is independent of \(X\) given \(W\).
Conditioning also on this draw preserves \(H(X\mid W)\), and translating before multiplication by \(q\) costs no entropy.
The kernel of multiplication has at most \(q^{\min(n,d)}\) elements by the monic forward recurrence, which proves (17) without an invertibility assumption.

For \(h=h_i\), division by the complex mean \(c=c_{i,h}\ne0\) gives the conditional mean \(e(hX_i)\) and squared error \((1-|c|^2)/(m|c|^2)\).
The posterior pair has mean squared separation twice the averaged conditional variance.
This is bounded by twice the error of the statistic since projection onto the conditional mean minimizes mean squared error given \(W\).
The power \(q/h\) multiplies the chord bound by at most \(q/h\), and the chord dominates four times the circle distance.
This gives the factor \(1/(8m)\) in (18), hence \(r/(2m)\) after the Gaussian entropy inequality (15).
One common \(q\), one posterior pair and a mask fixed by the law suffice for all positions.
No independence between coordinates or uniform bound on the reciprocal means is used in (6).

For (7), the selected positions satisfy \(1-|c_{i,1}|^2\le4v_i^*\), and on the rest Jensen gives \(v_i^*\ge\log(2/(1+\delta))\).
At \(\delta=1/2\) this exceeds \(1/4\) and the variance charge is \(8rv_n/m\).
Positive probability at a half-integer makes the mean cost infinite, leaving (6) intact and bounds by a positive multiple of the cost vacuous.
The empty mask settles \(\mu=0\) regardless of cost.
For positive \(\mu\) any violation of the limiting inequality by a fixed positive amount has a subsequence of bounded, convergent costs.
Taking the upper limit in \(n\) first, then \(m,r\to\infty\) in that order and then \(\delta\downarrow0\), gives the first-harmonic denominator \(\log 2\).

For (19) the absolute Fourier coefficients of each \(\sin^{2l}(\pi t)\) sum to one.
On an omitted position each nonconstant harmonic up to order \(J\) has mean of modulus below \(\delta\), including the conjugate negative harmonics.
The truncated series for \(-\log(1-\sin^2(\pi t))\) therefore gives \(v_i^*\ge B_J-\delta H_J\), also for infinite action.
The common multiple of \(1,\ldots,J\) stays fixed through the preceding four limits.
Thus \(d\log q/n\) vanishes first and \(rq^2/(2m\delta^2)\) vanishes before \(r\) increases.
The coefficient recurrence gives \(f(x)=(1-x)^{-1/2}\), and integrating \((f(x)-1)/x\) gives the stated logarithm.
Nonnegative coefficients justify passage to \(x=1\), hence \(B_J\uparrow2\log 2\) as \(J\) increases last.
The uniform law on the subgroup in (3) has \(D_p=0\) and \(s_p=2\log M_p/p\to\mu\).
Invertibility of \(A_p^j\) gives a uniform marginal on the entire grid.
For odd \(M\), the product at \(-1\) gives \(v_p=2(1-1/M)\log 2\), proving sharpness in (8).

The coefficient in (8) is strictly below \(k\), giving (9) including infinite costs.
For a uniform law the support bound on the sum controls \(nD_n\) by the log doubling ratio.
The box covering survives additive images and translation.
Equality in (15) holds for the normalized weights on their positive support, so using (9) for the actual sum requires the indicated check on that law.
A zero total weight contributes nothing.

### Residue families and the lower test

At every \(\ell\mid M\), the two roots have order \(p>2\), so \(z-z^{-1}\) and its square \(a^2-4\) are units.
The denominator in (20) is the norm of \(t+z\).
The difference \(b(t)-b(s)\) has numerator \((s-t)(z-z^{-1})\) over a unit, giving injectivity even with zero divisors.
For norm one and \(b-1\) invertible, the displayed inverse parameter is fixed by the involution.
A fixed element has zero \(z\)-coefficient since \(z-z^{-1}\) is a unit.
The identity \(t+z^{-1}=(z-z^{-1})/(b-1)\) makes both conjugate factors units.
This proves the exact range, including the exclusion at \(b-1\).
Counting allowed lifts at each prime power gives (21) because the sum of excluded fractions is at most \(2\log M/((p-1)\log(p-1))=o_P(1)\).
The affine change is bijective and the possible deletion costs at most one element.

The functional \(L\) in the phase numerator is nonzero modulo every \(\ell\mid M\) by the two invertible maps.
Proportionality of the two quadratics or vanishing of the derivative numerator would force \(au=2w\) and \(aw=2u\), impossible since \(2(a^2-4)\) is a unit.
For \(\ell\) dividing \(M\) just once, fixing the parameter modulo \(M/\ell\) leaves at most two preimages per grid value among at least \(\ell-2\) parameters.
For \(\ell^2\mid M\), the step \(M/\ell\) squares to zero modulo \(M\).
The first derivative therefore gives exact uniformity on the translated grid outside at most two critical residues of total probability at most \(2/(\ell-2)\).
On \(0\le y\le1/4\) both cases bound the small-distance probability by \(4y+6/(\ell-2)\).
Integrating the complementary bound with weight \(2y\) gives \(1/48-3/(8(\ell-2))\).
The tangent inequality and deletion of a possible zero character give (22) uniformly.
In the small-measure range \(\mu/2<\pi^2/48\), ruling out a positive limiting gain from the uniform whole family for \(k\ge1\).

The counted members each contribute at least \(e^{-kpu}\).
Conversely the threshold at the \(j\)-th positive weight yields \(jw_j\le e^{pC_p(k)}\), also for ties.
Summing the harmonic bound for at most \(M\) terms and adding the trivial character gives the error in (23), which vanishes by (13).
Taking a maximum over families avoids counting overlaps, with zero excluded and the trivial term restored once.
Success at arbitrarily large primes gives \(\Delta_k(P)\ge\gamma\) for the fixed input.
A strict excess of the upper limit of \(Q_p(k)\) suffices for such success, with no inference at equality.

On the same successful \(F'\), put \(s=p^{-1}\log|F'|\).
Then \(s\ge ku+\gamma\) and \(Z_p(k)\ge\exp(p(s+\gamma)/2)\), so v66 (5) gives \(s\le2L_k(\mu)-\gamma+O_{P,k}(\log(2p)/p)\) as in (25).
This forces exponential relative sparsity under \(2L_k(\mu)<\mu/2\).
In (26) the choice \(\delta=1/3\) gives \(b_\delta=\log(3/2)\) and \(\eta>0\) since \((3/2)^2>2\).
The ceiling makes the total cost coefficient at most \(1-\eta+\eta k\le k\).
The geometric ratio \(1/(1+4/\gamma)\) gives \(L_r(\mu)\le\gamma/2\).
Since \(s-kv_p\ge\gamma\), the uniform law gives \(mD_p\ge\gamma/2-o(1)\).
The injection preserves sumsets, so the support bound gives \(\liminf p^{-1}\log(|F'+F'|/|F'|)\ge\gamma/(2m)\) in (26).

### Degree records and the order of limits

I read the record minimum as the minimum of the positive logarithmic measures in v35 (9).
The coefficient bounds at \(M(P)\le2\) give finiteness at each degree bound and the constant two ensures attainment.
Failure of the full gap forces strict decreases to zero.
Below \(\log 2\), a strict minimizer is monic up to sign, has no removable zero root and has constant coefficient of modulus one.
Additivity rules out a proper factorization by producing a lower-degree positive competitor.
The strict Smy71 threshold gives reciprocity, and positivity excludes torsion.
The cubic is increasing above one and positive at \(4/3<\sqrt2\), so both theorems apply.

At \(0<\mu\le1/100\), \(e^{2\mu}-1\le3\mu\) makes the geometric ratio for \(L_{2k}\) at most \(e^{-k/(54\mu)}<1/2\) for every \(k\ge1\).
This gives (27) and the displayed fixed-power consequence.
Choose \(P\) first, then \(k=\lceil\log d\rceil\), and take the period limit for that same pair before varying records.
The right side of (28) is \(o(d^{-A})\) along every shrinking record sequence for each fixed \(A>0\).
No error or onset uniform in the degree is used.
Success even on a subsequence of each such sequence with a fixed exponent there would contradict this upper bound.

For fixed \(P,k,\gamma\), failure at all sufficiently large primes means strict reverse inequality in (24) for every maximizing trace root, every allowed family and every \(u\ge0\).
The negation of the proposed uniform assertion requires such eventual failure at some eligible record of degree at least \(d_0\) for each \(A>0\) and \(d_0\ge2\), with the prescribed power and threshold.
It imposes no convergence of those measures to zero and gives no upper estimate on the mass outside the family.
Such failure of the proposed mechanism does not refute G0001.

### Evidence and source limits

I found the source uses and attributions supported at the scopes below.
I checked the cited passages in the retained CZ05 and Smy71 originals and reused the Wus02 theorem statement and specialization in U001.
I accept these external inputs at their stated scopes without a new review of the original proofs.
The norm estimate needs only the fixed-input case of the signed resultant calculation, which also follows here from (10).
The record argument uses no dyadic code estimate.
The full-rank comparison concerns the input polynomial, and the placement comparison uses C798 v4 only.
The objection concerning v3 does not enter.

The pre-decision prefixes of v35, C910 v16, C927 v5 and C798 v4 match the digests in R1890, R1668, R1766 and R2012 respectively.
For v66, restoring only the earlier wording “nonnegativity permits integration of the sums and mixtures in either order” in line 171 in memory reproduces the R2008 digest on lines 1–472.
The present attribution to Tao11 matches the nonnegative integration step checked there.
R535 is a self-review of the original norm cells.
I checked the different ideal fibers and all new entropy estimates directly.

The finite entropy conventions in Li26, the chain rule and conditioning inequality in MT10 (arXiv:0901.0044v2) and Jensen’s inequality for finite laws in BV04 match the uses here.
For additional attribution, BV04 Example 3.25 identifies (15) on the positive support by taking log weights as the arguments of the log-sum-exp function.
DGB16 treats logarithms of trajectory sizes and v76 gives its own subadditivity argument for collisions.
I checked the indicated source passages and applications without a recursive proof audit or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v76 statement](../../claims/Yin_C_G0933_v76.md#statement) | Monic domain, (1)–(4), irreducible reciprocal specialization, every maximizing root, injection, comparison and both limits. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v76.md#origin) | Opening summary, assignment as stated and distinction from a single placement. |
| [Finding](#finding) | [Entropy theorem](../../claims/Yin_C_G0933_v76.md#entropy) | All laws and admissible periods, (5)–(8), parameter dependence, infinite costs, zero measure and sharpness. |
| [Finding](#finding) | [Families and weights](../../claims/Yin_C_G0933_v76.md#collective) | Implication (9), common cost, small doubling and the separate condition on the weighted law. |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G0933_v76.md#proof) | Existence in (2), (10)–(12), original order, all embeddings, fibers, merging and Fourier normalization. |
| [Finding](#finding) | [Trace modulus](../../claims/Yin_C_G0933_v76.md#modulus) | Trace degree, (13), surjection, dual image, exact index, rank and identification using unbounded periods. |
| [Finding](#finding) | [Masked sums](../../claims/Yin_C_G0933_v76.md#masked) | First inequality of v66 (16), (14)–(15), short periods, empty mask and finite conditioning rules. |
| [Finding](#finding) | [Noisy translates](../../claims/Yin_C_G0933_v76.md#translates) | Conditional independence, (16)–(18), kernel size, phase variance, common multiplier and (6). |
| [Finding](#finding) | [First harmonic](../../claims/Yin_C_G0933_v76.md#first) | Jensen, zero cosine, constants, (7) and the first limiting denominator. |
| [Finding](#finding) | [Higher harmonics](../../claims/Yin_C_G0933_v76.md#higher) | Simultaneous choices, (19), order of limits, series endpoint, subgroup equality, boxes and normalized weights. |
| [Finding](#finding) | [Norm-one family](../../claims/Yin_C_G0933_v76.md#family) | All prime divisors, involution, exact image and inverse in (20), prime-power counts and uniform size in (21). |
| [Finding](#finding) | [Whole family](../../claims/Yin_C_G0933_v76.md#whole) | Nonconstant fraction, derivative, both lift cases, integration, deletion and the uniform obstruction (22). |
| [Finding](#finding) | [Counting test](../../claims/Yin_C_G0933_v76.md#test) | Thresholds, ties, maximization in (23), success in (24), strict excess and exact negation, (25)–(26) on the same set. |
| [Finding](#finding) | [Growing power](../../claims/Yin_C_G0933_v76.md#records) | Strict positive records, (27)–(28), degree-dependent power, sufficient tests, subsequences and exact failure quantifiers. |
| [Finding](#finding) | [Inputs and limits](../../claims/Yin_C_G0933_v76.md#inputs) | Dependency choices, source scope, comparisons, stated provenance and unresolved lower bound. |
| [Finding](#finding) | [C345 v578 domain](../../claims/Yin_C_G0345_v578.md#statement) | Fixed nontorsion units and the maximal-order period quotient. |
| [Finding](#finding) | [C345 v578 norm](../../claims/Yin_C_G0345_v578.md#quotient) | Growth of the principal norm including neutral embeddings, with no transfer of the quotient law. |
| [Finding](#finding) | [C345 v578 selection](../../claims/Yin_C_G0345_v578.md#decision-conductor-density-reviewed) | Adoption of the period estimate and its logarithmic-form input. |
| [Finding](#finding) | [C899 v5 statement](../../claims/Yin_C_G0899_v5.md#statement) | Reciprocal case of (1), gcd maximum, representatives and prime classes at every large prime order. |
| [Finding](#finding) | [C899 v5 local roots](../../claims/Yin_C_G0899_v5.md#local) | Square of the resultant, simultaneous exponents, unramified support, Frobenius and (2). |
| [Finding](#finding) | [C899 v5 overlap](../../claims/Yin_C_G0899_v5.md#overlap) | Independent conjugates and the nontrivial torsion twist after inverse pairing. |
| [Finding](#finding) | [C899 v5 selection](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | Selected argument for (1), excluding the optional prime screening criterion. |
| [Finding](#finding) | [Signed resultant](../../ledger/Yin_L_G0462_v42.md#substitution) | Equation (2) for the fixed monic input, positive sign and prime exponent only. |
| [Finding](#finding) | [Root-distance calculation](../../ledger/Yin_L_G0462_v35.md#middle-span) | Conversion of the signed factors to individual distances at fixed degree only. |
| [Finding](#finding) | [C933 v66 theorem](../../claims/Yin_C_G0933_v66.md#statement) | Measure range, (1), all masks and powers in (5)–(6), including admissibility. |
| [Finding](#finding) | [Gaussian update](../../claims/Yin_C_G0933_v66.md#proof) | Centered cosine, density ratio, central branch and the two tails in (7)–(10). |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Exact mixture (11), nonnegative summation and integration. |
| [Finding](#finding) | [Remainder coordinates](../../claims/Yin_C_G0933_v66.md#gram) | Full coefficient input, shifted kernel, decreasing determinant ratios and reflection in (12). |
| [Finding](#finding) | [Taylor rows](../../claims/Yin_C_G0933_v66.md#taylor) | All root multiplicities, (13) and the eventual leverage cutoff. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0933_v66.md#iteration) | Uniform torus estimate (14), error sum and Lipschitz bound at fixed power. |
| [Finding](#finding) | [Periodic characters](../../claims/Yin_C_G0933_v66.md#periodic) | Finite dual, shift, orthogonality for all allowed periods and disjointness of the centers. |
| [Finding](#finding) | [Gaussian integral](../../claims/Yin_C_G0933_v66.md#integration) | Both comparisons in (16), especially the Gaussian sum before bounding the cosine sum. |
| [Finding](#finding) | [C933 v66 inputs](../../claims/Yin_C_G0933_v66.md#inputs) | Source and normalization roles for the estimates used. |
| [Finding](#finding) | [C933 v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected periodic estimate, dependence of its error and the later Tonelli attribution. |
| [Finding](#finding) | [C933 v35 domain](../../claims/Yin_C_G0933_v35.md#statement) | Distinction between the code hypotheses and the record reduction used here. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, reduction to irreducible reciprocal units and shrinking records. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the record argument and strict threshold only. |
| [Finding](#finding) | [R562 v715](Yin_R_G0562_v715.md#finding) | Independent coverage of the fixed-input norm at all embedding types. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | Independent coverage of the all-prime local and overlap estimates and their normalization. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent coverage of v66 through (16), including the Gaussian mixture and product integrals. |
| [Finding](#finding) | [R2008 periodic estimate](Yin_R_G2008_v1.md#periodic-characters-and-pressure) | Finite characters, symmetric translations and the precise Gaussian inequality before the final comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent relationship, reviewed version and bindings for the strict record argument. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | All integer competitors, fixed-degree finiteness and strict reciprocity threshold. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the denominator theorem compared with the rank convention. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational reciprocal perturbations of dimension g and rank on the original input. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Limits of the compression criterion. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rational observation convention. |
| [Finding](#finding) | [C345 v581 domain](../../claims/Yin_C_G0345_v581.md#statement) | Fixed Salem convolution law for comparison. |
| [Finding](#finding) | [C345 v581 integral](../../claims/Yin_C_G0345_v581.md#integral) | Difference of fair bits and exact block collisions for fixed power. |
| [Finding](#finding) | [C345 v581 selection](../../claims/Yin_C_G0345_v581.md#decision-packet-powers-reviewed) | Earlier law and entropy limit only. |
| [Finding](#finding) | [R562 v718](Yin_R_G0562_v718.md#finding) | Independent coverage of the fixed Salem law and concatenation. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | Earlier support count for a nonzero algebraic integer. |
| [Finding](#finding) | [C281 cells](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Strict separation and real and complex side lengths before the ideal adaptation. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Original support scope and self-review. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the original norm grid only. |
| [Finding](#finding) | [C927 v5 recovery](../../claims/Yin_C_G0927_v5.md#recovery) | Variance identity (3) for the earlier pairwise independent phases as motivation. |
| [Finding](#finding) | [C927 v5 selection](../../claims/Yin_C_G0927_v5.md#decision-second-difference-information) | Earlier recovery scope only. |
| [Finding](#finding) | [R1766](Yin_R_G1766_v1.md#finding) | Independent check of the earlier phase average and its conditioning limit. |
| [Finding](#finding) | [C798 v4 placement](../../claims/Yin_C_G0798_v4.md#placement) | Prescribed placement certificate and its limits for comparison only. |
| [Finding](#finding) | [C798 v4 modes](../../claims/Yin_C_G0798_v4.md#many-modes) | Mode requirement conditional on the specified placement charge. |
| [Finding](#finding) | [C798 v4 selection](../../claims/Yin_C_G0798_v4.md#decision-first-crossing-for-packet-costs) | Version and scope of the corrected comparison. |
| [Finding](#finding) | [R2012](Yin_R_G2012_v1.md#finding) | Independent coverage of the v4 placement costs and distinction from the v3 objection. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicities and absolute height of the unit conjugates. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | ArXiv math/0701397v2, printed p. 322, (1)–(2) for the product convention. |
| [Finding](#finding) | [Wus02 edition](../literature/Wus02/readme.md#cambridge-2002) | Published chapter and page correspondence from the retained notes. |
| [Finding](#finding) | [Wus02 theorem](../literature/Wus02/Yin_U001.md#wus02-u001) | Recorded statement on printed pp. 5–6, coefficient height and nonvanishing. |
| [Finding](#finding) | [Wus02 power bound](../literature/Wus02/Yin_U001.md#unit-circle) | Specialization to each fixed nontorsion neutral conjugate and every positive exponent. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint numbering for the common-divisor estimate. |
| [Finding](#finding) | [CZ05 unit](../literature/CZ05/Yin_U001.md#cz05-u001) | Accepted scope for ordinary units in one fixed field. |
| [Finding](#finding) | [CZ05 gcd](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Finite exceptional pairs, sign and normalized finite-place contribution. |
| [Finding](#finding) | [CZ05 conventions](../../literature/pdf/CZ05.pdf#page=2) | ArXiv math/0311030v2, (1.3) and absolute height and places on pp. 2–3. |
| [Finding](#finding) | [CZ05 proposition](../../literature/pdf/CZ05.pdf#page=7) | Proposition 2, (2.8) and the multiplicative dependence exceptions. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the recorded original inspection. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and positive reciprocity. |
| [Finding](#finding) | [Smy71 use](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Endpoint qualification and nonzero constant term. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses and conclusion of the theorem. |
| [Finding](#finding) | [Li26 conventions](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Finite Shannon and order-two entropies with natural logarithms. |
| [Finding](#finding) | [Li26 original](../../literature/pdf/Li26.pdf#page=1) | ArXiv 2609.01529v2, p. 1, discrete entropy definitions only. |
| [Finding](#finding) | [DGB16 limit](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Nonnegative subadditive sequences in the trajectory setting. |
| [Finding](#finding) | [DGB16 original](../../literature/pdf/DGB16.pdf#page=9) | Printed p. 620, Lemma 2.2(a)–(b) for attribution of the limit argument. |
| [Finding](#finding) | [MT10 edition](../literature/MT10/readme.md#edition) | Madiman and Tetali, arXiv:0901.0044v2, title and edition disambiguation. |
| [Finding](#finding) | [MT10 original](../../literature/pdf/MT10--arxiv-v2.pdf#page=4) | Lemma IV, (5), ordered chain rule and joint entropy specialization on pp. 4–5. |
| [Finding](#finding) | [R2013 source note](Yin_R_G2013_v1.md#entropy-sources) | Earlier MT10 naming issue checked against the registered and retained v2 text only. |
| [Finding](#finding) | [BV04 Jensen](../../literature/pdf/BV04.pdf#page=91) | Seventh printing, printed p. 77, §3.1.8, (3.5) on finite positive arguments. |
| [Finding](#finding) | [BV04 entropy](../../literature/pdf/BV04.pdf#page=107) | Printed p. 93, Example 3.25 for additional attribution of (15). |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary version and page numbers for the product integral. |
| [Finding](#finding) | [Tao11 inspection](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the two orders of nonnegative integration. |
| [Finding](#finding) | [Tao11 original](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pp. 200–201, Theorem 1.7.15 and Remark 1.7.16. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | ArXiv 1704.05421v2 and singleton blocks. |
| [Finding](#finding) | [Nay18 original](../../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Pages 1–2, positive definite determinant bound and normal density in v66. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities and retained edition identifiers where registered. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and original scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives against which the test is measured. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the adopted question. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 directions on the original input, collective mass and fixed-input remainder. |
