---
author: Yin
---

# Independent review of the minimum information rate in C319 v7

## Finding

At 2026-12-27T06:20 UTC I found no mathematical gap in the entire [C319 v7 candidate](../../claims/Yin_C_G0319_v7.md#statement).
For each fixed stationary joining the residue information rate is the infimum over lifts.
The two bounds in (2) also hold when the joining is required to be independent.
The finite alphabet example realizes the cost with a bounded lift.
The Poisson estimate and the character and side information bounds hold at the stated scales.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked lines 1–290 of the working file `mathematics/claims/Yin_C_G0319_v7.md`, 17,935 bytes, SHA-256 `69E2E147D354E2077D29243AFF00A93CF52BCF255EE9A25C51490120A64AF5D9`.
The assignment supplied the object, review questions, original objective, startup facts and the adoption status of C319 v2–v4.
I formed my initial findings from v7 and the relevant mathematical passages of its inputs with assessment histories withheld.
I then compared the fixed decisions, source evidence and relevant earlier findings and bindings.
I used no development dialogue or author defense.
This intermediate review makes no Claim or Task decision.

### Admissible laws and entropy rates

I read joint stationarity as applying to the entire realization of \(W,x,Y\), including a lift on an extension of the given joining.
The centered section gives an admissible lift for every joining.
Reduction modulo one gives \(P(S)Y=0\bmod1\), so \(C\) is integer valued and has finite first moment by the finite sum defining it.
The bound \(|U_0|\le\sum_j |[X^j]P|/2\) gives a finite alphabet even for a law with atoms.

For a countable law of masses \(p_i\) and positive summable weights \(w_i\le1\), apply the finite weight bound on a finite set \(F\) of mass \(a>0\) to \(p_i/a\).
This gives
\[
 \sum_{i\in F}-p_i\log p_i
 \le a\log\sum_i w_i+\sum_{i\in F}p_i(-\log w_i)-a\log a .
\]
Exhaustion gives finite entropy whenever the mean cost is finite, in particular with \(w_i=e^{-|i|}\) for the integer coordinates.
Factoring joint masses and using concavity for mixtures gives the chain rule and conditioning inequalities for these finite entropies.
Each word has finite entropy by subadditivity and so does every function of it.
Concatenation of lengths \(n,m\) replaces the two residues by \(X^mR_n+R_m\), with the second residue computed on the shifted block.
This gives subadditivity also for a pair consisting of a word and a residue, by joint stationarity.
Division into blocks and a remainder yields the infimum limits for those entropies per site.
The information limits follow by taking differences.

Monic division identifies the residue with an integer column, and evaluation at the distinct roots gives an invertible real map in the stated real coordinates.
Each expected absolute coordinate is bounded by the geometric sum of the individual moment bounds, hence by \(M_i\).
The log weight changes by at most a fixed constant across a translated fundamental cell because \(M_i\ge1\).
Integrating over cells gives the stated bound on the weight sum, and the expected cost is at most \(d\).
The logarithm of the scale product is \(N\mu+d\log(N(1+\mathbb E|V_0|))\), since a nonreal pair contributes two coordinates.
This proves (4) for arbitrary stationary integrable integer inputs, with the length limit at fixed \(P,V\).

### Lifts, the code and atoms

For \(Z=Y-y\), the coefficient of each \(Z_i\) with \(d\le i<N\) in \(R_N(P(S)Z)\) vanishes by the factor \(P(X)\).
The two end blocks therefore bound its entropy by \(2dH(Z_0)\) for \(N\ge d\).
Disclosing that residue permits addition and subtraction even with the input word retained.
Each of the marginal and joint entropy changes is bounded by the same constant, which proves invariance of both residue rates and the mixed information rate.

For two code words of length \(N>d\) with equal residue, write the difference of the reversed polynomials as \(PF\) and use the coefficients \(b_i\) of \(F\) indexed as in v7.
The coefficient of \(X^{N-1-j}\) in \(PF\) is \(\sum_{k=0}^d p_k b_{j+k}\), where \(p_k=[X^k]P\).
The quotient occupies only \([d,N)\), so the real homogeneous solution after subtracting \(b\) has bounded states at both \(0\) and \(N\).
The companion eigenvectors form a Vandermonde basis.
The forward maps on the stable and neutral spaces and the backward maps on the expanding space are uniformly bounded in time for this \(P\).
Nets for the corresponding projections of the two bounded states therefore give a fixed number of approximations at accuracy \(\eta\) for the entire interval, including the last state.
Modulo one the subtracted integer word disappears.
At each length there are finitely many code words, so one reference per occurring residue and the first suitable net index suffice.

At an unflagged site an approximation within \(2\eta\) of the cut puts the true point within \(3\eta\), forcing equality with the cut.
For an approximation farther than \(2\eta\) from the cut the shorter arc to the true point avoids the cut and the real lift error is at most \(\eta\).
The punctured neighborhoods decrease to the empty set, including when the cut has positive mass.
The strict coefficient bound gives unique integer rounding on all unflagged windows.
One flag affects at most \(d+1\) windows, and conditioning on the flags fixes which symbols need disclosure.
The entropy cost per site is bounded in the length limit by \(h_2(\epsilon)+(d+1)\epsilon\log|\mathcal A|\).
Sending \(\eta\) to zero now gives (5) since the residue is a function of the code word.
Thus \(h_x\le\mu\) and the lift comparison applies without any generating partition or ergodicity assumption.

### Infima and the Haar example

For a fixed joining write \(C^0=U-W\).
The residue is a function of the correction block, so every lift costs at least \(\iota\) and has correction entropy rate at least \(h_P(C^0)\).
On a block of length \(q>d\) the negative quotient supported on \([d,q)\) has image under \(P(S)\) supported on \([0,q)\).
The coefficient calculation above removes exactly \(PF\) with no term on either adjacent block.
At fixed \(q\) the change of lift is integrable by finite linearity.
One uniform phase independent of the pair determines the origin of the entire block partition.
A unit shift cycles the phase modulo \(q\) and shifts the underlying stationary pair, preserving its full prescribed law.
Given the phase, subadditivity over the at most \(N/q+2\) intersecting blocks gives \(h(C')\le H(R_q(C^0))/q\) after paying \(\log q\) once.

For any admissible \(C\), subtracting the input information in the residue from that in the correction word gives the conditional mutual information between the two words given the correction residue.
It lies between zero and \(H(C_{[0,N)})-H(R_N(C))\).
Consequently
\[
  0\le \mathcal I(W,C')-\iota
  \le h(C')-h_P(C^0)
  \le H(R_q(C^0))/q-h_P(C^0).
\]
Taking \(q\) to infinity after the length limit proves both infima.
The proof requires integrability separately at each \(q\) and makes no general attainment claim.

Given \(R_N(C^0)\), the remaining entropy of \(R_N(W)\) is at most \(H(R_N(U))\) by subtraction.
Observing the full input gives at least the information obtained from its residue.
For the product joining the conditional law of the correction residue given the input word is a translate of the law of \(R_N(U)\).
This gives \(\iota=h_P(C^0)-h_x\) there.
The lower bound holds for every joining and the product joining supplies the upper bound in both classes.
They coincide for \(h_P(W)=\mu\).

The companion matrix preserves Haar probability in both directions since it is integral unimodular.
Two centered realizations of one Haar code word have initial state difference \(u\) with both \(u\) and \(T^Nu\) bounded because both end states lie in the centered cube.
In eigenvector coordinates each expanding real direction has width \(O_P(|\alpha|^{-N})\), with two such widths for a nonreal pair.
Bounding the other widths at time zero gives probability at most \(c_P e^{-N\mu}\) for each word by the density on the initial cube.
The entropy lower bound and (4)–(5) give \(h_P(W)=h(W)=\mu\).
Conditional on the entire \(x\), the state of \(x-v\) is a translate of a negated Haar state and determines the bilateral orbit.
Thus the centered \(b\) gives \(h(C)=h_P(C)=\mu\) for \(C=P(S)b\).
The lift \(\tilde v+b\) is bounded and jointly stationary, and \(W\) is independent of \(x\).
The conditional information bound above now has zero excess, proving attainment for this input.

### Poisson input, characters and independent observations

For the independent differences with means \(\mu/4\) on each side, the squared modulus of the one-site characteristic function is \(e^{\mu(\cos(2\pi s)-1)}\).
Reversing the independent list preserves its law.
Integration over the coefficient torus selects equality of the two integer residue columns, with probability \(e^{-N\mu}Z_N(\mu)\).
Jensen's inequality for the negative log mass of the realized residue gives \(H(R_N(W))\ge N\mu-\log Z_N(\mu)\).
This part of C319 v3 (5) uses only the input law.
The pressure in C933 v136 uses the same columns and Haar probability, and its length limit equals the supremum in v3.
Indeed \(e^{-Nt}Z_N(t)\) is a zero residue probability for differences with means \(t/2\), and two zero residues concatenate to zero.
Thus (2) bounds the discrepancy from \(\mu-h_x\) by \(p_P(\mu)=o(\mu)\) uniformly in the output.
The equivalence for an \(o(\mu)\) infimum follows along any such shrinking sequence.

In C319 v3 (6) take \(a=0\) and \(Y=y\).
The unit \(X^{N-1}\) takes the Laurent sum to (1).
Equal end records force differences below \(1/2\) there, and intersecting translates supply a homogeneous solution bounded by \(1/8\) congruent to the difference.
The remaining integers vanish at both ends, so zero extension gives a Laurent multiple of \(P\), forcing equal residues.
For \(n=N+d\) the evaluation rows have norms at most \(\sqrt n\max(1,|\alpha|)^n\) and the squared absolute evaluation determinant is at least one.
This gives \(\sqrt{\det G}\le n^{d/2}e^{n\mu}\), so the negative log volume costs at most \(N\mu+O_P(\log(2N))\).
Opposite offsets lose at most \(2\pi^2\rho^2\) in the mean cosine sum.
In the full integral dropping phases in the absolutely convergent character expansion gives the upper bound \(Z_N(t)\).
For each occurring pair of record and residue choose a representative whose cosine sum is at least the conditional mean minus an arbitrary positive tolerance.
At fixed record the disjoint translates bound the sum of the corresponding exponential weights.
Sending the tolerance to zero, applying the weight inequality and adding the bounded record entropy gives (6) of v3.
Stationarity and phase maximization give (8) after using (5).
This separation uses no assumption on a driving input.

For a shift by \(j\), the difference from \(X^jR_N(U)\) consists of the omitted first \(j\) terms and added last \(j\) terms, with negative powers allowed by the unit constant term.
At fixed \(B\) the entropy of the discrepancy is bounded independently of \(N\).
Monic division embeds the quotient in the field \(\mathbb Q[X]/(P)\), so multiplication by \(B\) is injective when \(P\nmid B\).
Equivalently all \(B(\alpha)\) are nonzero and \(B(T)\) has finite torus kernel.
The lift \(B(S)y\) has forcing \(B(S)U\), hence the filtered output retains \(h_x\) by the endpoint comparison.
The bound after the length limit is uniform in \(B\), permitting the supremum.
For every Poisson realization, (3) gives \(\mu-h_x\le\mathcal I(W,C)+p_P(\mu)\), with the required sign.

Adjoining a finite observation independent of the input block to the correction word can only increase the information about that block.
In the chain rule with the observation first, its own term vanishes by independence and the remaining term is at most the conditional correction entropy.
For countable side information, merging its tail affects the conditional entropy of a finite correction truncation by at most the tail probability times the log alphabet size.
For any conditioning, the mean entropy omitted by the truncation is bounded by the unconditional entropy of the word given its truncation, which tends to zero.
This proves the stated inequality even for observations of infinite entropy.
It bounds the saving and gives no general achievability statement for conditional entropy.
At \(t=\mu\), (8) forces the character supremum to vanish if \(h_x/\mu\to1\) along shrinking inputs.
The candidate supplies no contrary family of outputs and leaves the unrestricted gap question open.

### Input evidence and limits

I checked the selected proved decisions and relevant review bindings for C319 v3 and C933 v76, v136, v148, v152 and v157.
Their respective mathematical prefixes of 22,177, 38,950, 27,200, 11,582, 15,828 and 12,645 bytes reproduce the SHA-256 digests in the findings bound below.
For v157 the 12,646 bytes reported in R2266 include an extra line feed before the assessment history.
R2260 matches at 12,645 bytes and the truncation argument is unchanged.
I accept [C933 v136 (1)](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) at the scope independently covered by R2152 and R2153.
I checked the pressure interface and order of limits here and relied on those reviews for the underlying estimates.

The source evidence is sufficient for these uses.
Smy08, arXiv math/0701397v2, §1 gives the total natural logarithm with multiplicities and no degree divisor.
Section 14.2 concerns topological entropy and serves only as a comparison for the direct Haar code calculation.
The earlier hyperbolic coding equality in C303 v1 also serves only as context.
Li26 gives the finite Shannon convention, and the MT10 and BV04 evidence in R2020 agrees with the entropy identities used here.
I used local inspection records without reopening the publications or auditing their original proofs.
This review covers the stated intermediate argument and its input interfaces without formal verification.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C319 v7 question](../../claims/Yin_C_G0319_v7.md#origin) | I checked the proposed optimization and the scope of the comparison with hyperbolic coding. |
| [Finding](#finding) | [C319 v7 statement](../../claims/Yin_C_G0319_v7.md#statement) | I checked the admissible laws, rates, bounds (2)–(3), infima, example and limiting equivalence. |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0319_v7.md#rates) | I checked countable entropy, mixed subadditivity, the lattice estimate and the exponent in (4). |
| [Finding](#finding) | [Lift changes](../../claims/Yin_C_G0319_v7.md#endpoints) | I checked the reversed coefficients and the two entropy comparisons with the endpoint residue. |
| [Finding](#finding) | [Bounded code](../../claims/Yin_C_G0319_v7.md#code) | I checked the quotient, the net including neutral roots, atoms at the cut and both limits in (5). |
| [Finding](#finding) | [Fixed joining](../../claims/Yin_C_G0319_v7.md#fixed) | I checked support, phase randomization, integrability and both infima in the proof of (6). |
| [Finding](#finding) | [Joining bounds](../../claims/Yin_C_G0319_v7.md#comparison) | I checked the lower bound for all joinings, (7) for the product law and the uniform Poisson estimate. |
| [Finding](#finding) | [Haar input](../../claims/Yin_C_G0319_v7.md#haar) | I checked the volume bound for each word, full finite alphabet rate and attainment with a bounded lift. |
| [Finding](#finding) | [Character and side information](../../claims/Yin_C_G0319_v7.md#bias) | I checked (8), all polynomial observations, the Poisson consequence and countable independent side information. |
| [Finding](#finding) | [C319 v3 conventions](../../claims/Yin_C_G0319_v3.md#statement) | I checked the shift, digit means, pressure columns and supremum normalization. |
| [Finding](#finding) | [C319 v3 companion coordinates](../../claims/Yin_C_G0319_v3.md#state) | I checked the real invariant spaces, unimodularity and bounded powers on the neutral space. |
| [Finding](#finding) | [C319 v3 input residue](../../claims/Yin_C_G0319_v3.md#input) | I checked the collision and entropy steps in (5) for the unfiltered word. |
| [Finding](#finding) | [C319 v3 end records](../../claims/Yin_C_G0319_v3.md#separation) | I checked (6) at zero offset for an arbitrary centered output lift and every phase. |
| [Finding](#finding) | [C933 v76 finite laws](../../claims/Yin_C_G0933_v76.md#masked) | I checked (15), the chain rule and the conditioning inequalities. |
| [Finding](#finding) | [C933 v152 weights](../../claims/Yin_C_G0933_v152.md#image) | I checked (3) on finite supports with positive weights. |
| [Finding](#finding) | [C933 v157 truncation](../../claims/Yin_C_G0933_v157.md#rounding) | I checked exhaustion by finite sets and subadditivity for countable laws. |
| [Finding](#finding) | [C933 v148 collisions](../../claims/Yin_C_G0933_v148.md#averaging) | I checked the one-site exponent and the full residue collision identity (9). |
| [Finding](#finding) | [C933 v148 separation](../../claims/Yin_C_G0933_v148.md#separation) | I checked the end record and zero extension argument as used in v3. |
| [Finding](#finding) | [C933 v148 volume](../../claims/Yin_C_G0933_v148.md#volume) | I checked the evaluation determinant, ellipsoid volume and symmetric offsets used in v3. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | I checked the first conclusion of (1) at the total measure for every shrinking monic sequence. |
| [Finding](#finding) | [C303 v1 comparison](../../claims/Yin_C_G0303_v1.md#homoclinic-entropy-equality) | I checked the context of the earlier hyperbolic coding equality only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the monic specialization of the total natural logarithmic measure in §1. |
| [Finding](#finding) | [Smy08 U004](../literature/Smy08/Yin_U004.md#smy08-toral-entropy) | I checked the hypotheses and normalization of the topological entropy comparison in §14.2. |
| [Finding](#finding) | [Li26 U001](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked the finite Shannon convention cited through C933 v152. |
| [Finding](#finding) | [R2266](Yin_R_G2266_v1.md#finding) | I checked the v3 review scope for the collision, real separation and companion arguments. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | I checked the v76 entropy binding and the recorded MT10 and BV04 attribution. |
| [Finding](#finding) | [R2252](Yin_R_G2252_v1.md#finding) | I checked coverage of the v152 weight inequality. |
| [Finding](#finding) | [R2260](Yin_R_G2260_v1.md#finding) | I checked the v157 finite truncation argument and the reviewed digest. |
| [Finding](#finding) | [R2246](Yin_R_G2246_v1.md#finding) | I checked the v148 bindings for separation, volume and collisions. |
| [Finding](#finding) | [R2247](Yin_R_G2247_v1.md#finding) | I checked the second v148 coverage of those three calculations. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I checked the independent evidence for normalization, quantifiers and removal of the fixed input cost in v136. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I checked the second independent coverage of the supremum and unrestricted pressure limit in v136. |
