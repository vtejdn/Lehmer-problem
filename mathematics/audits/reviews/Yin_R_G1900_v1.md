---
author: Yin
---

# Independent review of the nontorsion degree bound in C345 v950

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-15T15:05 UTC I found the [full statement of v950](../../claims/Yin_C_G0345_v950.md#statement) supported under the shrinking integer hypotheses of v948, including \(p=o(d)\).
The introductory description of the entire excess means the excess to first order on each fixed arc, as in (1).
There is no assertion of exact cancellation at finite degree.
The two lower limits in (2), the classification in (3) and all three assertions in (4) hold at the stated scopes.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the Task and allocation context, the fixed path and digest, the requested checks and notice of a separate review of v949.
Before inspecting v950 I verified its 11,426-byte working file against SHA-256 `DCEAEFF0FB6040DBC11498C8C10F21658A09F9441DB1CE0BA9438ACADC850A13`.
This finding covers that revision before any assessment append.
I read the applicable rules and Task materials, then the candidate, the needed mathematical arguments and source evidence.
I formed my first findings before consulting the earlier assessment decisions or project review conclusions.
I then compared the corresponding findings, bindings and source qualifications, including R1899 when it became available.
The mathematical texts preceding the decisions in v938, v940, v941, v944, v948 and v949 match the reviewed digests in R1881, R1883, R1885, R1889, R1895 and R1899 respectively.
In particular I checked the unperturbed result used from v949 directly on its 21,575-byte input with SHA-256 `F7533C07A39C876BB1919F4967BB66C8D8C4763B339376FCFDFFA7F9F64700D9`.
There was no local mathematics erratum file.

### The integer input and the local estimate

The same \(B,H\) enter both the crossing test and the resultant.
In v938 the strict disk comparison for \(A\) and the winding count for \(H\) give \(2d\) distinct interior roots of \(R\) and at least \(3d-2\) of \(RU\).
The negative values of \(H(\pm r)\), the positive constant term of \(RU\) and monicity locate the two other roots in \((0,a)\) and \((b,\infty)\).
Degree forces simplicity and disjointness, and monic division gives the integral \(U\) with \(U(0)=1\).
The radial error \(2/(3d-2)\) sends both exterior roots to their respective endpoints.
In v938 the discriminant bound gives nonnegative energy for each subsequential limit.
The potential identity and the unit product give the same energy for its difference from the proposed law.
The negative sum of squared cosine moments forces this difference to vanish.
The two reciprocal branches have equal weights, giving density \(\alpha'/\pi\) without atoms.
In particular this law applies to the fixed interval with endpoint \(b\).

I checked the interfaces of the local argument in v948.
The first crossing gives \(\operatorname{sgn}\lambda_u=\operatorname{sgn}R(u)\) at interior nodes.
The partial fractions of \(V/U\) in v944 include both exterior roots, and evaluation at \(s=r/z\) gives the coefficients \(r^j b_j\) through \(j=d-1\).
In v941 the left mismatch is \(\ell=p-1\), including \(-1\), so its limiting ratio is zero.
The bound at the two ends of the word gives \(\liminf h/d>15/16\) by strict decrease of \(\Phi\) above \(2/3\) and \(16(32/15)^{15}>(1+r)^{16}\).
Thus \(p+2k<h\) eventually.
In \(D_kD_j\) the difference term at \(j=k\) is \(2D_0\), contributing \(-2b_0\) to \(m_k/r^k\) even for \(p=0\).
For \(0<j<k\) the corresponding contribution to \(m_j/r^j\) is \(-2^{k-j}b_{k-j}\).
For \(j>k\) it is \(-b_{j-k}\).
Together with \((1+2^k)b_j-2^k b_{j+k}\) these terms give the bounded integers \(m_j/r^j\) for \(1\le j\le p+k\).
The constant \(m_0=(1+2^k)b_0-2^k b_k\) is odd.

In the residue estimate of v948 the truncated potential controls the upper error uniformly, and the discriminant and unit product give the opposite bound off \(o(d)\) nodes.
The disk estimate and the coefficient estimate on the same reflected correction give the two bases \(2\sqrt{x}\) and \(1+r\) before division by the derivative, up to subexponential factors away from the exceptional set.
The latter estimate is uniform through \(j=d\), also for \(h/d\to1\).
Dividing by the derivative and taking the smaller bound yields \(W\) in v948 (6).
In (8) the truncation subtracts \(I\) from \(1/(1+r)\), so the count from (9) gains \(I\).
The localization degree plus \(\deg Q\) is at most \((15/16-\xi/2)d+o(d)<h-k\).
The four exterior constraints and \(o(d)\) exceptional constraints cost \(o(d)\) dimensions.
Each matching interior node costs at most two, one for each angle.
The comparison of the linear and quadratic costs in \(\delta\) is made at fixed \(\xi,n,\sigma\) in v948 before the degree limit.
This verifies the use of \(M_d/N_d\) with lower bound \(\beta/(2\lambda_*)\) in the stated iterated limit.

### The two frequencies on torsion nodes

The inverse angle in v949 is \(\Theta(t)=t+\arcsin(\sin t/\sqrt2)\), with \(t=\alpha(\theta)\).
Its derivative is positive and its third derivative vanishes only at the midpoint.
For the quadratic in \(X\) the discriminant is \(((y+1)/y)^2(y^2+6y+1)\).
Every power pullback of the fixed quadratic cover has a radicand with simple nonzero roots, so it remains geometrically irreducible.
Zan10 therefore excludes squares in the cyclotomic closure outside a fixed finite set of torsion parameters.
For every sufficiently large order \(q\), adjoining \(X\) to the real trace field has degree two and \(X\) recovers the trace.
The degree over the rationals is \(\varphi(q)\).
The two reciprocal branches supply all reduced residues once by rational divisibility and simplicity.
Order one is excluded and order two contributes at most one node.

Orders below \(d^{9/20}\) cost \(O(d^{9/10})\) nodes.
The remaining weights \(\varphi(q)/d\) sum to at most one.
For any fixed nonzero character \((h,k)\) in v949, \(T=|2hd+kn_d|\) is asymptotic to \(2|h|d\) when \(h\ne0\) and equals \(|k|n_d\) otherwise.
The latter may diverge arbitrarily slowly.
Up to \(d^{1/10}\) the interval discrepancy and integration by parts cost \(O((1+T)d^{-9/20+o(1)}+T^{-1})\).
Above that threshold the discarded divisors cost \(d^{-1/20+o(1)}\).
For a retained grid of size \(M\ge d^{2/5}\), the shift length \(H\asymp MT^{-1/3}\) tends to infinity.
Off a fixed neighborhood of the midpoint the second derivative of the shift difference has constant sign and magnitude comparable to \(jT/M^3\) on the overlap.
The increment spacings suffice even for short overlaps.
Averaging the second derivative estimates gives a normalized square \(O(T^{1/3}/M+T^{-1/3})\).
The resulting saving survives the \(d^{o(1)}\) divisor cost.
The estimates are uniform over represented large orders for each fixed character and each retained compact interval.
Deleting endpoint and midpoint neighborhoods and then shrinking them costs vanishing mass by the zero character.
Product Fejér approximation gives the joint limit and projection gives the single moving coordinate.
This checks precisely the unperturbed use of v949, including \(\tau=0\).

### Varying initial defects and weak convergence

Fix an arbitrary subsequence with \(\#\mathcal T_d/d\to\tau\).
The cosine degree equals the actual polynomial degree \(n\), since each \(D_j\) has degree \(j\).
Bounded degrees give a finite set of possible nonzero polynomials by the coefficient bounds, including the constant case.
If the degrees are unbounded we may extract \(n\to\infty\), with \(n\le p+k=o(d)\).
Writing \(a_i=m_i/r^i\), the reversed coefficient at \(j\) is \(r^{-j}a_{n-j}\).
Its possible values form a finite set for each fixed \(j\), and \(|a_n|\ge1\).
After diagonal extraction the tails beyond \(J\) on \(|z|\le s<r\) are bounded by \(C_k(s/r)^{J+1}/(1-s/r)\).
This gives uniform convergence on the unit circle to a holomorphic limit with nonzero constant term.
The circle lies strictly inside the disk of convergence, so it contains only finitely many zeros.

The bound on \(B\) gives \(2^{-d-1}R(x(\theta))=\cos(2d\theta)+O(r^{-d})\) uniformly.
The reversed polynomials are uniformly bounded on the circle, and taking the real part after multiplication by \(e^{in\theta}\) recovers \(r^{-n}Q(x(\theta))\) with the constant term counted once.
Thus the scaled product at every sampled point differs by \(o(1)\), uniformly, from the value there of the fixed continuous function
\[
  G(\theta,t,v)=\cos t\,\Re(e^{iv}f(e^{-i\theta})).
\]
No derivative bound on the argument of a changing polynomial is required.
For a fixed \(Q\) the corresponding function is \(\cos t\,Q(x(\theta))\) on the projected space.

Except at finitely many angles, each circle factor has finitely many zeros in its own coordinate.
The exceptional angles have zero angular mass, so the product measure gives the zero set mass zero.
For an error strictly below \(\epsilon\), the lower cutoff can be positive only when \(G>\epsilon\), and a positive perturbed value requires \(G>-\epsilon\), where the upper cutoff equals one.
Weak convergence applies to the two fixed continuous cutoffs.
Their difference is supported on \(\{|G|\le2\epsilon\}\), whose limiting mass decreases to zero as \(\epsilon\downarrow0\).
Thus exact zeros in the sample cause no loss at order \(d\).
Translation of \(t\) by \(\pi\) gives half of \(\tau\alpha(\delta)/\pi\) for the positive set, also when the whole limiting measure vanishes.
The normalization throughout is by \(d\).
Every further subsequence admits such an extraction with the same two count limits, independently of the extracted polynomial or function.
This gives (5) along the chosen subsequence and then (1) by compactness.

### The two lower limits

For fixed \(0<\delta<\pi\), \(N_d/d\to\alpha(\delta)/\pi>0\), so division is eventually legitimate.
At this fixed \(\delta\) the normalized nontorsion excess equals \(2M_d/N_d-1+o(1)\).
Taking the degree lower limit first gives the asserted outer lower bound \(\beta/\lambda_*-1=c_*\), since \(\alpha'(0)=(b+1)/(2b)=2-r\).
With \(T=\sqrt{(1-4a^2)/3}\) as in v948, the rational estimates there give
\[
  \arctan T-a\arctan(T/a)
     >0.494-0.172(11/7-0.30+0.30^3/3)>22/84>\pi/12 .
\]
Hence \(c_*>(1/48)/(3/5)=5/144>1/30\).

For every limit point \(\tau\), (5) along its subsequence gives \(N_d^{\rm nt}/N_d\to1-\tau\) at each fixed \(\delta\).
The full degree lower limit of the normalized nontorsion excess is at most the subsequential upper limit, which is at most \(1-\tau\) by the pointwise count bound.
The upper bound is independent of \(\delta\), hence \(c_*\le1-\tau\) after the outer lower limit.
This proves the global degree fraction for all limit points.
The argument gives no uniform relative excess bound for arbitrary arcs shrinking with \(d\).

### Multiplicities, measure and powers

An embedding of \(\mathbb Q(u)\) into \(\mathbb C\) extends over \(Y\) by transporting its minimal polynomial and choosing a root.
The quadratic choices are inverse to one another, including the double solution \(-1\) at \(u=1\).
Torsion is preserved and reflected by injectivity, so the classification is constant on an irreducible factor.
Every monic rational factor \(T\) of \(U\) and its monic complement are integral, whence \(T(0)=\pm1\).
Each \(u\) contributes \(-u\) times the monic quadratic to the resultant.
Division by \(T(0)\) therefore gives a monic integral product with constant term one.
For an entirely interior factor all roots of this product have modulus one, so Kronecker's criterion applies.
Each exterior \(u>0\) has \(u+u^{-1}-4>2\), giving one positive expanding and one positive contracting root.
It follows that precisely the rational irreducible factors of \(U\) containing an exterior root are nontorsion.
Simplicity and the one-to-one angular parametrization give combined degree \(d-\#\mathcal T_d\), including the two outliers.

The resultant counts both quadratic roots per node, even at \(u=1\) or when reciprocal nodes give identical quadratics.
Its torsion part thus has degree \(2\#\mathcal T_d\).
Every noncyclotomic irreducible occurrence in \(F\) contains an expanding root by the same monic integral criterion.
There are exactly two expanding occurrences, even if they coincide.
Consequently the noncyclotomic degree \(2(d-\#\mathcal T_d)\) is split among at most two occurrences, so the largest degree is at least \(d-\#\mathcal T_d\).
Its total logarithmic measure is strictly positive and bounded by \(m(F)\to0\) by additivity and v938 (3)–(4).

For any \(j\ge1\), send one member of a putative collision to an expanding conjugate and extend the embedding over the other.
Equality of the powers forces both images to have the same modulus greater than one.
All such roots of \(F\) are positive real, so the images agree, contradicting injectivity.
In characteristic zero the \(\deg P_d\) conjugates of \(\gamma\) therefore give that many distinct roots of the minimal polynomial of \(\gamma^j\).
Field inclusion gives the reverse degree bound.
This checks every \(j\) for the same factor without assuming squarefreeness of \(F\).

### Source support and scope

I found the source evidence adequate for these uses.
I checked Mil22 in the 2022 Kea Books edition, the fixed MV226 text on Kronecker's criterion, and the indicated Zan10 and Bel17 statements against the local evidence.
The erroneous assertion about powered minimal polynomials in MV226 §6 supplies no premise.
The two source qualifications in R1881 do not affect the local winding count or Laurent reconstruction.
The v940 projection involving fixed exponents of the opposite sign is used only on compact annuli as qualified in R1883.
I accepted established external inputs at statement and applicability depth, with the earlier source checks at their recorded scopes.
This is a mathematical review without a recursive audit of external proofs or proof-assistant verification.

The arithmetic information comes from the actual integral quotient, its discriminant, the reconstruction from the same word and the complete conjugate sets.
The prefix determining \(Q\) alone would not give these data.
No conclusion on the two phases for general nontorsion nodes or on positive limiting \(p/d\) is used.
The exact negation of the v938 supply would require some \(\varepsilon_0>0,D_0\) such that every admissible integer pair at every even \(d\ge20\) with \(d>D_0\) satisfies \(\max(\eta_+,\eta_-)\ge\varepsilon_0\).
Even this would exclude only that construction.
The necessary condition here gives neither the supply nor its negation and leaves both alternatives of G0001 open.
I make no Claim assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v950 statement](../../claims/Yin_C_G0345_v950.md#statement) | All hypotheses, both counts, (1)–(4), factor classification, positive total measure and powers of every conjugate. |
| [Finding](#finding) | [v950 varying defects](../../claims/Yin_C_G0345_v950.md#profile) | Finite coefficients, actual degree, both extractions, geometric tails and finite exceptional set. |
| [Finding](#finding) | [v950 torsion signs](../../claims/Yin_C_G0345_v950.md#balance) | Scaling of both factors, fixed tests, cutoffs, translation, (5), zero limiting mass and return to all subsequences. |
| [Finding](#finding) | [v950 remaining fraction](../../claims/Yin_C_G0345_v950.md#mass) | Eventual denominator, subtraction, constant, order of limits and all limit points. |
| [Finding](#finding) | [v950 rational factors](../../claims/Yin_C_G0345_v950.md#factors) | Embedding extensions, integrality, torsion, exterior roots, multiplicity in both degree counts, measure and every positive power. |
| [Finding](#finding) | [v950 scope](../../claims/Yin_C_G0345_v950.md#scope) | Source uses, conditional sequence, untested phases and limits of the exclusion. |
| [Finding](#finding) | [v948 statement](../../claims/Yin_C_G0345_v948.md#statement) | Same shrinking pair and fixed word, \(p=o(d)\), multiplier in (1), counts, constants and both estimates in (2). |
| [Finding](#finding) | [v948 moments](../../claims/Yin_C_G0345_v948.md#moments) | All residues, endpoint margin, \(m_0\), bounded integral \(m_j/r^j\), degree, (3)–(5) and the case \(p=0\). |
| [Finding](#finding) | [v948 residue bounds](../../claims/Yin_C_G0345_v948.md#weights) | Discriminant, exceptional mass and simultaneous upper rates in (6). |
| [Finding](#finding) | [v948 weight](../../claims/Yin_C_G0345_v948.md#factor) | Positivity, scalar factor, derivative limit, cutoff integral and strict \(I>1/12\). |
| [Finding](#finding) | [v948 phase levels](../../claims/Yin_C_G0345_v948.md#nodes) | Lower density, averaging over the phase, retained values and cardinal interpolation. |
| [Finding](#finding) | [v948 local count](../../claims/Yin_C_G0345_v948.md#localization) | Degree and dimension, killing both exterior pairs, sign test, (12)–(13) and both ordered limits. |
| [Finding](#finding) | [v948 limits](../../claims/Yin_C_G0345_v948.md#scope) | Role of the cutoff and remaining phase and prefix questions. |
| [Finding](#finding) | [v948 decision](../../claims/Yin_C_G0345_v948.md#decision-sign-excess) | Selection of (1)–(2) and R1895 for the fixed proof. |
| [Finding](#finding) | [v949 statement](../../claims/Yin_C_G0345_v949.md#statement) | Degree-normalized (1) on \((0,\delta)\) for any eligible subsequence and unperturbed frequencies, including projection. |
| [Finding](#finding) | [v949 nodes](../../claims/Yin_C_G0345_v949.md#nodes) | Squarefree rational polynomial, angular parametrization and one count at order two. |
| [Finding](#finding) | [v949 application](../../claims/Yin_C_G0345_v949.md#smooth) | Zero perturbations and applicability to the quotient of v938 only. |
| [Finding](#finding) | [v949 scope of the question](../../claims/Yin_C_G0345_v949.md#provenance) | Distinction between the marginal and the two moving phases. |
| [Finding](#finding) | [v949 inverse angle](../../claims/Yin_C_G0345_v949.md#proof) | Branch and derivatives in (3), trace quadratic, reciprocal pairing and small orders. |
| [Finding](#finding) | [v949 complete orders](../../claims/Yin_C_G0345_v949.md#factors) | Geometric irreducibility, fixed exceptional set, nonsquare discriminant, degree and full orbit (5)–(6). |
| [Finding](#finding) | [v949 comparison](../../claims/Yin_C_G0345_v949.md#attribution) | Only the distinction between the exact exceptional list and eventual irreducibility. |
| [Finding](#finding) | [v949 order bounds](../../claims/Yin_C_G0345_v949.md#orders) | Small orders, degree budget, divisor losses and discrepancy (7)–(8). |
| [Finding](#finding) | [v949 characters](../../claims/Yin_C_G0345_v949.md#modes) | Two frequency scales and noncancellation of a fixed nonzero character for \(n_d=o(d)\). |
| [Finding](#finding) | [v949 slow divergence](../../claims/Yin_C_G0345_v949.md#slow) | Variation and integral estimates through \(d^{1/10}\). |
| [Finding](#finding) | [v949 fast divergence](../../claims/Yin_C_G0345_v949.md#large) | Divisor split, overlap curvature, shifts, normalization and uniform errors in (11)–(14). |
| [Finding](#finding) | [v949 weak limit](../../claims/Yin_C_G0345_v949.md#limit) | Angular weights, endpoint and midpoint deletions, product kernel approximation and projection. |
| [Finding](#finding) | [v949 limits](../../claims/Yin_C_G0345_v949.md#scope) | Zero mass, untested complements and the separate integer supply question. |
| [Finding](#finding) | [v949 decision](../../claims/Yin_C_G0345_v949.md#decision-torsion-moving-phases) | Selection of the fixed argument for (1) and R1899 after initial inspection. |
| [Finding](#finding) | [v938 statement](../../claims/Yin_C_G0345_v938.md#statement) | Conditional transfer for the prescribed factor. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Radius, reflected sum, monic-first resultant with multiplicities and logarithmic normalization. |
| [Finding](#finding) | [v938 integer hypotheses](../../claims/Yin_C_G0345_v938.md#inputs) | Common integral pair, (1)–(4), degree, roots, constant term and shrinking parameters. |
| [Finding](#finding) | [v938 limiting assertions](../../claims/Yin_C_G0345_v938.md#limits) | Weak law of all roots, potential inside the disk and fixed intervals in (6) as used by v941. |
| [Finding](#finding) | [v938 transform precedent](../../claims/Yin_C_G0345_v938.md#provenance) | Equal-index substitution and restriction of the disk hypothesis. |
| [Finding](#finding) | [v938 root count](../../claims/Yin_C_G0345_v938.md#proof) | Circle comparison, winding levels, positive outliers, monic division, simplicity and disjointness. |
| [Finding](#finding) | [v938 radial error](../../claims/Yin_C_G0345_v938.md#radial) | Both signs and both parameter orders in (2), allowing simultaneous zeros. |
| [Finding](#finding) | [v938 measure](../../claims/Yin_C_G0345_v938.md#measure) | Quadratic products, repeated factors, exterior costs and convergence of \(m(F)\). |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | Reflected Laurent correction (7), degrees and the common \(U,V,H\). |
| [Finding](#finding) | [v938 crossing signs](../../claims/Yin_C_G0345_v938.md#crossings) | Both necessary tests in (9) and the orientation of the first at interior quotient roots. |
| [Finding](#finding) | [v938 limiting law](../../claims/Yin_C_G0345_v938.md#law) | Equal branch weights, potential (10), discriminant truncation, uniqueness and compact uniformity of (5). |
| [Finding](#finding) | [v938 angular law](../../claims/Yin_C_G0345_v938.md#oscillation) | Trace relation, density and absence of atoms, exact formula for \(R\) and interior zero count for \(V\). |
| [Finding](#finding) | [v938 existence](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous quantifiers and the scope of the exact negation. |
| [Finding](#finding) | [v938 decision](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Selection of the transfer, root law and R1881 with its source limits. |
| [Finding](#finding) | [v940 setup](../../claims/Yin_C_G0345_v940.md#statement) | Circle, shrinking input and rate function. |
| [Finding](#finding) | [v940 two ends](../../claims/Yin_C_G0345_v940.md#ends) | Gap indices and subsequential inequality (2) for the given central period. |
| [Finding](#finding) | [v940 disk estimates](../../claims/Yin_C_G0345_v940.md#bounds) | Reflection, fixed outer radii, uniform upper bounds (6) and decay near the negative endpoint. |
| [Finding](#finding) | [v940 rate estimates](../../claims/Yin_C_G0345_v940.md#rates) | Propagation, stationary radius and projection bounds on the regions used. |
| [Finding](#finding) | [v940 Laurent split](../../claims/Yin_C_G0345_v940.md#split) | Finite correction and nonzero limiting series for the endpoint rates. |
| [Finding](#finding) | [v940 minima](../../claims/Yin_C_G0345_v940.md#comparison) | Boundary minimum at \(\lambda=0\), case \(\nu=1\) and interpolation of the correction. |
| [Finding](#finding) | [v940 upper rate](../../claims/Yin_C_G0345_v940.md#large-end) | Contradiction below the upper stationary radius when the upper rate is greater. |
| [Finding](#finding) | [v940 endpoint conclusion](../../claims/Yin_C_G0345_v940.md#small-end) | Final passage to (2), with the left ratio already zero here. |
| [Finding](#finding) | [v940 decision](../../claims/Yin_C_G0345_v940.md#decision-two-end-rates) | Selection of the disk and endpoint estimates and the restriction in R1883. |
| [Finding](#finding) | [v941 notation](../../claims/Yin_C_G0345_v941.md#statement) | Integer input and meaning of a shrinking sequence. |
| [Finding](#finding) | [v941 endpoint assertion](../../claims/Yin_C_G0345_v941.md#endpoints) | Zero extension, \(\ell=p-1\), \(h=d\) allowed, bound (3) and \(\lambda=0\). |
| [Finding](#finding) | [v941 gap](../../claims/Yin_C_G0345_v941.md#proof) | Indices shifted by the fixed period and inequality (5). |
| [Finding](#finding) | [v941 coefficient bound](../../claims/Yin_C_G0345_v941.md#coefficients) | Periodic contribution and both tails of (7) uniformly through \(j=d\). |
| [Finding](#finding) | [v941 separation](../../claims/Yin_C_G0345_v941.md#separation) | Compact evaluation (8) and interpolation at separated nodes for active frequencies. |
| [Finding](#finding) | [v941 orders](../../claims/Yin_C_G0345_v941.md#orders) | Conjugacy of primitive characters, balance and monotonicity of the order test. |
| [Finding](#finding) | [v941 period table](../../claims/Yin_C_G0345_v941.md#classification) | Only the restriction when the left ratio is zero. |
| [Finding](#finding) | [v941 coordinate test](../../claims/Yin_C_G0345_v941.md#coordinates) | Exclusion of simultaneous independent variation modulo three and four in the additive decomposition at left ratio zero. |
| [Finding](#finding) | [v941 thresholds](../../claims/Yin_C_G0345_v941.md#thresholds) | Fourth and fifth order cutoffs at left ratio zero. |
| [Finding](#finding) | [v941 decision](../../claims/Yin_C_G0345_v941.md#decision-fourteen-periods) | Selection of (3) and the uniform coefficient argument with R1885. |
| [Finding](#finding) | [v944 normalization](../../claims/Yin_C_G0345_v944.md#statement) | Same Laurent correction, scale and simple roots. |
| [Finding](#finding) | [v944 residues](../../claims/Yin_C_G0345_v944.md#forms) | Definition including both outliers. |
| [Finding](#finding) | [v944 moment recovery](../../claims/Yin_C_G0345_v944.md#proof) | Partial fractions, reflected sign, constant and coefficients through \(d-1\) in (8)–(9). |
| [Finding](#finding) | [v944 decision](../../claims/Yin_C_G0345_v944.md#decision-orientation-and-residues) | Selection of the original moment proof and R1889. |
| [Finding](#finding) | [C0147 v7 sampling](../../claims/Yin_C_G0147_v7.md#sampling) | Primitive inclusion-exclusion and subpower divisor bounds. |
| [Finding](#finding) | [C0147 v11 sampling](../../claims/Yin_C_G0147_v11.md#sampling) | Product Fejér approximation and normalization only. |
| [Finding](#finding) | [C0917 v157 differences](../../claims/Yin_C_G0917_v157.md#differences) | Zero extension and the single finite shift inequality (4). |
| [Finding](#finding) | [C0917 v134 cancellation](../../claims/Yin_C_G0917_v134.md#cancellation) | One curvature range, increment spacing and variation for a fixed comparison ratio. |
| [Finding](#finding) | [C0910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Integral seed and degree hypotheses for the rank comparison only. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank, with no transfer of the perturbation theorem. |
| [Finding](#finding) | [R1895](Yin_R_G1895_v1.md#finding) | The fixed local sign bound, both outliers in the moments, cutoff gain, multiplier and order of limits. |
| [Finding](#finding) | [R1899](Yin_R_G1899_v1.md#finding) | Independent coverage of the same (1), including slow divergence, complete orders and single phase. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Root count, measure, reconstruction, angular law and qualifications on the earlier transform sources. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | Growth and endpoint estimates, with the compact-annulus qualification. |
| [Finding](#finding) | [R1885](Yin_R_G1885_v1.md#finding) | Uniform coefficient estimates, separated values and period restriction at zero left ratio. |
| [Finding](#finding) | [R1889](Yin_R_G1889_v1.md#finding) | Reflected expansion, residue normalization and sign at interior crossings. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Primitive divisor expansion only. |
| [Finding](#finding) | [R1263](Yin_R_G1263_v1.md#finding) | Subpower divisor growth and product Fejér normalization. |
| [Finding](#finding) | [R1730](Yin_R_G1730_v1.md#finding) | Increment spacings and variation on one curvature interval. |
| [Finding](#finding) | [R1748](Yin_R_G1748_v1.md#finding) | Finite shifts and fixed-ratio second derivative estimate only. |
| [Finding](#finding) | [R1519](Yin_R_G1519_v1.md#finding) | Tao08b, Lemma 1, (3) and proof, for consecutive shifts only. |
| [Finding](#finding) | [R1502](Yin_R_G1502_v1.md#finding) | GK91, Theorem 2.2, p. 8, for the fixed-ratio estimate only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the deficient observation rank comparison only. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books 2022 and the ten-page offset. |
| [Finding](#finding) | [Mil22 monic factors](../../literature/pdf/Mil22.pdf#page=18) | Proposition 1.14, printed p. 8, for monic rational factors and complements of monic integer polynomials. |
| [Finding](#finding) | [Mil22 embeddings](../../literature/pdf/Mil22.pdf#page=39) | Proposition 2.1(b), printed p. 29, simple algebraic extensions after transport of the base embedding. |
| [Finding](#finding) | [Mil22 products](../../literature/pdf/Mil22.pdf#page=82) | Propositions 4.35(b) and 4.36, printed pp. 72–73, monic resultants and discriminants. |
| [Finding](#finding) | [MV226 edition](../literature/MV226/readme.md#edition-1-0-25cfec7) | Version 1.0 at the fixed 25cfec7 revision. |
| [Finding](#finding) | [Kronecker criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 for monic integral polynomials with nonzero constant term and roots in the closed disk. |
| [Finding](#finding) | [Powered polynomials](../literature/MV226/Yin_U001.md#mv226-resultant-error) | Scope of the separate §6 error concerning multiplicity. |
| [Finding](#finding) | [MV226 limits](../literature/MV226/Yin_U001.md#mv226-project-use-boundary) | Only the elementary criterion is used. |
| [Finding](#finding) | [MV226 original](../../literature/pdf/MV226/25cfec788c330430968048a3f95a88e2d952f440/README.md) | Sections 2(g) and 3, lines 75–100, squaring multisets, repetition and the classification. |
| [Finding](#finding) | [Zan10 edition](../literature/Zan10/readme.md#arxiv) | January 2010 preprint and pagination. |
| [Finding](#finding) | [Zan10 pullbacks](../../literature/pdf/Zan10--arxiv-v1.pdf#page=2) | Geometric irreducibility condition (PB) for every positive power. |
| [Finding](#finding) | [Zan10 Theorem 2.1](../../literature/pdf/Zan10--arxiv-v1.pdf#page=6) | Full degree over the cyclotomic closure outside finitely many proper torsion cosets. |
| [Finding](#finding) | [Bel17](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Notes of 12 April 2017, pp. 6–7, irreducibility and degree following Theorem 7. |
| [Finding](#finding) | [Sha23 uniqueness](../../literature/pdf/Sha23.pdf#page=69) | Theorem 7.16, May 2023 notes, on a connected open disk with an interior accumulation point. |
| [Finding](#finding) | [Sha23 isolated zeros](../../literature/pdf/Sha23.pdf#page=71) | Lemma 7.20 for a nonzero analytic function on the disk of radius greater than one. |
| [Finding](#finding) | [Keh25 convergence](../../literature/pdf/Keh25.pdf#page=38) | May 2025 notes, Theorem 3.51 for bounded cutoffs under the finite limiting measure. |
| [Finding](#finding) | [Keh25 product measure](../../literature/pdf/Keh25.pdf#page=39) | Remark 3.54 for finite products, using the first iterated equality for the zero-set indicator and excluding the final outer differential with its incorrect subscript. |
| [Finding](#finding) | [Zan10 U001](../literature/Zan10/Yin_U001.md#zan10-u001) | Theorem 2.1 for a fixed degree-two cover in dimension one. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Minimal polynomials and full primitive orbits over the rationals. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison counting all roots of the perturbed monomial. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable logarithmic circle means, allowing zeros on the circle. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with possible boundary zeros in the paired product. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak subsequences of probabilities on a compact positive interval. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure with multiplicity and leading coefficient, including the circle formula for the multiplier. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) | Shifted finite geometric sum for the Fejér kernel only. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factorization, degree and root selection in the strictly positive case. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Finite Blaschke logarithmic derivative, including repeated zeros. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF §3.3(i) for distinct nodes in the separation argument. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Edition and key identification of the cited works, including Mil22, MV226, Zan10, Bel17, Sha23 and Keh25. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active objective and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction, total normalization and completion alternatives only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic data and the prescribed-factor direction only. |
| [Finding](#finding) | [S19](../../strategies/Yin_S_G0019.md#prescribed-factor) | Simultaneous integer feasibility for the actual quotient and both crossings, as context. |
