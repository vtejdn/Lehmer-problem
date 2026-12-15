---
author: Yin
---

# Signed residue bounds and exact alignment for the full powered pair in C917 v222

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T17:25 UTC I found the full [statement](../../claims/Yin_C_G0917_v222.md#statement), formulas (1)–(9), the degree obstruction and the [conditional conclusions on records](../../claims/Yin_C_G0917_v222.md#criterion) supported at the stated scopes.
I found no blocking mathematical defect.
The uniform existence of the proposed witnesses remains open.

I reviewed for Sheng Yin as a separate Codex agent outside proof development and repair, without collaborator dialogue, development notes or a defense.
Before inspecting the candidate I verified the working file's SHA-256 as `985EF8B267E9ADCD2CC7B2DD7D85BA28FDAE68701E3F3A9B53C4307942536C20`.
This finding covers lines 1–384, 22,714 bytes, before any assessment append.
I read the applicable rules and Task scope, then examined the candidate, necessary mathematical arguments, comparison statements and source passages recorded locally.
The candidate itself points to R1926 and R1693.
I formed my first findings before consulting prior project verdicts and then compared the relevant decisions, findings and their bindings against the actual uses.
There was no `mathematics/erratum.md`.
This review makes no adoption or completion decision.

### Full input and analytic estimates

For \(d=2g\) the coefficients at indices \(1,\ldots,g\), their reflected entries and the two unit endpoints recover \(P\) exactly.
The restriction to the free coordinates in C910 v16 has rank \(g\).
The full numerator is the characteristic polynomial of the \(j\)-th power of the integral companion of \(P\).
By hypothesis one powered root has degree \(d\) over the rationals, so its conjugates exhaust the \(d\) entries without collisions.
Inversion, even degree and root product one give \(Q(z)=\prod_{\beta\in X}(1-\beta^jz)\) and likewise \(P=F_1\).
The measures \(j\mu\) and \(\mu>0\) differ, so the two irreducibles are disjoint.
The coefficient data therefore determine the poles, residues and every powered angle before any deletion.
There is no recovery assertion from the signed sum alone.

The cap gives \(M(P)\le2\) and inversion gives \(e^{-\mu}\le|\beta|\le e^\mu\).
All \(u_\beta>0\), and a nonzero polynomial of degree \(k<d\) is nonzero on at least one root, so \(D>0\).
The complex multipliers of v219 permit zeros at the other nodes.
Its finite comparison gives (3) since \(S(V)\le e^{(h+1)\mu}D\).
In its height bound the two measures contribute \((j+1)\mu\) and replacing \(\log(1+\sigma_k)\) by \(\log(1+D)+(k+1)\mu\) gives exactly \(L_k\).
I checked the underlying degree cost in v219.
The interior circle estimate bounds the polynomial part including \(V\), even after pole cancellation.
The eight or fewer normalized kernels have real part at least \(1/2\) and zero mean log modulus.
They cost at most \(8\log2\), and the factor \(16\) in the remaining supremum estimate supplies \(4\log2\).
The infimum uses continuity and needs no minimizer.

Both polynomials are zero-free on a neighborhood of the closed disk of radius \(1/2\) since \(e^{-j\mu}>1/2\).
At each tested radius the phase mean is the log maximum, including points where one polynomial vanishes.
The positive part is bounded and the maximum has a positive minimum by coprimality, so integrating first in phase gives finite total negative part.
For each phase the pencil is nonzero and the actual leading coefficient and the terms \(\log\max(s,|\alpha|)\) give a nondecreasing radial mean.
This covers degree loss, a zero center and boundary zeros.
At radius \(1/2\) both individual log means vanish by the unit constants.
Thus the positive part of \(\log|R|\) has mean at most \(H\) and the mean of \(\big|\log|R|\big|\) in (4) is at most \(2H\).

The rescaled harmonic function is continuous on the closed disk.
At \(|2z|=1/16\) subtracting the constant kernel costs at most \(2/15\), giving the exponent \(4H/15\).
Uniform convergence on \(|z|=1/32\) justifies (5).
For \(n>0\) the expansion of the simple fractions at infinity gives \(\sum r_\beta\beta^{n-1}=a_n\) by reciprocity.
At zero the constant pole sum vanishes since \(R(0)=1\), and the coefficient at positive order \(n\) gives \(\sum r_\beta\beta^{-n-1}=-a_n\).
In particular \(k=h=0\) forces \(T=0\).
Frobenius on the full elementary symmetric functions fixes their integral reductions even at \(j=2\) and with repeated reduced roots.
Thus \(R-1=(Q-P)/P\) lies in \(jz\mathbb Z[[z]]\) since \(P(0)=1\).
Arbitrary complex weighting need not preserve this divisibility.

In (6) the indices \(l-h\) lie between \(-k\) and \(k\).
Multiplying the bounds for the linear factors of \(V\) gives \(\sum_{l=0}^k|v_l|\le2^k M(V)\).
Together with (5) this gives \(|T|\le 2^k32^k e^{4H/15}\).
Dividing \(\delta(1+D)=\delta+|T|\) by \((1+D)^{4/15}\) gives (1) since \(\delta\le1\).
For (2) use \(B_k\ge1\) and take logs only when \(\delta>0\).
The stated infinite bound at zero imposes no finite restriction.

### Cyclic order and the exact degree

Differentiating at a circle root gives \(p'(\theta)=i\beta e^{-id\theta/2}P'(\beta)\), so \(q/p'=r_\beta/(i\beta)\) is real and nonzero.
The powered circle list consists of exactly the images of the entire original circle list.
No endpoint of a gap is an image.
Consequently the floor difference counts the open interval correctly, independently of the chosen lifts, also across the wrap.
Between the two endpoints the numerator changes sign \(m_I\) times and the denominator derivatives alternate over \(n_I+1\) steps.
For a singleton these counts are both \(|X_0|\).
This proves (9), including that sign changes on the full undeleted circle list occur exactly in gaps with even powered count.

The correction indicator has parity \(1+n_I+m_I-e_I\).
The gap sums of \(n_I,m_I,e_I\) are respectively \(|X_0|-|G|,|X_0|,|E\cap X_0|\).
Thus \(t\equiv |E\cap X_0|\pmod2\).
Reflection fixes circle points and pairs the remaining members of \(F\), which is disjoint from \(G\).
Hence \(K\) is even and \(K\le |F|+|G|\le d\).
Relative to the original \(t_0\) changes, at most \(|E\cap X_0|\) indicators can flip.
Together with \(|F|\le2\ell-|E\cap X_0|\) this gives \(K\le2\ell+t_0\).

For \(K<d\) each selected gap contains a point outside both finite lists.
The added factors have measure one, so the prescribed normalization of \(P_F A\) is exact.
After centering, each off-circle pair contributes \(-|z-\gamma|^2/\bar\gamma\), of constant phase, and each circle factor contributes a fixed nonzero scalar times a real sine.
Even circle count makes the product periodic.
Its sign changes across a gap by \((-1)^{e_I+\varepsilon_I}=s_{\beta'}/s_\beta\).
No weight on \(G\) vanishes, and multiplication by \(i s_\beta u_\beta\) gives the common open ray.

Conversely, for a ray of direction \(\eta\), the values of \(i\bar\eta z^{-h}V(z)\) on \(G\) have signs \(s_\beta\).
For every allowed integer \(h\) its difference from its reflected conjugate has support in \([-k,k]\).
The hypothesis \(|G|>2(K-1)\) gives more than \(2k\) zeros when \(k<K\).
Clearing by \(z^k\) proves equality everywhere away from zero.
This forces the reflected off-circle zeros at all required nonzero points, irrespective of any zero at the origin.
On each gap the real restriction changes sign precisely at zeros of odd multiplicity, since the circle parametrization has nonzero derivative.
Thus the count with multiplicity is at least \(e_I+\varepsilon_I\).
Adding the distinct required off-circle roots gives at least \(K\).
The necessity uses the strict cardinality hypothesis and nonvanishing at every good point.
It gives no such minimality for approximate alignment.

### Exceptional mass and prescribed deletion

Differentiating at each survivor gives \(P'(\beta)=P_E(\beta)P_{X\setminus E}'(\beta)\).
Consequently \(W\) charges all surviving labels outside \(G\), including the off-circle ones, and \(G=\varnothing\) gives \(W=R_E\).
For \(K<d\), the \(K-\ell\) additional factors cost \(2^{K-\ell}\) times the corresponding maxima in the two variables.
The maxima for their roots multiply to at most \(M(P_F)\), canceled by normalization.
For \(|\beta|\le1\) the inverse power costs at most \(e^{(h+1)\mu}\).
For \(|\beta|>1\) the net exponent is \(K-\ell-h-1=h-\ell-1\le h+1\).
Thus the absolute mass off \(G\) is at most \(U\).
Alignment gives \(|T|\ge D-2U\), strictly greater than \((1+D)/2\) if \(1+D>2+4U\).
The second bound of (1) then yields the exponent \(15/11\) in (8).
The other branch includes \(T=0\).

For \(K<d\) the weights \(b_\beta\) on \(Y=X\setminus F\) are positive and \(t<|Y|\).
Adjoining one label inserts its weight and its incident distances exactly once, with each enlarged set obtained \(t+1\) ways.
For every set of \(t+1\) nodes, interpolation of \(A\) is exact by degree and agreement there.
Each basis numerator costs at most \(2^tM(P_Y)\) on the circle, while \(\sup|A|\ge M(A)=1\).
Multiplication by \(c_L\) cancels the incident distances in each denominator.
For each remaining \(I\) the inner sum is bounded by the sum over all of \(Y\), equal to \(M(P_F)S(V)\).
Since \(M(P_Y)M(P_F)=e^\mu\), the weighted mean of \(R_{F\cup I}\) is at most \((t+1)2^t e^\mu S(V)\).
This proves the second bound of (8) by (3), including \(t=0\), without an equal-degree assumption on the shortened pair.
If \(K=d\), keeping any \(\beta\in G\) alone leaves derivative one, deletes all of \(F\) and costs at most \(2^d M(Q)=2^d e^{j\mu}\).
No degree-\(d\) multiplier or ratio at index \(d\) enters.

### Actual records and the growing-prime limit

For every degree bound the competitor two and coefficient bounds \(2\binom bi\) in degree \(b\) at \(M\le2\) give attainment among all integer polynomials.
If the gap fails there are infinitely many strict drops to zero.
Below \(\log2\), content and leading coefficient have modulus one, a zero root is removable, and the nonzero constant coefficient has modulus one.
A proper factorization would give a lower-degree positive competitor by additivity.
After sign normalization Smyth's strict threshold gives reciprocity eventually, and exclusion of \(1,-1\) gives even degree.
If \(L=\mathbb Q(\alpha^n)\subsetneq K'=\mathbb Q(\alpha)\), all extensions of a fixed embedding of \(L\) give equal moduli on \(\alpha\).
For \(\gamma=N_{K'/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) by grouping the positive logarithms.
This gives a lower-degree unit of positive measure at most the record, contradicting strict decrease even at equality.
Thus C933 v35 supplies genuine records in the required class, with all competitors included.

I checked the first divergence of v111 (2) for \(p=j\to\infty\), exponent one, lower index one, no corrections and both prime sets equal to \(\{p\}\).
Here \(b=R=p\) in v111, \(A_0=1\), and \((p+1)\mu\le(\log2)/16<(\log2)/8\).
For every negatively weighted exterior base its \(p\)-th power occurs with positive weight and the signed depth \((p-1)\mu>0\) leaves an exterior term.
For Euler exponents \(f_i\) of \(P\), subtracting the two traces and dividing by \(pn\) gives \(\sum_{l\mid n,\,p\nmid l} f_{pn/l}/l\).
Writing \(a_i^*=f_{pi}\), the actual quotient exponents are \(pa^*-D_pa^*\), with \(D_p\) inserting zeros off multiples of \(p\).
The pole inside the unit disk in the generating function of \(nr_n\) in v111 forces unbounded \(r_n\), whereas reflected log coefficients are bounded for each input.
Finite support of \(a^*\) would bound the displayed divisor sum by \(\sum_i|a_i^*|\), contradicting the reflection identity.

Suppose \(m(Q-P)/p\) stays bounded along a subsequence.
At the \(s\)-th occupied index \(N\) of \(a^*\) there are at most \(2s\) occupied quotient indices through \(N\).
The extra radial cost in v24 divided by \(p\) is \(O((1+2s)^2/p)\).
By v26 the reflected coefficients through \(2N\) have a single real even interpolant of bounded variation with a common bound eventually for each fixed rank \(s\).
For \(p>2\) omitted harmonics there come only from \(i<N\) and cost \(O(p^{-1}\sum_{i<N}|a_i^*|)\) in variation by the square sum over multiples of \(p\) and even reflection.
After removing earlier columns, the residual series vanishes below \(N\) and the multiplier of v95 (4) has constant term one.
At index \(N\) this bounds \(|a_N^*|\) by a constant times one plus the earlier mass, starting at zero earlier mass.
Only after this fixed-rank induction is the omission negligible.
Thus v110 (2) applies with one rank-independent variation bound through \(2N\), reaching \(N\) eventually because \(\log p\ge2A\) for its fixed trimming constant \(A\).
Choosing the rank above its uniform mass bound before letting \(p\) grow contradicts integrality.
This use requires no lower bound on \(p\mu\) and no local trace estimate.

### Quantifiers and limits

The pointwise triangle inequality gives \(H\ge m(Q-P)-\log2\), so \(H/j\to\infty\) for every such prime choice on shrinking records.
For each fixed \(C>0\), \(L_k\) and \(\log(1+B_k)\) are \(O_C(j)\) uniformly for \(k\le Cj,\ k<d\).
Thus (1) gives \(\delta\le\exp(O_C(j)-11H/15)\), including zero.
For every fixed \(A>0\) this is eventually strictly below \(e^{-Aj}\) for all allowed \(V,h\).
A success of the first test gives \(\log(1+D)=O_C(j)\) by (2), and (3) bounds both \(\log(1+\rho_k)\) and \(\log(1+Z_{k+1}/Z_k)\) by \(O_C(j)\).

For nonempty \(G\) and \(\ell+t\le Cj\), \(K\le2Cj\).
Even \(W\le e^{Aj}\) on a subsequence would bound \(\log(1+U)\), \(\log(1+D)\) and \(\log(1+R_J)\) by \(O_{C,A}(j)\) when \(K<d\).
At \(K=d\), \(d\le2Cj\) and \(\sigma_{d-1}\le R_J\) give the same cost bound for the needed infimum.
In both cases v219 (1) bounds the adjacent ratio and gives \(H=O_{C,A}(j)\), a contradiction.
This proves the strict eventual lower bound on \(W\) uniformly over the sets.
Allowing empty \(G\) separately would include the original deletion test.

Taking \(A=C\), either successful test gives a v219 ratio bound with one enlarged constant regardless of which test succeeds at each pair.
Thus the proposed common constant for all shrinking sequences would force the full positive gap.
For each fixed constant and sequence, a finite initial segment permits only bounded primes by the cap and positivity of each measure.
Unbounded successful primes therefore allow extraction with both indices and primes increasing, and the converse is immediate.
The exact negation requires for every \(C>0\) a shrinking record sequence on which the union of successful primes for both tests is bounded.
Such a sequence would itself settle the small-measure alternative.
The conditional exclusions and failures of particular witnesses supply no such sequence and settle neither Task alternative.

### Comparisons, review evidence and sources

The quartic multiplier of v214 uses the fixed prime two and a family whose log measures tend to the positive logarithm of the plastic number.
The example \(z^d+1,(z+1)^d\) of v219 has a one-root cost at most \((\pi/d)^d\) despite a height lower bound linear in \(d\) from the arc of mass \(1/3\).
Neither supplies a shrinking powered record.
The common deletion in v131 changes both lists, and the rational correction of v12 concerns consecutive real poles.
The present cyclic count retains every numerator label and charges every surviving exception.
I checked the S8 comparisons only for the stated exclusions on character products and common spectral gaps.
Neither is used as a premise.

I matched the proof prefixes of v219, v214, C933 v35 and v148 to R1926, R1923, R1890 and R1746 respectively.
Removing only the three Cauchy inversion attribution lines 136–138 in memory from the v146 proof reproduces R1744's digest and leaves the trace calculation unchanged.
R515 is self-review of the norm argument, which I also checked directly.
R1693 concerns an earlier v111 text and identifies the earlier-mass condition now explicit at line 53.
The current proof through line 283 has SHA-256 `9F207159C0D0FCF2885609EE69DA08D4621DBA2F8347F1A27D39F0EF7D2A56F1`, matching the growing-prime inspections in R1751 and R1923.
The v24 and v26 proof prefixes match R1543 and R1545 and v110 through line 211 matches R1693's check of the selected input.
I used prior coverage of the underlying estimates at the scopes below, with the current Euler recursion and coefficient extraction checked at their actual uses.

I found no missing source support for this argument.
I accept the recorded Den09 v1 polynomial formula, ABR01 disk representation and Smy71 threshold at their inspected scopes.
The constant endpoint discussed in the Smy71 unit does not enter the theorem used here.
Hay59 (1.2) corroborates the nonzero-center case only, and the polynomial calculation covers the other phases.
Nat26 identifies the interpolation formula proved locally.
I relied on the recorded source inspections and did not re-audit entire sources, recursively repeat every prior proof review or use a proof assistant.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v222 statement](../../claims/Yin_C_G0917_v222.md#statement) | All finite hypotheses, full powered pair, normalization, coprimality, root bounds, theorem and (1)–(3). |
| [Finding](#finding) | [Weights and imbalance](../../claims/Yin_C_G0917_v222.md#imbalance) | All complex multipliers, allowed integer shifts, positivity, constants and zero imbalance. |
| [Finding](#finding) | [Height and projection](../../claims/Yin_C_G0917_v222.md#proof) | First inequality, phase and radial integrals, Poisson bound and Taylor extraction in (4)–(5). |
| [Finding](#finding) | [Centered moments](../../claims/Yin_C_G0917_v222.md#moments) | All signs in (6), Frobenius, coefficient sum, (1)–(2) and the constant case. |
| [Finding](#finding) | [Prescribed exceptions](../../claims/Yin_C_G0917_v222.md#exceptions) | All sets, survivor identity, (7)–(8), empty good set and full-degree endpoint. |
| [Finding](#finding) | [Cyclic ordering](../../claims/Yin_C_G0917_v222.md#ordering) | Derivative signs, floor counts, wrap, singleton, (9), both degree bounds, phase and normalization. |
| [Finding](#finding) | [Exact minimality](../../claims/Yin_C_G0917_v222.md#degree) | Every smaller degree and shift, strict sample size, reflection, multiplicities and nonzero ray requirement. |
| [Finding](#finding) | [Exceptional mass](../../claims/Yin_C_G0917_v222.md#mass) | Both modulus ranges, normalization, triangle estimate and both alternatives of (8). |
| [Finding](#finding) | [Additional deletions](../../claims/Yin_C_G0917_v222.md#extension) | Positive node weights, incidence counts, interpolation, measure factors, zero extra deletions and (8). |
| [Finding](#finding) | [Strict record criterion](../../claims/Yin_C_G0917_v222.md#criterion) | All quantifiers, alternating witnesses, endpoint indices, uniform limits, sufficiency and exact negation. |
| [Finding](#finding) | [Comparisons and sources](../../claims/Yin_C_G0917_v222.md#scope) | Full arithmetic observation, earlier examples and exclusions, source roles and limits. |
| [Finding](#finding) | [C917 v219 theorem](../../claims/Yin_C_G0917_v219.md#statement) | Finite hypotheses, simultaneous height, all comparisons in (1) and the difference estimate. |
| [Finding](#finding) | [C917 v219 definitions](../../claims/Yin_C_G0917_v219.md#sum) | Absolute weights, complex infimum, deletion minimum and positive sums through the full size. |
| [Finding](#finding) | [C917 v219 polynomial part](../../claims/Yin_C_G0917_v219.md#part) | Pole cancellation and interior circle estimates (2)–(4) for normalized complex multipliers. |
| [Finding](#finding) | [C917 v219 height](../../claims/Yin_C_G0917_v219.md#height) | At most eight positive pieces, boundary logarithms, infimum and uniform constants. |
| [Finding](#finding) | [C917 v219 deletion](../../claims/Yin_C_G0917_v219.md#deletion) | Weighted incidence identity (5), distinct nodes and both directions of the interpolation comparison. |
| [Finding](#finding) | [C917 v219 example](../../claims/Yin_C_G0917_v219.md#necessity) | One surviving label and linear height cost for general reciprocal pairs only. |
| [Finding](#finding) | [C917 v219 criterion](../../claims/Yin_C_G0917_v219.md#criterion) | Strict records, complete numerator, ratio test and growing-prime contradiction. |
| [Finding](#finding) | [C917 v219 selection](../../claims/Yin_C_G0917_v219.md#decision-weighted-deletions) | Selected finite estimates and conditional implication with R1926. |
| [Finding](#finding) | [C917 v146 hypotheses](../../claims/Yin_C_G0917_v146.md#data) | Simple reciprocal coprime inputs and coefficient modulus. |
| [Finding](#finding) | [C917 v146 notation](../../claims/Yin_C_G0917_v146.md#forms) | Origin series and residues for the forward quotient. |
| [Finding](#finding) | [C917 v146 expansions](../../claims/Yin_C_G0917_v146.md#trace) | Signs and indices at zero and infinity, and divisibility of coefficients of positive order. |
| [Finding](#finding) | [C917 v146 attribution](../../claims/Yin_C_G0917_v146.md#inverse) | Location of the later attribution outside the trace proof only. |
| [Finding](#finding) | [C917 v146 selection](../../claims/Yin_C_G0917_v146.md#decision-integral-hankel-pair) | Trace argument and scope of the added attribution. |
| [Finding](#finding) | [C917 v148 pencil](../../claims/Yin_C_G0917_v148.md#powers) | Phase average and radial monotonicity only, without either depth regime. |
| [Finding](#finding) | [C917 v148 selection](../../claims/Yin_C_G0917_v148.md#decision-residue-excess) | Scope of the radial comparison in the selected power argument. |
| [Finding](#finding) | [C917 v214 domain](../../claims/Yin_C_G0917_v214.md#statement) | Monic pair, simplicity and log measure conventions for the v219 comparison. |
| [Finding](#finding) | [C917 v214 observations](../../claims/Yin_C_G0917_v214.md#costs) | Full companion data, original restrictions and residue convention. |
| [Finding](#finding) | [C917 v214 division](../../claims/Yin_C_G0917_v214.md#proof) | Polynomial part in (4) and splitting the pole coefficients, as adapted in v219. |
| [Finding](#finding) | [C917 v214 powers](../../claims/Yin_C_G0917_v214.md#criterion) | Power-preserving class, full characteristic polynomials, measures and record reduction. |
| [Finding](#finding) | [C917 v214 example](../../claims/Yin_C_G0917_v214.md#example) | Fixed prime two, quartic correction and positive limiting log measure only. |
| [Finding](#finding) | [C917 v214 limits](../../claims/Yin_C_G0917_v214.md#limits) | Failure to supply growing-prime witnesses. |
| [Finding](#finding) | [C917 v214 selection](../../claims/Yin_C_G0917_v214.md#decision-corrected-residues) | Selected division, full powers and scope of the family. |
| [Finding](#finding) | [C147 v201 kernel](../../claims/Yin_C_G0147_v201.md#transform) | Reflection and decomposition into positive pieces as antecedents of v219 only. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at initial exponent one with every prime and the full root list. |
| [Finding](#finding) | [C911 v1 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selected coefficient argument and its evidence. |
| [Finding](#finding) | [C904 v244 first digit](../../claims/Yin_C_G0904_v244.md#digits) | Reduction of the elementary symmetric functions including signs and multiplicity. |
| [Finding](#finding) | [C904 v244 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selected first-digit proof only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all degree minima, strict decreases, reciprocity and all-power preservation. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Only the record argument and its evidence. |
| [Finding](#finding) | [C231 v1 norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D for a degree-lowering power of a nontorsion unit. |
| [Finding](#finding) | [C231 v1 argument](../../claims/Yin_C_G0231_v1.md#argument) | Location of the retained norm proof within the selected argument. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree, embedding counts and possible equality of measures. |
| [Finding](#finding) | [C231 v1 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Norm calculation and its self-review status. |
| [Finding](#finding) | [C917 v111 limit](../../claims/Yin_C_G0917_v111.md#statement) | First divergence of (2) under (1), varying minima, growing primes and full normalization. |
| [Finding](#finding) | [C917 v111 products](../../claims/Yin_C_G0917_v111.md#data) | Singleton prime sets in (4) and the difference assertion of (5) with both corrections one. |
| [Finding](#finding) | [C917 v111 list](../../claims/Yin_C_G0917_v111.md#identity) | Equation (7), signed depths, power pairing, formal integrality and infinite support. |
| [Finding](#finding) | [C917 v111 omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | First estimate in (8) through twice the occupied index and the single-prime column cost. |
| [Finding](#finding) | [C917 v111 difference](../../claims/Yin_C_G0917_v111.md#radial) | Euler count, radial cost, fixed-rank induction, common variation bound and contradiction. |
| [Finding](#finding) | [C917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Growing prime with exponent one and lower index one, without a lower window. |
| [Finding](#finding) | [C917 v111 selection](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected difference proof and the earlier-mass proviso. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral exponents by successive removal at zero. |
| [Finding](#finding) | [C917 v22 selection](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Euler recursion only. |
| [Finding](#finding) | [C917 v24 radial estimate](../../claims/Yin_C_G0917_v24.md#statement) | Integer (1) at the occupied index for the full constant-one pair. |
| [Finding](#finding) | [C917 v24 uniformity](../../claims/Yin_C_G0917_v24.md#conclusion) | Absolute constant and quadratic cost in the occupied count. |
| [Finding](#finding) | [C917 v24 selection](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Integer radial estimate only. |
| [Finding](#finding) | [C917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(3), sign and one real even interpolant through twice the endpoint. |
| [Finding](#finding) | [C917 v26 selection](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | General reflection estimate without the later concentration hypothesis. |
| [Finding](#finding) | [C917 v95 conventions](../../claims/Yin_C_G0917_v95.md#statement) | Harmonic columns and positive frequencies. |
| [Finding](#finding) | [C917 v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Empty additional list, conjugation, depth and signed weights. |
| [Finding](#finding) | [C917 v95 extraction](../../claims/Yin_C_G0917_v95.md#cutoff) | Equations (3)–(5) at a fixed occupied rank after removing all earlier columns. |
| [Finding](#finding) | [C917 v95 selection](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Coefficient estimate and locator qualification. |
| [Finding](#finding) | [C917 v110 hypotheses](../../claims/Yin_C_G0917_v110.md#statement) | Signed list with the prime as scale and the full unweighted depth budget. |
| [Finding](#finding) | [C917 v110 power condition](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime in (1), one-measure implication (2) and uniform constants. |
| [Finding](#finding) | [C917 v110 bound](../../claims/Yin_C_G0917_v110.md#single) | Trimmed range for the common interpolant through twice the occupied index. |
| [Finding](#finding) | [C917 v110 selection](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | First implication only, separate from the local norm clarification. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | Deninger, arXiv:0905.0604v1, Section 1, pp. 1–2 and inspection scope. |
| [Finding](#finding) | [Den09 formula](../literature/Den09/Yin_U001.md#mahler-measure) | Natural log, arclength probability, actual leading coefficient and integrable circle zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, pp. 1–4, (1.2) with nonzero center and the electronic display qualification. |
| [Finding](#finding) | [ABR01 disk formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Second edition, pp. 12–15, (1.15)–(1.16), 1.17, 1.20 and 1.21 for continuous harmonic data. |
| [Finding](#finding) | [Nat26 attribution](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2) for distinct complex nodes, identity only. |
| [Finding](#finding) | [Smy71 edition](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175 and recorded proof inspection. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold on a monic irreducible unit minimum. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Constant-function endpoint outside the theorem application. |
| [Finding](#finding) | [C917 v12 setting](../../claims/Yin_C_G0917_v12.md#index) | Simple real poles of the rational comparison. |
| [Finding](#finding) | [C917 v12 signs](../../claims/Yin_C_G0917_v12.md#shears) | Rational corrections of signs on all real poles only. |
| [Finding](#finding) | [C917 v12 selection](../../claims/Yin_C_G0917_v12.md#decision-half-plane-repair-degree) | Scope of the exact rational degree result. |
| [Finding](#finding) | [C917 v131 deletions](../../claims/Yin_C_G0917_v131.md#data) | Same deleted labels in both lists for comparison. |
| [Finding](#finding) | [C917 v131 sums](../../claims/Yin_C_G0917_v131.md#residues) | Equation (5) with shortened numerator and denominator. |
| [Finding](#finding) | [C917 v131 selection](../../claims/Yin_C_G0917_v131.md#decision-signed-taylor-sections) | Scope of the surviving-list comparison only. |
| [Finding](#finding) | [C917 v190 inputs](../../claims/Yin_C_G0917_v190.md#statement) | Dyadic grid and full pair for comparison only. |
| [Finding](#finding) | [C917 v190 symbols](../../claims/Yin_C_G0917_v190.md#symbols) | Complete character products in the S8 exclusion. |
| [Finding](#finding) | [C917 v190 selection](../../claims/Yin_C_G0917_v190.md#decision-cancellation-of-row-characters) | Scope of the character comparison only. |
| [Finding](#finding) | [C917 v191 setting](../../claims/Yin_C_G0917_v191.md#statement) | Conditional laws on ternary multiples for comparison. |
| [Finding](#finding) | [C917 v191 centers](../../claims/Yin_C_G0917_v191.md#centers) | Positive density and common gap across all indicated limits. |
| [Finding](#finding) | [C917 v191 selection](../../claims/Yin_C_G0917_v191.md#decision-spectral-gap-cost) | Scope of the spectral gap comparison only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and powers in the rank comparison. |
| [Finding](#finding) | [C910 v16 coordinates](../../claims/Yin_C_G0910_v16.md#observations) | Free rational coefficients and full rank before using the weighted sums. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Limits of the deficient-rank obstruction. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent C911 first Frobenius congruence with multiplicities. |
| [Finding](#finding) | [R1231](Yin_R_G1231_v1.md#finding) | Real-pole sign correction in v12 only. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Scope of the positive-piece method in C147 v201 only. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Euler recursion at the recorded v22 inputs, checked directly in the current text. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Independent v24 integer radial estimate with absolute constants. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Independent v26 signs, normalization and interpolation cost. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Independent v95 cutoff and coefficient extraction at fixed ranks. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the v16 rank comparison. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Independent v110 single-measure implication and v95 first-index estimates. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Independent earlier v111 difference proof, fixed-rank qualification and check of the selected v110 input. |
| [Finding](#finding) | [R1729](Yin_R_G1729_v1.md#finding) | Scope of the v131 common deletion and changed weights. |
| [Finding](#finding) | [R1744](Yin_R_G1744_v1.md#finding) | Independent v146 reciprocal signs and expansions before the unrelated attribution addition. |
| [Finding](#finding) | [R1746](Yin_R_G1746_v1.md#finding) | Independent v148 radial mean and phase-integrability check. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | Independent growing-prime specialization matching the current v111 proof. |
| [Finding](#finding) | [R1862](Yin_R_G1862_v1.md#finding) | Coverage of the v190 complete character products for comparison only. |
| [Finding](#finding) | [R1887](Yin_R_G1887_v1.md#finding) | Coverage of the v191 common-arc condition for comparison only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent C933 v35 record reduction only. |
| [Finding](#finding) | [R1923](Yin_R_G1923_v1.md#finding) | Independent v214 polynomial and power arguments, positive-limit example and current v111 specialization. |
| [Finding](#finding) | [R1926](Yin_R_G1926_v1.md#finding) | Independent v219 estimates, deletion comparison, record implication and growing-prime application. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent C904 coefficient reduction including prime two. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 norm calculation, independently checked here. |
| [Finding](#finding) | [G0001 decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual research scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Polynomial question, normalization and both completion alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and both alternatives, without a completion review. |
| [Finding](#finding) | [S1 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 full arithmetic observation and upper estimate question for context only. |
| [Finding](#finding) | [S8 exclusions](../../strategies/Yin_S_G0008.md#signed-frobenius) | Scope of the two suspended inferences mentioned in v222. |
