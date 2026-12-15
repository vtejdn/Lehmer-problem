---
author: Yin
---

# Simultaneous contours and exact common factors in C933 v57

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T23:02 UTC I found the full [statement and argument of C933 v57](../../claims/Yin_C_G0933_v57.md#statement) supported at the stated scope.
The unconditional estimate (1) holds for the indicated finite mixtures, and (3) gives one choice of positive proportions for every row and every vector of radii, including the integer version for all \(k\ge d\) eventually.
The comparison in (5) permits these proportions.
It supplies no pair of interpolants realizing them.
The nonzero-value argument and the general lower bound in (5) use the external inputs distinguished below.
Neither alternative of the unrestricted Lehmer problem follows.

Sheng Yin is the human record author.
I worked in a separate Codex context outside development and repair, with no collaborator dialogue, defense or earlier verdict on v57.
I received the fixed locator, digest, review questions and Task limits.
Before inspection I verified SHA-256 `99AE488282AC7A53C7DA30A53ECF3AC519E9405D6B422D4070B642E86A65648E` on the 40,441 working bytes, lines 1–697 before any decision append.
I read the applicable rules and Task materials, then the candidate, the necessary mathematical arguments and the source statements and conventions.
The candidate itself describes its provenance and identifies earlier reviews.
I formed my first findings before consulting the prior project verdicts and comparing their bindings with the selected dependency decisions.
I found no local mathematics erratum.
This review makes no Claim or Task decision.

### Polynomial data, lattice and proposed supply

All \(d\) embeddings give different images at each positive exponent by degree preservation.
The total measure multiplies by the exponent, so different exponents have disjoint orbits.
The absolute height is that total divided by \(d\), and the unit condition makes the total negative and positive logarithmic parts equal.
The final multiplication column on \(\mathbb Z[\alpha]\) gives the negatives of all nonleading coefficients, hence rank \(g\) on the reciprocal directions in degree \(2g\).
The full input remains available in characteristic zero.

The integral coefficient map for \(p\)-th powering has coordinates \(c_i^p+pH_i(c)\) by symmetry and Frobenius, also at two and for repeated residues.
It fixes integral inputs modulo \(p\) and improves a congruence modulo \(p^a\) by one digit for \(a\ge1\).
Thus \((2,Q_i)=(2,P)\), and for \(i<j\) telescoping gives \(2^{i+1}\mid Q_j-Q_i\) coefficientwise.
Evaluation at \(\beta_i\) and the nonzero degree-\(d\) norm give \(R_{ij}\ge(i+1)\ell\).

Monic division makes the digits of degree below \(d\) in the \(Q_i\)-expansion unique and additive.
The generators \(2^{m-l}Q_i^l\) impose exactly the required divisibilities at digits \(h<m\), and multiplication by \(Q_i\) shifts every digit one place.
This proves the colon identity even at \(m=1\).
The first block reaches every one of the \(2^{dk(k+1)/2}\) classes independently of \(n\).
The logarithmic box count exceeds \(2dak^2\), which exceeds the log index for \(k>3\).
For \(\mu\le\ell/2\), \(n\ge b\).

For the separately divisible pairs the shift stays fixed when both blocks lose \(Q_1\).
The smaller lattice has rank \(2(b-d)\) and index \(2^{d(k-1)k/2}\) in its coefficient coordinates.
The two multiplication maps together multiply volume by \(G_b(Q_1)\).
The triangular integral kernel basis in C209 and evaluation at the \(d\) distinct roots give (7), with the discriminant in the denominator before dropping it.
The zero Fourier coefficient of the centered periodization in the real span gives \(R^{2(b-d)}\) divided by this covolume.
The index ratio is \(2^{dk}\), giving (8).
At \(k=d\), \(\log G_b=o(dk)\) as \(\mu\to0\), since bounded degree and bounded measure permit only finitely many integer polynomials.
The smaller scale adds \(4d\log k\) to the log ratio bound.
Outside the box the squared length divided by that scale squared exceeds \(k^4\).
Keeping half the Gaussian exponent gives the stated tail of log size at most \(-\pi k^4/2+O(k^3)\), negligible even after division by the volume expression.
No proportion of the true lattice mass is inferred.

The constant two and the coefficient bounds at measure at most two give attainment through each degree.
At a strict decrease below \(\log 2\), the leading coefficient has absolute value one, and removing any zero root would contradict strict decrease.
The constant term is therefore nonzero and has absolute value at most \(M(P)<2\), so it too is a unit.
The polynomial is primitive, and additivity would give a lower-degree positive competitor in any proper factorization.
Smyth applies below the strict cubic threshold.
For a power field \(L\) of smaller degree, all extensions of each embedding of \(L\) give the same modulus on \(\alpha\).
The norm \(\gamma\) then has positive total measure \(\mu/[L:\mathbb Q(\gamma)]\le\mu\), contradicting strict decrease even at equality.

For v52 use the generator \(\beta_1\) of \(K\), \(N=2\), exponents \(0,n\), \(\kappa=1\) and the \(O\)-row with \(2^kO\).
At \(k=d\) on a shrinking sequence, \(n\ge d^2\) eventually and \(H=2n\mu/d=k\ell+O(\mu/d)\).
The normalized ideal cost is \(k\ell\), its radical is at most \(\ell=o(H)\), and the field cost with exponent \(1/2\) is \(o(H)\).
Thus \(\tau=k\ell/2\) and the truncated mean is at most \(ak+\log b+2k\mu\), below \(\tau\) by a fixed fraction of \(H\).
The mean exclusion of v52 forces exact cancellation for a nonzero evaluated pair.
Both entries must then be nonzero and the quotient has height \(H\), at most that same mean by integrality, a contradiction.
The exact negation of supply requires an actual shrinking record sequence with a tail on which **every** short lattice pair vanishes in both blocks at \(\beta_1\).
The universal exclusion on a putative sequence gives no such sequence.

### First surviving values and the two upper bounds

The degree of a nonzero block gives \(\sum_i t_i<k\).
The distinct monic factors divide both blocks with integral quotients.
Iterating (6) leaves exponent \(m=k-\sum_i t_i\ge1\), so evaluation gives \(Y\in2^mO\).
At each \(j\) at least one quotient is nonzero at every conjugate by irreducibility and exact common multiplicity.
The untruncated \(E_j\) dominates the mean log modulus of each nonzero component, which is nonnegative by its norm.
For \(Y=0\) it equals \(L_K(v)+h(U)\ge k\ell/2\).
With a zero component it equals \(L_K(Y)\ge m\ell\) since \(U\) is a unit.

For \(uvY\ne0\) I checked the finite comparison underlying v45 (8) with \((V,c,a,x)=(U,v,-u,Y)\).
The archimedean maximum in the triple is bounded by \(2\max(1,|\sigma U|)\max(|\sigma u|,|\sigma v|)\) even when the last maximum is below one.
This justifies using \(E_j\) directly.
The common ideal is \(uO+vO\), and its normalized log norm \(g\) is subtracted in both the lower height bound and the upper radical bound.
At a prime dividing either component, the sum of their orders less the minimum pays for at least one charge.
All other charged primes divide \(Y\).
Above two, \(\sum ef=d\) and \(\sum f\le d\), so the excess is at least \((m-1)\ell\) including ramification.
Canceling \(g\) gives \(\Delta(Y)-2E_j\le H'-\operatorname{rad}_K([Uv:u:-Y])\).
The triple inequality divided by \(1+\varepsilon\) bounds this by \(\varepsilon H'+C_\varepsilon d^{1/2}(1+\delta_K)\), giving (9a).

Only the finite power-basis estimate of v45 (5) is needed here.
The squared embedding determinant contains the square of the order index, and its row bound gives \(\delta_K\le\log d+2\mu\).
No growth hypothesis on \(n\) from the asymptotic part of v45 is needed for this comparison.
With fixed input the field cost is constant for fixed \(\varepsilon\).
For \(\mu\le1,\ k\ge d\) the cost divided by \(k\) is \(O_\varepsilon((3+\log k)/\sqrt{k})\), and \(h(U)/k\le2^j(\ell/2+\mu/(dk))\).
Taking \(k\to\infty\) before decreasing \(\varepsilon\) proves the stated uniform lower bound since \(m/k\le1\).
Other levels enter only through the common divisor.
The varying-input argument gives no uniform error for growing \(j\).

At each center the coefficient of order \(t_j\) in the product uses exactly the linear term in each copy of \(Q_j\).
Taking the maximum across the two blocks first avoids a logarithm of zero.
The binomial bound has argument \(t_j/b=x_j/d\), including zero.
The products over embeddings give the polynomial discriminant and the full monic resultants, each logged and divided by \(d\).
For Jensen the chosen quotient has nonzero center value.
The logarithmic singularities at boundary zeros are integrable, and the log modulus of a centered linear factor has mean \(\log r_z\).
Subtracting the divisor means therefore gives the diagonal as well as every cross term with coefficient \(t_i/k\), while \(b/(dk)=1\) multiplies \(B_j\).
For equal radii the contour expression is at most the constant-radius envelope in v57, whose infimum gives the entropy expression including the zero endpoint.
This direction transfers slack from (3) to both comparisons.
In (10) the cross coefficients \(R_{ji}-\ell/2\) are positive.
For \(M_*\le\ell/12\) the right side is at least \(\ell/12-o_{\alpha,I}(1)\), yielding the asserted lower order for each actual multiplicity.
Dropping a different factor saves only \(x_i\ell/2\) against a loss of at least \(x_iR_{ji}\).

### Unequal depths and the common prime interval

The occurrence masses sum to \(d\), so the logarithmic kernel carries a single \(1/d\).
At constant depth \(1/d\) the squared modulus uses damping \(e^{-2n/d}\) on the weighted sum and \(T=1\).
All series and their termwise derivatives used for a fixed finite mixture converge locally uniformly in \(q>0\).

For (11) the ratio in (12) is maximal at zero angle by the explicit denominators, and concavity of \(\tanh\) gives the bound.
On the dyadic part \(S/2<t_\nu\le S\), adding \(S\) increases a pair depth by a factor at most three.
Positivity gives \(\|\rho_S\|_2^2\le X_S\), so the convolution estimate and Cauchy–Schwarz give \(X_S\ll dm_S+Y_S^2\).
The two signs of each nonzero Fourier frequency give the factor two in \(Y_S^2\).
Summing with weight \(S\) costs at most \(2T\) for the masses and \(O(d\mathcal E(1))\) for the Fourier terms by comparison with the integrals on \([S/2,S]\).
In the derivative the factor \(1/(2d)\) multiplies \(qt(P_{h+qt}-1)\).
The inequality \(qP_{h+qt}\le P_{h+t}\) and symmetry give \(-q\mathcal E'(q)\le\sum_S SX_S/d\).
Integration proves (11) without monotonicity of the individual pair terms or a bound on the depth ratios.

For (14) reflection gives equality in the undamped distance comparison on opposite sides and the disk inequality on the same side.
Damping retains both the square-root factor and \(1-e^{-v}\).
Distinct odd parts separate the exponent lists in (15).
The two radial costs total \((m+l)M\) and damping costs \(qT\).
Once the depths are removed from the distances, each whole orbit pair has weight \(w_iw_j\).
Its resultant is a nonzero integer, and the same-level comparison with the \(p\)-th power has the factor \(p^d\) from all \(d\) evaluations.
This gives the saving \(\omega\log p\).
For (16) the identity rotation has depth \(q/p\).
The other rotations cost \(2(p-1)M+(p-1)qT/p\).
Their divided differences equal \(pz^{p-1}\) at equal roots, including distinct occurrences with different depths.
At unequal roots the powered values are distinct by degree preservation and separation of levels.
The product before taking absolute values is a nonzero Galois invariant algebraic integer for each level pair.
These arguments require equal mass at all conjugates of each occurrence of a level.

When \(\omega<M^{1/4}\) the initial one suffices.
Otherwise put \(A_*=\mathcal E(1)+T\) and assume \(A_*\le M^{-1/3}\omega^{4/3}\), since larger values already suffice.
In \(\binom{2N}{N}\) the floor differences in each prime valuation are zero or one, so the largest power of a given prime dividing the binomial coefficient is at most \(2N\).
The dyadic upper bound for the logarithmic prime product and the resulting lower and upper prime counts justify the same interval for every pair.
Here \(LM^{-1/2}\le Y\le LM^{-2/3}\), so \(\log Y\asymp L\) and \(K_0\gg M^{-2/3}\omega^{2/3}\).
Both \(pM+qT\) and \(LA_*/K_0\) are \(O(LM^{1/3}\omega^{2/3})=o(L\omega)\) uniformly.
The negative real parts in the first comparison survive averaging.
The off-diagonal upper bounds and the \(K_0\) diagonal terms give \(\|W\|^2\ll LM^{1/3}\omega^{2/3}\).
Together with \(\|V_1(q)\|^2\ll LA_*\), Cauchy–Schwarz yields \(A_*\gg M^{-1/3}\omega^{4/3}\).
This proves the stronger assertion including equality at the threshold.
If \(M/\omega^4\to0\), bounded \(T\) can be absorbed eventually.
This proof uses no interpolation or higher \(abc\) input.

### Simultaneous choice and rounding

The arc of measure \(1/3\), the two factors \(1/2\) in comparing \(\log(1+r_z/2)\) with \(t_z\), and the negative logarithmic part of the unit give (17).
In (18), \(2\sinh((t_z+t'_y)/2)\ge r_z\) controls the first radius even at coincident roots.
After division by \(d\) the depth cost is \((T_j+T_i')/2\).

Since \(\omega\ge1/m_I\) and \(M\le M_*\), (1) gives (19).
The midpoint deficit is exactly one quarter of the squared vector distance.
It forces a Cauchy sequence, after which convergence of the objective gives convergence of the depth sums.
Compactness of the finite weight simplex supplies a single subsequence before any test contour is chosen.
The directional inequality follows by taking that limit at fixed mixing parameter and then sending the parameter down to zero.
Averaging (18) against the same sequence gives the coefficients \(3/2\) on \(T^*\) and \(-5/2\) on \(T_j\).
Thus \(D_*\ge3F_*/8-2M_*\) diverges and \(s=2\ell/D_*\) yields (20) for every test.
If a limiting weight were zero, its row would tend as radii shrink to at most \(\mu_j\), contradicting the constant slack.
No minimizing finite mixture or uniform convergence over the tests is assumed.

In (21) the diagonal costs at most \(-\log(1-e^{-2/d})\), and ordered off-diagonal distances contribute \(-\delta_i\).
Increasing the first depths by \(1/d\) increases the radii, and the two norm bounds with depth sums \(T_j+1,1\) give (22).
The constant-radius infimum in (20) forces \(x_j\log(ed/x_j)\ge2\ell-4\mu_j/3\).
For small absolute \(c'>0\), the increasing function on the left is uniformly small at \(c'/\log(2d)\).
Hence \(m_I\ll s\log(2d)\), forcing \(d\to\infty\).
Rounding upwards adds at most \(m_I/k=o(s)\) to the sum and costs at most \(O(s\log^2(2d)/d)+(m_I/k)T_j\) in each row.
The retained \(T_j/24\) absorbs the variable loss uniformly, leaving (3) and sum below one for every integer \(k\ge d\) eventually.
The indicated level window has \(M_*m_I^4=O_c(\mu^{1-c}(1+\log(1/\mu))^4)\to0\).
At \(k=d\) the stronger error-free numerical target in (5) remains feasible even at growing levels.

### External inputs and review limits

I accept the equal-field triple inequality of Ope26u at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` on the retained statement and applicability evidence.
The two fields coincide, the ratio degree is one, the relative ramification charge vanishes, and \(r=2\) has exceptional polynomial one.
With \(u=1/2\) the constant precedes the field.
The tuple has three nonzero entries summing to zero, and height and radical each have one degree normalization.
I also accept the separate relative Jacobian input (J) to v51 at its recorded scope.
The fixed finite list precedes the choice at each place, so the maximizing assignment is permitted.
The finite step weighted by local degree is \(\log N\mathfrak p/d\).
I checked the chart, determinant and unit arguments used through v52, including the specialization of the gap estimate to two positions.
The weighted pivot bounds each coefficient.
Outside the selected primes a nonunit pays the tuple penalty, and the product formula leaves at most the single radical cost.
The resulting finiteness at a gap and the nonzero minor bound force exact rows.
The complementary minima then exclude a nonzero value when the mean cost falls below the final level by a fixed positive fraction of \(H\).
The external comparison for relative Theorem B supplies no separate challenge comparison for (J).
I used the recorded source evidence without a Lean audit, local replay or independent reconstruction of the external proofs.

I checked the named source uses and found no outstanding attribution issue at this scope.
I inspected the local passages of Sut21c, Mah64, LLBS13 and Amo04 and used the remaining source records at their indicated depths.
The pre-assessment prefixes of C933 v35, v45, v50, v51 and v52 match R1890, R1978, R1987, R1990 and R1992 respectively.
The Ope26u unit matches the digest recorded by R1990 and R1992.
The current C926 v5 lines 1–308 and v18 lines 1–186 differ in digest from the candidates in R1584 and R1642 respectively.
I used these older findings for comparison only and independently checked the current Gaussian formula and all the energy calculations used here.
This finding covers those uses without certifying other parts of the two current files or the history of the differences.
R502 and R515 are self-reviews.
I checked the finite Gram and norm arguments directly.
I make no priority, computational verification or Task completion claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v57 statement](../../claims/Yin_C_G0933_v57.md#statement) | All hypotheses, power fields, normalization, conclusions (1)–(5) and quantifiers. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v57.md#origin) | Problem and method attribution only, without checking development history. |
| [Finding](#finding) | [Regularized energy](../../claims/Yin_C_G0933_v57.md#mixtures) | Finite convex combinations, repeated levels, weights, both bounds in (1) and the limiting consequence. |
| [Finding](#finding) | [Contour obstruction](../../claims/Yin_C_G0933_v57.md#contours) | All terms of (2), universal radii, common proportions, integer version and level window in (3). |
| [Finding](#finding) | [Block estimates](../../claims/Yin_C_G0933_v57.md#blocks) | Lattice and (4), exact multiplicities, untruncated mean, both upper bounds and both regimes of (5). |
| [Finding](#finding) | [Interpolation proof](../../claims/Yin_C_G0933_v57.md#proof) | Entire argument from the index through (10), including the supply implication and Gaussian comparison. |
| [Finding](#finding) | [Division in the ideal](../../claims/Yin_C_G0933_v57.md#colon) | All digits, (6), repeated residues, surjectivity, index and box count. |
| [Finding](#finding) | [Proposed supply](../../claims/Yin_C_G0933_v57.md#supply) | Record reduction, exact negation and conditional exclusion at \(k=d\) via the mean cost in v52. |
| [Finding](#finding) | [Separate vanishing](../../claims/Yin_C_G0933_v57.md#volume) | Shift, rank, Gram factor, (7)–(8), truncation and the limit of the volume comparison. |
| [Finding](#finding) | [First surviving pair](../../claims/Yin_C_G0933_v57.md#quotient) | All vanishing cases, (9), the common ideal, prime orders, (9a) and the two orders of limits. |
| [Finding](#finding) | [Upper estimates](../../claims/Yin_C_G0933_v57.md#upper) | Divided derivatives, Jensen at each chosen center, entropy infimum, (10) and the multiplicity threshold. |
| [Finding](#finding) | [Energy proof](../../claims/Yin_C_G0933_v57.md#energy-proof) | All of (11)–(16) and the deduction of (1), including occurrence weights and powering before damping. |
| [Finding](#finding) | [Rescaling](../../claims/Yin_C_G0933_v57.md#rescaling) | Convolution, dyadic bound (13), derivative sign and integration for arbitrary positive depths. |
| [Finding](#finding) | [Mixed powers](../../claims/Yin_C_G0933_v57.md#rotation) | Both parts of (14), all orbit products, nonzero integer factors, diagonal repetitions and (15)–(16). |
| [Finding](#finding) | [Prime average](../../claims/Yin_C_G0933_v57.md#prime-average) | Threshold split, common interval, uniform errors, real inner products and the exponent of \(\omega\). |
| [Finding](#finding) | [Simultaneous contours](../../claims/Yin_C_G0933_v57.md#selection) | Arc bound, direction of (18), infimum, common subsequence, first variation, (19)–(20) and positive weights. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0933_v57.md#rounding) | Diagonal and cross terms of (21)–(22), size of \(I\), all \(k\ge d\) and unbounded radii. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v57.md#limits) | Discarded factors, numerical feasibility, growing levels and absence of a witness. |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_G0933_v57.md#inputs) | Logical uses, method comparisons, external evidence, attribution and earlier review limits. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction, degree range and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain and both alternatives, without a completion review. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on all free reciprocal coefficients, including the middle one. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected rank convention only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment through degree, strict decrease, all factors, reciprocity and degree preservation in (9). |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of that reduction and R1890 only. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Full embedding fibers and positive measure in (17)–(19). |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | First digit and one more digit after each powering, with repeated residues. |
| [Finding](#finding) | [C911 v1 power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) for the complete monic power polynomial, including the input \(Q_j\) at odd primes. |
| [Finding](#finding) | [Power congruence decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the coefficient argument and R1126. |
| [Finding](#finding) | [C911 v7 telescoping](../../claims/Yin_C_G0911_v7.md#difference) | Coefficient divisibility between nonconsecutive dyadic powers. |
| [Finding](#finding) | [C147 v121 domain](../../claims/Yin_C_G0147_v121.md#tower) | Full dyadic orbits and the unlogged resultant convention. |
| [Finding](#finding) | [C147 v121 pair divisibility](../../claims/Yin_C_G0147_v121.md#square) | Norm argument preceding (2), with the logarithm divided by \(d\) in v57. |
| [Finding](#finding) | [Dyadic decision](../../claims/Yin_C_G0147_v121.md#decision-dyadic-tower-discriminant) | Selection of the pair estimate only. |
| [Finding](#finding) | [C209 v1 part A](../../claims/Yin_C_G0209_v1.md#statement) | Squarefree monic integer polynomial with nonzero constant term and width \(b\). |
| [Finding](#finding) | [C209 v1 kernel](../../claims/Yin_C_G0209_v1.md#argument) | Saturated shifts and dual Gram identity (1). |
| [Finding](#finding) | [C209 v1 finite bound](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Evaluation determinant and Hadamard bound (2) only. |
| [Finding](#finding) | [Gram decision](../../claims/Yin_C_G0209_v1.md#decision-complete-retained-proof-adoption) | Selected finite support and self-review, excluding native tests and asymptotic results. |
| [Finding](#finding) | [C926 v5 conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Centered mass, dual in the span and exponent \(-\pi\lVert v\rVert^2/R^2\). |
| [Finding](#finding) | [C926 v5 periodization](../../claims/Yin_C_G0926_v5.md#duality) | Unfolding, convergence and the zero dual term in any rank. |
| [Finding](#finding) | [Gaussian decision](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Selection of the conventions and Fourier argument only. |
| [Finding](#finding) | [C589 v1 transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | The one-dimensional Gaussian integral used in the proof of (6). |
| [Finding](#finding) | [C914 v26 Fourier coefficients](../../claims/Yin_C_G0914_v26.md#uniform) | Unfolding over a cell and absolute convergence only. |
| [Finding](#finding) | [C147 v224 zero shift](../../claims/Yin_C_G0147_v224.md#periodization) | Rescaling and source comparison only, independent of the earlier equality example. |
| [Finding](#finding) | [Periodization decision](../../claims/Yin_C_G0147_v224.md#decision-full-grid-height-and-quotient-volume) | Selected v224 argument for the attribution only. |
| [Finding](#finding) | [C933 v45 setting](../../claims/Yin_C_G0933_v45.md#statement) | Field generated by the marked unit, total measure, exponent regime and full observation. |
| [Finding](#finding) | [C933 v45 weights](../../claims/Yin_C_G0933_v45.md#weights) | Absolute norms, distinct prime ideals and excess beyond the first order. |
| [Finding](#finding) | [C933 v45 lattice row](../../claims/Yin_C_G0933_v45.md#lattices) | Only the \(O\)-row and rational modulus in the v52 application. |
| [Finding](#finding) | [C933 v45 ideal arithmetic](../../claims/Yin_C_G0933_v45.md#proof) | Generated ideal, extension, normalized radical and both members of a complex pair. |
| [Finding](#finding) | [C933 v45 field cost](../../claims/Yin_C_G0933_v45.md#field) | Triple form (4), one-generator estimate (5) and scale for v52, without (6) in the quotient limit. |
| [Finding](#finding) | [C933 v45 moving difference](../../claims/Yin_C_G0933_v45.md#difference) | Finite comparison preceding (8), with the untruncated mean checked separately and no use of (9). |
| [Finding](#finding) | [C933 v45 covolume](../../claims/Yin_C_G0933_v45.md#index) | Additive index and real embedding normalization for the maximal order. |
| [Finding](#finding) | [Field and difference decision](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Adoption of the finite inputs and R1978. |
| [Finding](#finding) | [C933 v50 field minima](../../claims/Yin_C_G0933_v50.md#dual) | Embedding norm, independence over \(K\) and bilinear pairing. |
| [Finding](#finding) | [C933 v50 volume estimate](../../claims/Yin_C_G0933_v50.md#volumes) | Full-dimensional case of (6), both directions and the uniform error. |
| [Finding](#finding) | [C933 v50 pairing](../../claims/Yin_C_G0933_v50.md#pairing) | Complementary minimum argument (7) with the actual maps in v51. |
| [Finding](#finding) | [C933 v50 minor argument](../../claims/Yin_C_G0933_v50.md#minors) | Unit scaling and nonzero sum restriction in (11)–(13) as used by v51. |
| [Finding](#finding) | [Volume decision](../../claims/Yin_C_G0933_v50.md#decision-four-entries-and-complementary-spaces) | Selection of the preceding interfaces only. |
| [Finding](#finding) | [C933 v51 local norms](../../claims/Yin_C_G0933_v51.md#statement) | Field cost, dual infimum and finiteness at a gap. |
| [Finding](#finding) | [C933 v51 determinant](../../claims/Yin_C_G0933_v51.md#joint) | Chart field, spanning and fixed logarithmic basis in (3)–(4). |
| [Finding](#finding) | [C933 v51 differentials](../../claims/Yin_C_G0933_v51.md#proof) | Evaluations, height bounds, chart change and contraction span. |
| [Finding](#finding) | [C933 v51 chart choices](../../claims/Yin_C_G0933_v51.md#charts) | Finite specialization and arbitrary local presentations in (5)–(6). |
| [Finding](#finding) | [C933 v51 local comparison](../../claims/Yin_C_G0933_v51.md#local) | Pivot cancellation and one prime charge in (7)–(9). |
| [Finding](#finding) | [C933 v51 finite set](../../claims/Yin_C_G0933_v51.md#sum) | Product formula and the zero and positive differential dimensions. |
| [Finding](#finding) | [C933 v51 unit corollary](../../claims/Yin_C_G0933_v51.md#units) | The gap assumption and exact rows for fixed length used in v52. |
| [Finding](#finding) | [C933 v51 proof for units](../../claims/Yin_C_G0933_v51.md#unit-proof) | Complementary estimates (11), weighted tolerances and the minor contradiction. |
| [Finding](#finding) | [Unit decision](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Selection of (J), the corollary and R1990. |
| [Finding](#finding) | [C933 v52 hypotheses](../../claims/Yin_C_G0933_v52.md#statement) | Two positions, growing full exponent, small radical and the maximal order. |
| [Finding](#finding) | [C933 v52 levels](../../claims/Yin_C_G0933_v52.md#costs) | Cost inversion with sole adjacent cost \(H\). |
| [Finding](#finding) | [C933 v52 equation (3)](../../claims/Yin_C_G0933_v52.md#nonzero) | Uniform exclusion of a nonzero value below \(\tau\) by a fixed fraction of \(H\). |
| [Finding](#finding) | [C933 v52 exact relations](../../claims/Yin_C_G0933_v52.md#proof) | Field cost, exact rows and mean bounds for the two positions. |
| [Finding](#finding) | [C933 v52 final level](../../claims/Yin_C_G0933_v52.md#separation) | Application of v51, gap and identification of the last minimum. |
| [Finding](#finding) | [C933 v52 mean exclusion](../../claims/Yin_C_G0933_v52.md#mean) | Complementary annihilation and exactness of all rows in the indicated mean range. |
| [Finding](#finding) | [Mean decision](../../claims/Yin_C_G0933_v52.md#decision-all-fixed-lengths-and-nonzero-values) | Selection of the nonzero-value argument and R1992 for the supply test alone. |
| [Finding](#finding) | [C926 v18 domain](../../claims/Yin_C_G0926_v18.md#statement) | Original one-orbit and two-orbit estimates for comparison. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Positive depth series and normalization for the equal-depth example. |
| [Finding](#finding) | [C926 v18 depth method](../../claims/Yin_C_G0926_v18.md#scales) | Common-depth kernel ratio only. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Reflection and the ordered discriminant bound in (4) as methods. |
| [Finding](#finding) | [C926 v18 rotations](../../claims/Yin_C_G0926_v18.md#rotations) | Factorization by roots of unity and the nonvanishing requirement. |
| [Finding](#finding) | [C926 v18 averaging](../../claims/Yin_C_G0926_v18.md#primes) | Odd parts, integral floor, common interval and real-part method. |
| [Finding](#finding) | [Energy decision](../../claims/Yin_C_G0926_v18.md#decision-smoothed-energy) | Earlier two domains only, without transferring their review to the mixture estimate. |
| [Finding](#finding) | [C219 v9 interval](../../claims/Yin_C_G0219_v9.md#selection) | First paragraph only, elementary count for sufficiently large real lower endpoints. |
| [Finding](#finding) | [Prime decision](../../claims/Yin_C_G0219_v9.md#decision-ramified-complementary-products) | Selection of the interval calculation and R1457 only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithms, primitive minimum, multiplicities, field extension and \(m=d h\). |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 for the monic irreducible record. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the article check and the inapplicable constant endpoint. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders and absolute prime norms only. |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for all primes above two, including ramification. |
| [Finding](#finding) | [Sut21c p. 4](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 on principal norms and multiplication. |
| [Finding](#finding) | [Sut21c p. 5](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 for prime and extended ideals. |
| [Finding](#finding) | [Sut21c p. 7](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for the additive index. |
| [Finding](#finding) | [Sut21c p. 8](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the positive absolute norm. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, complex determinant bound applied to the transpose. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3 and the inscribed cube in the volume and first minimum arguments. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 in the general field estimate for v52, with \(d\ge2\). |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between specification and solution. |
| [Finding](#finding) | [Ope26u unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Rolling unit at the digest in R1990 and R1992, limited to the following uses. |
| [Finding](#finding) | [Relative Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | Zero sum of three nonzero entries, no exception, identity extension and field-uniform constant. |
| [Finding](#finding) | [Projective convention](../literature/Ope26u/Yin_U001.md#normalization) | One degree division, complex multiplicities, finite minimum and unequal orders. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded checks on the final theorem and limits on external proof coverage. |
| [Finding](#finding) | [Relative Jacobian input](../literature/Ope26u/Yin_U001.md#jacobian) | Separate statement (J) in the proof of v51, including every place assignment. |
| [Finding](#finding) | [Jacobian specialization](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Constant rate, absolute heights and one weighted finite step. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Retained primary statement and direct use, without a separate challenge comparison. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered sign, boundary zeros and electronic display qualification. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Circle mean for linear factors, including a central or boundary zero. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | Exclusion of the inaccurate height identification on p. 1. |
| [Finding](#finding) | [Mat96 derivatives](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Divided derivatives on pp. 416–417 as attribution. |
| [Finding](#finding) | [Mat96 arithmetic](../literature/Mat96/Yin_U001.md#nonvanishing-and-simultaneous-arithmetic-divisibility) | Full-list Frobenius and resultant divisibility for a degree-preserving prime. |
| [Finding](#finding) | [Mat96 domain](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Exclusion of the torsion-inclusive statement. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Qualitative interval attribution in R1642 via Theorem 4 at modulus one, with the count proved in C219. |
| [Finding](#finding) | [LLBS13 edition](../literature/LLBS13/readme.md#edition) | Identification of the retained arXiv v3 preprint. |
| [Finding](#finding) | [LLBS13 p. 5](../../literature/pdf/LLBS13--arxiv-v3.pdf#page=5) | Equation (11) and Proposition 2, step (b), at zero shift after scaling the lattice by \(1/R\) and taking variance \(1/(2\pi)\). |
| [Finding](#finding) | [Amo04](../../literature/pdf/Amo04.pdf#page=13) | Sections 4.1.1–4.1.2 on pp. 13–15, multiplicity and prime extrapolation for comparison only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of v35 (9) at the matching prefix. |
| [Finding](#finding) | [R1890 record passage](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, unit and reciprocal reductions and norm descent only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 norm calculation, checked directly here. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the C910 observation space and rank convention. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent check of universal coefficient contraction. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of C911 v1 (3) and degree-\(d\) divisibility. |
| [Finding](#finding) | [R1141](Yin_R_G1141_v1.md#finding) | Independent telescoping check in C911 v7. |
| [Finding](#finding) | [R1374](Yin_R_G1374_v1.md#finding) | Independent check of the pairwise power of two in C147 v121. |
| [Finding](#finding) | [R502](Yin_R_G0502_v1.md#orbit-gram-current-finding) | Self-review of C209 part A, independently checked here through (2). |
| [Finding](#finding) | [R1584](Yin_R_G1584_v1.md#finding) | Independent Gaussian argument on its earlier candidate, compared only at the Fourier identity. |
| [Finding](#finding) | [R1804](Yin_R_G1804_v1.md#finding) | Earlier v5 digest qualification and scoped centered Gaussian calculation only. |
| [Finding](#finding) | [R1984](Yin_R_G1984_v1.md#finding) | Independent v224 scaling and periodization check only. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent check of the v45 ideal arithmetic, field determinant and moving difference with truncated mean. |
| [Finding](#finding) | [R1987](Yin_R_G1987_v1.md#finding) | Independent v50 evidence for the volume, pairing and minor arguments. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent v51 determinant, direct (J) interface, gap and unit corollary at the matching prefix. |
| [Finding](#finding) | [R1992](Yin_R_G1992_v1.md#finding) | Independent v52 mean exclusion and underlying v51 and source coverage at the matching prefix. |
| [Finding](#finding) | [R1642](Yin_R_G1642_v1.md#finding) | Independent earlier one-orbit and two-orbit arguments and prime-count attribution, used only for comparison. |
| [Finding](#finding) | [R1644](Yin_R_G1644_v1.md#finding) | Historical 8,792-byte boundary for the earlier v18 candidate only. |
| [Finding](#finding) | [R1851](Yin_R_G1851_v1.md#finding) | Earlier v18 digest qualification and limited distance comparison only. |
| [Finding](#finding) | [R1457](Yin_R_G1457_v1.md#finding) | Independent coverage of the elementary prime count at C219 v9. |
