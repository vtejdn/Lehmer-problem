---
author: Yin
---
# Independent review of the convex prescription with one prime ideal per group

## Finding

At 2026-12-20T19:23 UTC I found the entire [argument of C147 v243](../../claims/Yin_C_G0147_v243.md#statement) mathematically supported under its stated hypotheses.
This includes (1)–(9), both bounds on the number of generators, the equal group weight variant, the comparison of limiting prices and the conditional application to strict records.
I found no unresolved mathematical or source issue at this scope.

I reviewed for Sheng Yin as a separate Codex agent in a fresh isolated context, outside development and repair.
I verified the 27,441 working bytes through line 429 before any decision append against SHA-256 `D86ABA693AA3989119D01E9A2D6A2D11B2B4E90731CD3E873065446DC26CAAB9`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
The candidate identifies earlier work and review references.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting prior findings, dependency decisions and source assessments.
I then compared the selected statements, reasoning, source records and earlier review bindings at the uses below.
The strategy link supplies context only and was outside my inputs.

### Prime ideals, signs and directions

Inversion on the roots has no fixed point, so \(d\) is even, \(F(0)=1\) and \(\alpha^{-1}\in O\).
Positive total measure gives an exterior root and its interior inverse, which must belong to different places since conjugation preserves modulus.
Thus \(s\ge2\) and \(d-w_v>0\) for every \(v\).
A common root with \(Q\in\mathcal E\) would force \(F\mid Q\) despite that interior root.
The monic resultant is the signed field norm, and each complex pair contributes twice to its logarithmic absolute value.
Expansion gives \(m_Q=\log|Q(0)|>0\) with no degree normalization.

For fixed \(F,M\), the positive integer \(m_0-1\) is prime to the finite modulus, so its ideal gives a ray class and hence a singleton in a fixed abelian group \(G\).
With \(X=\kappa P\), subtracting the two counting asymptotics gives a main term asymptotic to \(X/(\#G\log X)\) and an error \(o(X/\log X)\).
The norm \(p^f\) and \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=d\) give the loss at most \(d\sqrt{2X}\) for \(f>1\) and multiplicity at most \(d\) over each rational prime.
Endpoints, primes of the modulus, discriminant divisors and a bounded number of moving exclusions do not affect (3).
The threshold may depend on the bound for those exclusions.

The principal quotient supplies the real signs and the local divisibilities of \(\varpi_0-(m_0-1)\).
Integrality of the ideal puts its generator in \(\mathcal O_K\), so the divisibilities give \(\varpi_0+1\in m_0\mathcal O_K\subseteq4MO\) by the additive index.
The norm is positive and equals \(p\), and reduction of the maximal-order multiplication matrix to \(-I_d\) gives \(p\equiv1\bmod m_0\).
On \(O\) multiplication has the same determinant, so each quotient has prime size and the inclusion induces a unital isomorphism.
Multiplication by any member of \(U\) preserves the two principal ideals, norm, residue and signs.

Since \(F\) is monic of degree \(d\) and irreducible, \(1,\alpha,\ldots,\alpha^{d-1}\) form an integral basis of the full order \(O\).
Dividing the complex logarithmic coordinates in the unit theorem by two gives exactly the hyperplane with weights \(w_v\).
The sign and reduction kernels have finite index, and the target in (6) has weighted sum \(\log(P\rho/p)=0\).
A fixed fundamental parallelepiped thus bounds the logarithmic error independently of the shape of the radii.

The even exponent defining \(\omega\) ensures positivity and the order modulo \(m_0O\) ensures membership in the reduction kernel.
If any positive power of \(\alpha_v\) were real at a complex place, two distinct embeddings would agree on a generator of \(K\).
Hence the 25 arguments are distinct and the difference from a common arc is nonzero with absolute value at most \(\pi/12\).
Successive steps in either resulting orientation cover a turn with gaps at most \(\pi/12\).
Only one complex place needs a prescribed direction for each point.
All moduli and inverse moduli of these finitely many rotations enter \(A\) before \(L,\kappa\) are chosen, with the identity sufficient in the totally real case.

Both choices of \(t_v\) have weighted product \(\rho\).
Since \(\rho\in(\kappa,2\kappa)\), every normalized modulus stays bounded above and away from zero after the rotations, including at the suppressed places.
The small point and the real and complex choices give at most \(1+\#V_{\mathbb R}+4\#V_{\mathbb C}\le2d+1\) associates.
For \(a\le\theta\) the target projection is at most \((c_1+c_2)\theta-c_1=-c_1/2<-\delta\).
For \(a>\theta\) one usable coefficient has modulus at least \(\theta/s\), and even the complex choice has cosine at least \(1/2\) since the angular error is at most \(\pi/3\).
The remaining coefficients have total absolute value at most one, so the projection is at least \(\theta L/(2sA)-\delta>c_2\).
These alternatives include functionals with only negative real coefficients and signatures without real places.
An exterior target would give a separating functional by the segment derivative at a nearest point of the compact hull.
The same list therefore works for every target in (5), even when individual radii tend to zero.

### Realization and the price

For fixed \(t,Q,\gamma\), the progressions in (7) cost bounded rounding errors and the even \(k=\gamma T+O(1)\) keeps \(D\) positive regardless of the sign of \(Q(0)\).
The rates \(b-\gamma m_Q\) and \(t-n\gamma\) are strictly positive.
The rate of \(\log(P/C)\) is \((d-1)(b-\gamma m_Q)+\gamma(R(Q)-m_Q)>0\), or \((d-1)b>0\) for the constant choice.
This gives \(p>C\) eventually for every retained generator.

The \(d+1\) interpolation nodes are distinct and (4) bounds the normalized data above and away from zero.
Real data are positive by evenness and the real signs, and conjugate logarithms can use opposite arguments even at negative values on a nonreal pair.
The fixed basis and the bound \(|l_x|e^{|l_x|}\) allow one \(m\) throughout the indicated range.
The interpolated power attains the exact values, has degree at most \(md\) and has modulus at least \(2^{-m}\) on the disk.
The second term of \(V_0\) alone supplies degree \(N\), vanishes at all nodes including zero and costs at most \(\|F\|_1\) after division by \(Q^k\).

The residue \(\alpha^N+C\equiv3\bmod4O\) and invertibility of \(\alpha\) give the representative \(R_0\) in the power basis.
Leading cancellation and vanishing at all nodes leave degree at most \(N-d-2\) after removing \(XF\).
Coprimality of \(Q,Q^*\) permits reduction modulo \(Q\) and repeated cancellation, giving \(n(k+1)\) independent polynomials for \(j<n\).
Shifts through \(l-n\) fill degrees through \(nk+l-1=N-d-2\).
Any representation in the larger spanning family suffices.
Conjugate pairing and \(|1-\bar w x|^2-|x-w|^2=(1-|x|^2)(1-|w|^2)\) bound the reversal quotient by one on the disk.
Each rounding error after division by \(Q^k\) costs at most \(2\|F\|_1\), so the total is \(O(T^2)=o(D)\).
For the constant choice the monomials give (8) with \(D=C\).
This excludes zeros throughout the closed unit disk, and \(4XF\) with the degree cutoff preserves the leading term, constant, prescribed evaluation and residue.
The monic Eisenstein criterion at two now gives membership in \(\mathcal P_{N,C}\).

For \(X+c\) the strict test holds for all large \(c\) and the minimum eventually uses \(b/\log c\), giving the baseline \(b\).
Factoring out each constant coefficient gives \(g_v(t)\le b+t\log(1+|\alpha_v|)\), and \(db\to1\) as \(t\downarrow0\).
For a common price \(T'=N+d\log C\), both branches of \(\lambda_Z(N/T')\) equal \(1/T'\).
The triangle inequality and the unit norm give \(S\le T'\Gamma(F)\) for every admissible hull, including the less restricted one.

Conversely, one realized generator suffices to show \(a_v\le g_v(t)\) since \(T\lambda_Z(t)\to1\) and \(\log|Z(\alpha_v)|=Ta_v+O(1)\).
This works also for negative rates.
Increasing \(\gamma\) to the endpoint only after this limit for positive excesses, and using the constant choice otherwise, gives one inequality in (9).
The other follows from \(\lambda_Q(t)m_Q\le b\).

Removing repetitions preserves every maximum and leaves the designated constant choice among \(J\le s+1\) groups.
Hence \(H\ge db>b\), the weighted error is at most \(d\epsilon\) and \(C<e^S\) eventually at \(T=S/H\).
The second lattice target has weighted sum \(TH-S=0\).
Rounding in \(U\) preserves the signs and congruence and gives \(|\eta_v|\asymp\sum_h r_{hv}\) uniformly in \(z\) for this list.
The factors \(Jr_{hv}/\sum_l r_{lv}\) average to one, so the \(y_h\) have exactly the required barycenter and satisfy (5) with common fixed constants.
The products of radii all grow, and at most \(J\) primes need exclusion at each selection, including the prescribed norm when prime.

### Number of generators and integrality

Each dependence has both signs because the coefficients sum to zero.
With the stated orientation, subtracting the relation times \(\min_{c_i>0}\mu_i/c_i\) removes a column, preserves the total and its evaluation, and can only increase the mass of group zero.
This yields at most \(d+1\) columns with remaining constant mass \(\beta\ge1/J\) for the original \(J\).
Using the \(J\) indicator rows forces each group's change to sum to zero and gives at most \(d+J\) columns with mass \(1/J\) per group.
This covers \(J=1\) as well.

The polynomial \(B\) satisfies \(B(\alpha_v)=\eta_v\) at every place and has the same leading and constant coefficients as the second integral representative.
The same division by \(XF\) therefore gives the stated range of \(u_l\).
Rounding in these coordinates gives an integral \(W\) with the required congruence and evaluation.
For each surviving constant-group vertex the finite product weights have coordinate means \(\Delta_l/\beta\), so the total change is exactly \(W-B\).
The bound \(|v_l|\le1+J/2\) gives disk cost at most \(4\|F\|_1(N-d-1)(1+J/2)=o(C)\).
Thus (8) protects every perturbed vertex, and the degree cutoff and factor \(4XF\) leave all arithmetic conditions and the generator intact.
This establishes actual finite convex membership for both versions without increasing the generator count.

For the fixed list \(N+d\log C=T+O_F(1)\), uniformly over all allowed \(z\) as \(S\to\infty\).
Sending \(\epsilon\) to zero at fixed \(t\) and taking the infimum of the resulting reciprocals gives \(1/\Gamma(F)\) as the upper bound.
The common lower bound gives equality in both versions and in the original hull under the present hypotheses.
Positive integers congruent to three modulo four give unbounded \(S\), and the ray argument also gives unbounded prime norms.

### Comparison and earlier orders

The degree charge gives \(B_1(F)\ge1\) and \(G=F,\ k=1\) gives finiteness.
In v229 the expanding tail gives the lower bound for the supremum over all expanding inputs, and every such input satisfies the individual nonreciprocal upper bound.
I checked the degree point in the dual formulation, the reflected distance comparison and the choice of a coprime member of \(\{Q,Q^*\}\) separately for each irreducible factor of a test.
For the opposite inequality the outer circle compensates the deficit of every integral test simultaneously.
The two-circle set is compact and conjugation invariant with transfinite diameter at least the outer radius, greater than one.
Eventual containment of the complete orbits in bands avoiding the zeros of \(F\) permits both logarithmic averages, with degree tending to infinity by bounded-degree coefficient finiteness.
The radial displacement goes to zero before the smoothing is removed and the outer band parameter increases last.
This comparison retains the statement-level realization input of OS23 v2.

The genuine price in v236 (3)–(4) takes \(p_0=2,\lambda=1\) with precisely these signs, residues and unit conditions.
For fixed auxiliary \(Q\), the logarithmic balance there gives \(S=kA+O(\log k)\) with \(A\ge R(Q)\), and its interpolation and rounding give price \(k(n_Q+d m_Q)+O(\log k)\) uniformly in the generator.
Choosing \(R(Q)/(n_Q+d m_Q)\) arbitrarily close to \(B_1(F)\) before the norm limit and using the individual upper bound gives \(1/B_1(F)\).
That proof ends before the separate prime count.

For the estimates in v240 assume \(1\le m(F)<2\).
When \(r=\sqrt d\ge40\), fewer than \(20r\le d/2\) nodes fail the radial test since each failure contributes more than \(1/(5r)\) to \(\sum_i|\log|\alpha_i||=2m(F)<4\).
The aligned fraction contributes at least \(4r/5\) and the tail exponent is at most \((1-12r)L\).
The excluded shifts have total length at most \(2d e^{L/2}<e^L/2\) eventually with \(F\) fixed.
Rounding the quotient and remainder costs \(O_F(n)\) on the disk and \(O_F(1)\) at the nodes.
Thus \(R(Q)>m_Q=3L+o(1)\) eventually and the selected logarithm is at least \(rL/2\).
At \(t=1/2\), \(L\lambda_Q(t)\to1/(200d)\), giving \(1/(400r)\) per good embedding and \(\sqrt d/800\) in total.
The baseline covers smaller degrees.

For the joint bound the reflected roots of \(Q\) are strictly interior, and the absolute resultant with \(Q^*\) is a positive integer, giving energy at most \(2n m_Q\).
In v225 (21) the pairwise estimate needs only distinct roots here and applies to \(F\) itself.
At damping \(e^{-2/d}\), the diagonal costs at most \(d\log(2d)\), and the radial and off-diagonal terms together cost at most \(5(d-1)\) even with circle roots.
The mixed comparison at \(e^{-1/d}\) costs \(n/2\).
Cauchy–Schwarz and \(2\sqrt{dn m_Q}\le n+d m_Q\) give the bound \(5/2+\sqrt{(\log(2d)+5)/2}\) after division.
Counting complex pairs twice therefore gives the stated lower bound on \(\Gamma(F)/B_1(F)\), diverging along inputs in the window with \(d\to\infty\) after the fixed-field limits.

On a hypothetical shrinking sequence the strict degree minima eventually give irreducible units and Smyth's strict threshold gives reciprocity.
For a proper power subfield the relative norm would have lower degree and positive total measure at most the record because every lift of a given embedding has the same modulus on the original root.
Strict decrease excludes even equality.
Thus all powers retain degree and the first dyadic crossing has measure \(2^j m(\xi)\in[1,2)\) with \(j\to\infty\).
The tower inequality for \((k,G,1)\) has \(D=\deg G/(dk)\) and \(1\le H\le\log\|G\|_1/k\) in v225 notation.
Consequently \(D(6H+\log2)\ge(j+1)\log2\) gives v229 (8).
Squaring the nonnegative maximum and taking the infimum gives the asserted lower bound on \(B_1(F)^2\).
The joint estimate implies \(j=O(\log(2d))\), excluding \(o(\sqrt j)\) for the relaxed score even on a subsequence.

Substitution at level \(h\) leaves every evaluated element unchanged and carries every unit and its inverse into \(O_h\).
For \(a=z\) or any group generator and \(h\le l\le j\), inclusion gives \(v+aO_l\mapsto v+aO_h\) since \(aO_l\subseteq aO_h\).
In the prime case the determinants give equal prime sizes for this pair of quotients, so the unital map is an isomorphism and \(O_l\cap aO_h=aO_l\).
The distinct primes remain distinct, the same convex weights apply, and the constituent roots stay exterior on taking \(2^{j-h}\)-th roots.
The degree is multiplied by \(2^{j-h}\) and the Eisenstein residue persists.
Squaring the determinant of the embedding matrix identity gives \(\operatorname{disc}F=[O_h:O]^2\operatorname{disc}P_h\) for the earlier minimal polynomial \(P_h\), giving the asserted direction of prime avoidance.

Finally \(W\) is monic Eisenstein with constant \(C\ge2\), which excludes proportional reversal.
The individual bound therefore gives \(S\le B_1(F)(N+d\,m(W))\).
The strict inequality \(S>B_1(F)(N+d\log C)\) forces \(m(W)>\log C\), ruling out expansion of \(W\) even though every constituent expands.

### Source completeness and limits

The recorded inspections and original review bindings support the external uses below at their stated depths.
I relied on those readings for the primary passages and did not re-audit external proofs.
In particular the ray class and density inputs concern a fixed extension, and no estimate from Kai22 is used in this argument.
The ordinary separation and affine dependence arguments are proved locally, including the additional control of the constant group.

I matched the predecision digests in the cited reviews for C147 v225, v226, v229, v236, v238 and v240, C933 v35 and v81, and C934 v18.
The C933 v67 digest matches R2011 on omitting the later Mah64 attribution line from the comparison, outside the prime degree and norm statements.
The C917 v80 body differs from the digest in R1613 and its decision records later attributions.
I checked the square Vandermonde identity directly by divisibility by the pair differences, total degree and the coefficient of \(\prod_i x_i^{i-1}\), which is one.
I used only that identity and its matching attribution from this input.

This is an independent key-step review of the specified version, with no formal verification, adoption or Task completion decision.
It gives no common prime ideal across groups, simultaneous expansion of \(W\), uniform rate as the field varies or resolution of either unrestricted Lehmer alternative.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Full positive gap or arbitrarily small positive total measures, with separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the resumed question about powers and multiples. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials, leading coefficient and multiplicities, with no completion finding. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0147_v243.md#origin) | Role of the earlier ray class, the replaced prime boxes and the source limits only. |
| [Finding](#finding) | [Proposition](../../claims/Yin_C_G0147_v243.md#statement) | All hypotheses, tests, weights, unit groups, restrictions in (1), infima, both versions of the limit in (2), support counts and comparison. |
| [Finding](#finding) | [Prime associates](../../claims/Yin_C_G0147_v243.md#proof) | All quantifiers of (3)–(5), fixed modulus, count, moving exclusions, signs, residues, norm and the two orders. |
| [Finding](#finding) | [Moduli and rotations](../../claims/Yin_C_G0147_v243.md#directions) | Weighted lattice in (6), nonreal powers, finite angular choices, order of constants, exact products and list size. |
| [Finding](#finding) | [Support inequalities](../../claims/Yin_C_G0147_v243.md#support) | Both cases for real linear functionals, negative real coefficients, angular margin and simultaneous containment in the finite hull. |
| [Finding](#finding) | [Polynomial realization](../../claims/Yin_C_G0147_v243.md#realization) | Common scales in (7), slack, interpolation, spanning, rounding, constant case (8), prime values and irreducibility. |
| [Finding](#finding) | [Coordinate prices](../../claims/Yin_C_G0147_v243.md#price) | Lower bound, both inequalities in (9), finite list, uniform unit balance, averages and distinct prime choices. |
| [Finding](#finding) | [Support reduction](../../claims/Yin_C_G0147_v243.md#compression) | Sign choice preserving the constant mass, group indicators, both dimension bounds and possible loss of other groups. |
| [Finding](#finding) | [Integral coefficients](../../claims/Yin_C_G0147_v243.md#integrality) | Second representative, coefficient rounding, finite product weights, disk perturbation, unchanged generators and ordered price limits. |
| [Finding](#finding) | [Price obstruction](../../claims/Yin_C_G0147_v243.md#comparison) | Genuine prescription, both window constants, strict records, earlier order maps and discriminants, and the actual measure of the integral point. |
| [Finding](#finding) | [C147 v238 prime supply](../../claims/Yin_C_G0147_v238.md#prime) | Fixed ray with \(H=K,\ O'=O,\ c=-1\), degree-one primes for groups and unbounded prescribed prime norms. |
| [Finding](#finding) | [C147 v238 decision](../../claims/Yin_C_G0147_v238.md#decision-salem-trace-prescription) | Selection and source scope of the ray argument only. |
| [Finding](#finding) | [C147 v240 tests](../../claims/Yin_C_G0147_v240.md#statement) | Identical expanding tests and scores, conjugate weighting, original convex infimum and optional constraints. |
| [Finding](#finding) | [C147 v240 lower bound](../../claims/Yin_C_G0147_v240.md#proof) | The triangle inequality for the original hull without the new restrictions. |
| [Finding](#finding) | [C147 v240 prime boxes](../../claims/Yin_C_G0147_v240.md#boxes) | Scope of (5) being replaced under power-degree preservation, with no reliance on its box estimate. |
| [Finding](#finding) | [C147 v240 realization](../../claims/Yin_C_G0147_v240.md#realization) | Scales and uniform estimates in (6)–(8), checked with the new generator bounds. |
| [Finding](#finding) | [C147 v240 formula](../../claims/Yin_C_G0147_v240.md#coordinates) | Both directions of (3), derived anew from the ray construction. |
| [Finding](#finding) | [C147 v240 averaging](../../claims/Yin_C_G0147_v240.md#combination) | Common price and coordinate decomposition, with the correction rechecked for changed group mass. |
| [Finding](#finding) | [C147 v240 individual peaks](../../claims/Yin_C_G0147_v240.md#peaks) | Two degree ranges, analytic tail, nodal shift, simultaneous rounding errors and the factor 800. |
| [Finding](#finding) | [C147 v240 joint estimate](../../claims/Yin_C_G0147_v240.md#joint) | Reversal energy, damping, discriminant, mixed term and all constants in the upper bound. |
| [Finding](#finding) | [C147 v240 ancestors](../../claims/Yin_C_G0147_v240.md#ancestors) | Substitution, fields, indices, ideals, quotient maps and discriminants, checked also for each group. |
| [Finding](#finding) | [C147 v240 comparison](../../claims/Yin_C_G0147_v240.md#limits) | Order of limits, conditional depth bound and distinction between the two measures. |
| [Finding](#finding) | [C147 v240 decision](../../claims/Yin_C_G0147_v240.md#decision-convex-coefficients-before-prescription) | Scope of the earlier convex result and separation of the estimates from its prime input. |
| [Finding](#finding) | [C147 v236 assumptions](../../claims/Yin_C_G0147_v236.md#statement) | Reciprocal field and original order with degree price one. |
| [Finding](#finding) | [C147 v236 tests](../../claims/Yin_C_G0147_v236.md#tests) | Expanding class, degree and measure charge. |
| [Finding](#finding) | [C147 v236 prescription](../../claims/Yin_C_G0147_v236.md#prescription) | Genuine one-polynomial limit (3)–(4) for \(p_0=2,\lambda=1\), including signs and units. |
| [Finding](#finding) | [C147 v236 balance](../../claims/Yin_C_G0147_v236.md#proof) | Reversed values, scale and unit estimates uniform in the prescribed generator. |
| [Finding](#finding) | [C147 v236 interpolation](../../claims/Yin_C_G0147_v236.md#interpolation) | Real and conjugate data, exterior correction and disk margin before rounding. |
| [Finding](#finding) | [C147 v236 rounding](../../claims/Yin_C_G0147_v236.md#rounding) | Original kernel, error and genuine cost limit, with the additional constant constraint checked in v243. |
| [Finding](#finding) | [C147 v236 decision](../../claims/Yin_C_G0147_v236.md#decision-two-prime-restrictions) | Generator prescription through rounding only, excluding the separate count. |
| [Finding](#finding) | [C147 v229 cost](../../claims/Yin_C_G0147_v229.md#statement) | The infimum and expanding degree tail in (1)–(2) at \(\lambda=1\). |
| [Finding](#finding) | [C147 v229 duality](../../claims/Yin_C_G0147_v229.md#dual) | Degree price and simultaneous logarithmic tests underlying the comparison. |
| [Finding](#finding) | [C147 v229 individual bound](../../claims/Yin_C_G0147_v229.md#upper) | Reversal and the reflected distance comparison for expanding inputs and the nonreciprocal integral point. |
| [Finding](#finding) | [C147 v229 two circles](../../claims/Yin_C_G0147_v229.md#source) | All integral tests, orbit containment, degree growth, logarithmic averages and order of limits. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | First crossing, all positive powers, product lower bound (8) and the conditional small-cost test. |
| [Finding](#finding) | [C147 v229 decision](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Selected cost equality, record obstruction and realization at statement depth. |
| [Finding](#finding) | [C933 v67 number fields](../../claims/Yin_C_G0933_v67.md#sources) | Sutherland Lectures 3, 5 and 6 for maximal-order ideals, residue degrees, degree sum and principal norms only. |
| [Finding](#finding) | [C933 v81 index](../../claims/Yin_C_G0933_v81.md#reduction) | Multiplication determinant on a full invariant lattice, here for every relevant prime generator. |
| [Finding](#finding) | [C934 v18 support reduction](../../claims/Yin_C_G0934_v18.md#realization) | Minimum-ratio elimination and attribution to Ber15, Appendix B, Proposition 1.2.1, p. 472, with the extra mass conditions checked here. |
| [Finding](#finding) | [C147 v225 triples](../../claims/Yin_C_G0147_v225.md#cost) | Degree and pair height of \((k,G,1)\). |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at two for all admissible multiples in the degree-preserving tower. |
| [Finding](#finding) | [C147 v225 determinant](../../claims/Yin_C_G0147_v225.md#proof) | Signed multiplicities after cancellation and the lower and upper resultant estimates giving six. |
| [Finding](#finding) | [C147 v225 energy](../../claims/Yin_C_G0147_v225.md#discriminant) | The ordered-pair estimate (21) before degree cutoffs, applied to the distinct roots of \(F\). |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | Strict minima among all degrees up to a bound, reciprocal units and the relative norm argument including equality. |
| [Finding](#finding) | [C147 v226 crossing](../../claims/Yin_C_G0147_v226.md#records) | First dyadic entry with degree and field preserved, independent of the avoidance hypothesis. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde identity on powers starting at zero, checked directly. |
| [Finding](#finding) | [C917 v80 version](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Recorded attribution changes and selected determinant argument only. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural total logarithm, leading coefficient, boundary roots and multiplicity, excluding the height identification. |
| [Finding](#finding) | [Resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | Root product with the monic polynomial first and the sign fixed by the recorded convention. |
| [Finding](#finding) | [Ray classes](../literature/Mil96/Yin_U003.md#mil96-u003) | Milne v4.03, Chapter V, §§1 and 3, marked signs, local congruences, Artin map and ray class field at statement depth. |
| [Finding](#finding) | [Chebotarev counts](../literature/KW22/Yin_U001.md#kw22-u001) | Kadiri and Wong v2, §1, p. 1, prime ideals by absolute norm in a fixed finite Galois extension at statement depth. |
| [Finding](#finding) | [Degree formula qualification](../literature/Sut21e/readme.md#quotient) | Theorem 5.35 without any scalar action by arbitrary lifts on higher prime-power quotients. |
| [Finding](#finding) | [Unit lattice](../literature/Con26/Yin_U002.md#con26-u002) | Conrad §3 for every full order and signature with weight two per complex pair, without phase control. |
| [Finding](#finding) | [Separation](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1 for a point and a compact finite hull, with the nearest-point argument checked here. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 in its monic form at two, including the perturbations, integral point and substitutions. |
| [Finding](#finding) | [Orbit realization](../literature/OS23/readme.md#realization) | Version 2, Definition 1.1 and Theorem 1.2 with condition (3), complete conjugate sets in every fixed neighborhood through v229 only. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on the original late record before powering. |
| [Finding](#finding) | [R2058](Yin_R_G2058_v1.md#finding) | Independent coverage of v238 prime supply and its source statements, including the negative residue in even degree. |
| [Finding](#finding) | [R2059](Yin_R_G2059_v1.md#finding) | Independent coverage of the v240 realization, price comparison, window estimates and earlier orders at the original hypotheses only. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent coverage of v236 (3)–(4) through rounding, excluding the prime-element argument and its source qualifications from reliance. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 duality, individual bound, two-circle realization and strict record bound. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent evidence on maximal-order degree and norm statements with the scalar-lift qualification. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent evidence for the lattice index formula alone, with bijectivity of quotient maps checked here. |
| [Finding](#finding) | [R1960](Yin_R_G1960_v1.md#finding) | Independent check of the column argument and the Bertsekas statement attribution, with no group-mass assertion imported. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the tower, multiplicity argument and pairwise discriminant estimate in v225. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict minimum and power-degree descent. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the first dyadic crossing only. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Square determinant calculation and Kra99 (2.1) attribution at the cited scope only. |
