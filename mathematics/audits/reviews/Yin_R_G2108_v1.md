---
author: Yin
---

# Independent review of the multiplicity criterion for rational powers and torsion twists

## Finding

At 2026-12-26T02:23 UTC I found the three properties in [C147 v284](../../claims/Yin_C_G0147_v284.md#statement) equivalent for the specified comparison.
I also found the uniform vanishing consequence, the bound for the weaker comparison, (11)–(12), the bounded abelian intersection corollary and the Salem example supported.
There is one local wording problem at the start of the necessity argument, identified below.
I found no gap in the deductions or unresolved mathematical input at these scopes.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working candidate through its scope section at SHA-256 `F6EBCA6D0B21ABCA27513055332CD3A4FBDC8C9A6DC9268975A5E198839245E7`.
I received the fixed assignment and objective without proposer discussion or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs before consulting prior decisions, source inspections and review findings.
I then compared the selected decisions, earlier findings and bindings with the precise interfaces used here.
This finding covers the intermediate argument only and makes no adoption or Task decision.

### Inputs, orbits and reduction

The measure is the sum of positive logarithms over all embeddings, so the orbit mean for a point at exponent \(x\) is \(x\mu/d\).
Positivity determines \(x\), and two different bases would have torsion quotient, contradicting preservation of the degree of every positive power.
The map to the base is equivariant, so each orbit contributes the same multiset of weights over each conjugate.
At a strict decrease to a minimum below \(\log 2\), the integer endpoint bounds and factorization give an irreducible unit polynomial after choice of sign.
Bounded degree and bounded measure give only finitely many such polynomials, so failure of the gap supplies shrinking records of unbounded degree.
A degree drop to \(F=\mathbb Q(\alpha^n)\) would give a lower-degree unit \(\mathrm N_{K/F}\alpha\) of positive total measure at most \(\mu\), since the moduli coincide over each embedding of \(F\).
Divisibility \(\alpha=\eta y^k\) in \(K\) with torsion \(\eta\) and \(k>1\) gives \(\mu=k[K:\mathbb Q(y)]m(y)\), contradicting minimality even at the same degree.

In C345 v336, raising the power equation to the order of the twist puts the base field in the point field.
The relative norm identity modulo torsion and a unit lattice coordinate taking the primitive class to one force \(b\mid[\mathbb Q(\beta):\mathbb Q(\alpha_i)]\).
For (1) this gives \(r=lj\) and total measure \(uj\mu\) by the orbit mean.
For an internal twist the binomial also gives the reverse degree bound, as needed for the full inverse images.
Over \(K\mathbb Q^{\rm ab}\) the binomial group acts by the \(s\)-th roots of unity and the degree comparison gives the exact substitution by \(X^s\).
For \(h=l/s\), removing the twist and using \((u,h)=1\) gives an \(h\)-th root of \(\alpha\) there.
Commutation of the relative automorphisms and the same primitive coordinate force their exponents on the \(h\)-th roots of unity to be one modulo \(h\).
This verifies the hypotheses and the denominator restriction used in both applications of the descent.

Removing the \(p\)-primary part is unique because \(l\) is prime to \(p\).
The remaining torsion has a unique \(p^{v_+}\)-th root of prime-to-\(p\) order.
The compatible equations for \(z\) have coprime exponents, so Bézout gives existence, uniqueness and equivariance.
This applies also when \(v<0\), by first raising the point to \(p^{-v}\).
A chosen representative then differs from the point by \(p\)-power torsion.
Transitivity gives equal weight sums over all cores in a fixed orbit, and division by a fixed representative is injective within each fiber.

In the expansion at the prime-to-\(p\) lift, a depth \(0<s<1/m\) gives the term of index \(m\) valuation \(ms<1\).
Every earlier coefficient is divisible by \(p\) in the unramified ring and all later terms have strictly greater valuation.
Such a unique minimum is impossible at a root.
Forward powering gives the minimum of multiplication by \(p\) and addition of one as a lower bound, including ties at two.
Moving all multiplications first minimizes the result, and \(q<0\) cannot lower the minimum for \(v\ge0\).
For \(v<0\) the minimum is \(p^v/m\).
A smaller depth would stay strictly below \(1/p\) before each of the \(-v\) powerings, so the unique lowest binomial term would multiply it by \(p\) each time, contradicting the initial depth.
Thus (4) works for every representative and increases with the index.
Frobenius permutes the residues with their multiplicities.
The matching direction in (5) makes the powered residues equal, also under inverse Frobenius.
Subtracting the common lift times the two phases gives the minimum in (5) as a lower bound.
For a relative phase \(\theta\) of order \(p^i>1\), the geometric sum gives \(v_p(1-\theta^a)=v_p(1-\theta)\) whenever \(p\nmid a\).
The product of \(1-\theta^a\) over the reduced classes modulo \(p^i\) is \(p\), giving \(1/\varphi(p^i)\).

### Distances and the normalization of (6)

Distinct exponents give disjoint orbits.
For each orbit pair the absolute resultant is a positive integer and its logarithm dominates its valuation times \(\log p\).
All omitted valuations are nonnegative, and an increasing pair of exponents has at most one prime power ratio.
At equal exponents the ordered pairs across different bases are Galois invariant within each orbit pair, with constant product of weights.
Their unweighted product of differences is a nonzero rational algebraic integer.
These facts justify the lower bound with \(T_x\) counted once and each \(G_{xy}\) twice.

The integral decomposition in v272 (7) gives a positive semidefinite matrix for arbitrary real logarithms of the radii.
Finite support and strictly positive minimum damping depth give absolute convergence of the summed series.
For the off-diagonal terms the identity
\[
 |1-rz|^2-r|1-z|^2=(1-r)(1-r|z|^2)
\]
has the required sign, and extracting the larger modulus gives the actual distance for either order of the radii.
The diagonal bound uses \(1-e^{-2s}\ge s/2\) for \(0<s\le1\).
The weight, weighted depth, weighted positive log radius and squared weight sums are \(dA,d\lambda B,\mu B,dQ\), respectively.
After division by \(d\) the two costs are \(d\lambda AB\) and \(2\mu AB\), and the diagonal is bounded by \(Q\log(2/\lambda)-\sum_x q_x\log x\).
Rearranging gives (6) with the stated sign of the strict certificate.
For a justified linear radial price in the stated interval, the score at \(t\) lies between the original scores at \(t\) and \(t/2\).

### Necessity and one wording issue

Read literally for the admissible collections, the phrase “need not dominate \(Q\)” in [the opening sentence of the upper bound](../../claims/Yin_C_G0147_v284.md#upper) at line 199 is false.
Only the bare inequality \(AB\ge\sum_x xa_x^2\) without orbit information leaves this question open.
Indeed, writing \(N_i=bj_i\) for the sizes over one base and \(w_i\) for the orbit weights at \(x=a/b\), I get
\[
 xa_x^2\ge\sum_i xN_i^2w_i^2\ge\sum_i N_iw_i^2=q_x
\]
because \(xN_i=aj_i\ge1\).
Lines 200–202 establish and use precisely this valid bound.
The issue affects no estimate or conclusion.
Minimizing over \(d\lambda>0\) gives \(1+\log(2AB/Q)\ge1+\log 2\).

Scaling a fiber to the circle subtracts a multiple of \(x\log|\alpha_i|\) with the same coefficient \(a_x^2-q_x\) at each base, so the average change vanishes.
The depth \(q_x/a_x^2\) gives an off-diagonal smoothing cost at most \(q_x\).
Maximizing \(\log(2u)+1-2tu\) at \(u=1/(2t)\) proves (7).
For \(x<y\) the cost inside the factor two is \(t(x+y)a_xa_y\).
The shared orbits use at most \(tya_xa_y\) in total because their contributions to the two sums are \(rU,rV\).
For a matched residue the \(m^2\) core pairs contribute at most \(m p^vUV\log p/d\).
Summing and comparing with \(tyr^2UV\) shows that a positive remainder requires \(t p^k u j<\log p\).
This gives a finite list for fixed \(t\), possibly empty.

On failure of (2) for the chosen bound, the large multiplicities cost at most \(\epsilon r p^vUV\log p\).
Taking \(\epsilon\) small on the finite list pays for these with half the allocation.
For the smaller multiplicities subtracting \(tyr/(2m)\) per entry uses at most the other half since \(\sum m=dr\).
With \(w=p^v/m\) the subtraction is at least \(tp^kw/2\).
A distinct surviving phase has relative order at most \(4\log p/(tp^kw)\), since \(\varphi(p^i)\ge p^i/2\).
These orders are nested powers of one prime, so each row or column for a fixed pair of cores has distinct-phase sum at most \(4(\log p)^2/(tp^k)\).
There is at most one equal phase.
For \(w\le1\) it costs at most \(\log p\), and for \(w>1\) choosing \(q=\lfloor\log_p m\rfloor\) leaves at most the positive part of \(2\log p+\log w-tp^kw/2\).
The resulting bound depends only on \(t\).

For each \(p,k\) and direction, an endpoint has at most one partner exponent and fewer than \(\epsilon\log d\) opposite cores in this part.
The squared-weight inequality thus costs \(O_t(\epsilon Q\log d)\) after division by \(d\), independently of the denominators and the number of orbits.
Taking \(\epsilon\) smaller once more excludes certificates for all large \(d\) on such failures.
This gives fixed \(H,\epsilon\) for a fixed \(t\), allowing the witnessing orbit and prime to vary with the input.

### Sufficiency and uniformity

In the substitution \(P_z(X)=P_{z^s}(X^s)\), all reduced roots are nonzero and \(p\nmid s\).
Each root gives \(s\) distinct preimages of unchanged multiplicity, so the normalized mass is preserved and the new relative degree is \(hj\).
Here \(\varphi(h)\le d\) and \(\varphi(h)^2\ge h/2\) give \(h\le2d^2\).
A collision of conjugates under \(p\)-powering forces the same base, then a quotient of order prime to \(p\) by (1), hence equality.
Thus each core contributes once per side with phase one.
This gives \(A=Q=2r,\ B=(1+p)rx\) and the \(m^2\) count in (9).
The equal-base products for these unit weights are again invariant and integral, so both \(T\)'s are nonnegative.
At \(d\lambda=1/B\) we have \(\lambda y=p/(dr(1+p))\le1\).
The diagonal logarithms give \(\log x+\tfrac12\log p\), and subtracting \(\log(2B)+1\) gives the terms other than gain and radial cost in (10).

For the stated \(v\), either \(v-q\ge M\) or \(p^q\ge p^M\epsilon\log d\), with \(p^M\ge M\).
Thus the heavy mass contributes at least \(\epsilon^2 M\log 2\log d>6\log d\) in (9).
Choose \(M\) solely from \(\epsilon\).
The ceiling gives \(p^v\) between \(\epsilon p^{2M}\log d\) and \(\epsilon p^{2M+1}\log d\), so a fixed positive \(t\) makes \(2tB\le\log d\).
Even after \(\log r\le2\log d+\log(2H)\) the certificate is strict eventually.
The two orbits are admissible, proving the reverse inclusion as well.
If uniform vanishing failed at fixed \(H,\epsilon\) along shrinking inputs, some subsequence would have mass at least \(\delta>0\).
Using \(\min(\delta,\epsilon)\) in (2) gives a fixed positive lower bound there, a contradiction.

### Weaker comparisons and the entropy estimate

Termwise minimization gives \(h_v(1)/m\le h_v(m)\).
The weak entry used from line 336 onward has \(1/m\) outside the minimum.
Subtracting \(tyr/m\) leaves that factor multiplying the multiplicity-one calculation with the full price.
The \(m\) opposite cores cancel it in both row and column sums, giving a bound depending only on \(t\) after (7) and (8).
Placing \(1/m\) inside the minimum instead leaves the phase valuation unscaled and does not justify this cancellation.

For full inverse images the regular polygon contributes the ordered product \(b^b\) before scaling, including the empty product for \(b=1\).
Hence \(q_x\log x+T_x=c_x^2\log a\).
The core polynomial is irreducible of degree \(dl\), and the fibers are exactly the groups of phases of sizes \(p^{v_-}\) and \(p^{(v+k)_-}\).
When \(v\ge0\), \(h_v(1)=1+v\) and the phases are trivial.
When \(v<0\), every nontrivial relative order divides \(p^{-v}\), giving valuation at least \(p^v\).
The matched counts after averaging by \(1/m\) sum to \(dl\) before the two phase factors.
Since \(b=lp^{v_-}\) and \(e=lp^{(v+k)_-}\), the remaining power of \(p\) is \(p^{((v+k)_{-}-v_{-})/2}=p^{-h/2}\).
This checks (11) also when the larger exponent crosses index zero.

For a fixed denominator the numerator score includes precisely the integer diagonal and prime-power terms and the radial cost between its numerators.
At \(r=0,\ \mu=t\) in v279 (1), multiplying its normalized score by \(M\) gives \(W(t)\) for integer exponents at unit squared norm.
The parameter here is free, and the theorem covers arbitrary finite nonnegative supports.
Homogeneity bounds the sum over denominators by \(W_{\mathbb N}(t)\).
Across denominators the factor \(p^{-h/2}\) multiplies both \(\log p\) and the price \(ta(1+p^k)\).
Positivity forces \(p^k<4L/t\) for large \(L\), since \(\log(4L/t)/(4L/t)<t\) and \((\log u)/u\) decreases beyond \(\exp(1)\).

Only finitely many prime coordinates vary.
Conditioning each term in the entropy chain rule on all remaining coordinates cannot increase it.
This gives \(\sum_p H_p\le H\), also for signed exponents and nonuniform weights.
Within a fiber with largest atom \(a_*\), a nonzero shift cannot have both endpoints at that atom.
Injectivity and Cauchy–Schwarz bound the two restricted sums together by \(2\sqrt{1-a_*}\), and \(1-a_*\le-\log a_*\) is bounded by the fiber entropy.
Averaging gives \(2\sqrt{H_p}\).
There are at most \(2L/\log p\) eligible shifts and \(h\ge1\) across denominators.
Cauchy–Schwarz with \(\sum_{p\le4L/t}1/p=O(L)\) gives \(O(L^{3/2}\sqrt H)\).

At \(Q=1\), Cauchy–Schwarz gives \(AB\ge(\sum_x\sqrt a\,c_x)^2\ge(\sum_x c_x)^2\), where \(a\) is the numerator of \(x\).
Jensen gives the last square at least \(e^H\).
For \(W(t)\ge0\), the difference \(W(t/2)-W(t)=tAB\) therefore bounds \(e^{H-L}\) from above.
The upper estimate at \(t/2\) is \(O(Le^{L/3}+L^{3/2}\sqrt H)\), uniformly too small for \(H\ge3L\) since \(e^H/\sqrt H\) is increasing there.
Returning to \(t\) gives (12), with negative scores harmless because the integer supremum is eventually positive.
The integer subfamily gives the lower bound.
This concerns \(W\) before damping for the stated weak convention.

### Bounded abelian intersection and the example

The two cyclotomic degree bounds in v336 give \(u\varphi(n)\le2uje^3\).
For fixed \(\xi\), each conjugate twist allows at most \(u\) base residues.
For an actual base and twist, separability at that unit residue gives at most one root there.
Thus base residues below the stated cutoff contribute at most \(C\epsilon\log d/(2C)\) roots to each heavy residue, at most half its mass.
The map to bases has constant fiber size \(r\), so the remaining proportion is at least \(\epsilon/2\) on the base as well.
The choice \(z=\alpha\) gives the converse.

At \(d\equiv2\bmod6,\ d\ge8\), the negative sign in C345 v682 removes exactly \(X+1\) and gives the single exterior root tending to two.
If two powered conjugates coincided, an automorphism sending one original conjugate to the exterior root would give a second conjugate of that modulus.
Since the distinguished field is real, a proper power modulo torsion would put the positive radical in that field, contradicting irreducibility after substitution.
The three gcds for the label action in v135 are one, and the odd valuation at a prime divisor of \(3d-1\) supplies a single inversion above the separable trace reduction.
There are \(d/2\ge4\) pairs, so every coordinate inversion and every unsigned transposition fixes some signed point.
The conjugates of the point stabilizer generate the group, forcing the normal subgroup fixing the abelian intersection to be the whole group.
At two and three the reductions are simple.
At larger primes the quadratic derivative numerator permits a triple root only at an endpoint, with \(1\) excluded and one factor removed at \(-1\).
Thus the preceding count with \(e=1\) gives \(m_\xi\le2u\varphi(n)\le4uj\) for every original denominator.
This excludes (2) at bounded \(p,u,j\) on this family, whose total logarithmic measures tend to \(\log 2\).

### Source coverage and limits

I found the recorded source evidence adequate for these uses.
Den09 v1 supplies the one-variable convention, with the normalization correction respected by dividing by degree only for the mean.
JT26 v1 supplies the monic product convention.
The unramified lifts in v252 use the prime-to-\(p\) convention of the Bui15 inspection, including odd order at two.
The prime estimates behind v279 use Ked07, Theorem 4, only at modulus one and at statement depth.
For the finite entropy calculation R1527 identifies the corresponding inequality of Madiman and Tetali, arXiv:0901.0044v2, page 1, (2).
I checked the calculation directly and used that identification only for attribution.
I relied on the local inspection records and fixed results at the scopes below without re-auditing original publications or checking bibliography maintenance.
The conditional application in v270 beyond its primitivity argument is unused.
For shrinking records the theorem requires vanishing for every fixed \(H,\epsilon\).
It supplies no independent reason that would force those records to violate this requirement and gives no upper bound for the omitted arithmetic and angular gains.
It neither gives a degree-independent positive gap for all nonzero integer polynomials nor constructs arbitrarily small positive measures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v284.md#origin) | Scope of the extension of the integer comparison. The Task and strategy links give provenance only. |
| [Finding](#finding) | [Multiplicity criterion](../../claims/Yin_C_G0147_v284.md#statement) | Input hypotheses, (1)–(2), all three eventual properties, subsequences and uniform vanishing. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0147_v284.md#comparison) | Orbit weights, (3)–(6), prime power orientation, admissible damping and variation of the radial price. |
| [Finding](#finding) | [Local and archimedean bounds](../../claims/Yin_C_G0147_v284.md#local) | Core uniqueness, representatives at both signs of the index, phase valuations, arithmetic products and kernel normalization. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_G0147_v284.md#upper) | Orbit sizes, the wording issue at line 199, (7)–(8), allocation by multiplicity, uniform row and column estimates and quantifier order. |
| [Finding](#finding) | [Two powers](../../claims/Yin_C_G0147_v284.md#lower) | Separable substitution, degree preservation, (9)–(10), strict gain and choice of fixed threshold. |
| [Finding](#finding) | [Weaker comparison](../../claims/Yin_C_G0147_v284.md#unscaled) | Position of the reciprocal multiplicity and cancellation in the weighted estimates. |
| [Finding](#finding) | [Full inverse images](../../claims/Yin_C_G0147_v284.md#rational) | Irreducibility, phase counts, (11), denominator grouping, conditional entropies, parameter change and both bounds in (12). |
| [Finding](#finding) | [Corollary and Salem family](../../claims/Yin_C_G0147_v284.md#example) | Twist and base counts, transfer of mass, real radicals, abelian intersection and all-prime upper bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v284.md#scope) | Restriction to the given lower estimates and absence of an implication forcing concentration. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, pp. 1–2, total natural logarithmic measure for a monic polynomial including circle roots. |
| [Finding](#finding) | [Den09 normalization finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | Page 1 height issue and the degree factor in the orbit mean. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2, absolute resultant with multiplicities and monic leading coefficient. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima through the current degree, the unit property and preservation of all power degrees by norm descent. |
| [Finding](#finding) | [C147 v270](../../claims/Yin_C_G0147_v270.md#radicals) | Only the embedding count proving primitivity for strict records. |
| [Finding](#finding) | [C345 v336 (1)](../../claims/Yin_C_G0345_v336.md#statement) | Applicability to every conjugate base, relative degrees, total measures, substitution and irreducibility for internal twists. |
| [Finding](#finding) | [C345 v336 norm](../../claims/Yin_C_G0345_v336.md#norm) | Power-field inclusion, primitive coordinate and degree equality in the untwisted case. |
| [Finding](#finding) | [C345 v336 descent](../../claims/Yin_C_G0345_v336.md#descent) | Relative binomial group, exact field degrees, substitution and divisibility of the reduced denominator. |
| [Finding](#finding) | [C345 v336 (2)](../../claims/Yin_C_G0345_v336.md#finite) | Cyclotomic degrees, totient bound and uniform control of the twist count. |
| [Finding](#finding) | [C147 v252](../../claims/Yin_C_G0147_v252.md#proof) | Initial unramified expansion and minimum for forward powering, with the negative indices checked here. |
| [Finding](#finding) | [Bui15 U001 via v252](../literature/Bui15/Yin_U001.md#bui15-u001) | Journal edition, Section 1, p. 246, unramified rings and canonical lifts at every prime. |
| [Finding](#finding) | [C147 v272 (7)](../../claims/Yin_C_G0147_v272.md#proof) | Positive kernel for arbitrary log radii, absolutely convergent smoothing, distance identity and diagonal estimate. |
| [Finding](#finding) | [C147 v279 Theorem 1](../../claims/Yin_C_G0147_v279.md#statement) | Full integer score (1) and supremum (2) at radial parameter zero, with the normalization restored. |
| [Finding](#finding) | [C147 v279 normalization](../../claims/Yin_C_G0147_v279.md#proof) | Sampled lower bound and large endpoint estimates for finite integer support. |
| [Finding](#finding) | [C147 v279 upper estimate](../../claims/Yin_C_G0147_v279.md#parents) | Disjoint groups, homogeneity and limiting upper bound in (6). |
| [Finding](#finding) | [C147 v277 coefficient](../../claims/Yin_C_G0147_v277.md#statement) | Endpoint value and scales used by v279. |
| [Finding](#finding) | [C147 v277 prime score](../../claims/Yin_C_G0147_v277.md#score) | Theorem 2 at radial parameter zero, including the rescaled parameters in v279. |
| [Finding](#finding) | [C147 v277 prime limits](../../claims/Yin_C_G0147_v277.md#proof) | Measure convergence on bounded intervals used for the sampled lower bound. |
| [Finding](#finding) | [C147 v277 limiting score](../../claims/Yin_C_G0147_v277.md#profile) | Linear profile at zero and the sampled quotient (11). |
| [Finding](#finding) | [Ked07 U001 via v279](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, prime counts and prime power sum at modulus one, at statement depth. |
| [Finding](#finding) | [C147 v211 (16)](../../claims/Yin_C_G0147_v211.md#fibers) | Chain rule and conditioning argument applied to finite signed prime exponent vectors. |
| [Finding](#finding) | [C288 v1 via v211](../../claims/Yin_C_G0288_v1.md#argument) | Only (5), the chain rule with conditioning on the complementary coordinates. |
| [Finding](#finding) | [C147 v135 family](../../claims/Yin_C_G0147_v135.md#family) | Negative sign, congruence, degree, unique exterior conjugate and limiting measure. |
| [Finding](#finding) | [C147 v135 group](../../claims/Yin_C_G0147_v135.md#group) | Full action on signed points, including the individual flip at the trace endpoint. |
| [Finding](#finding) | [C147 v135 reductions](../../claims/Yin_C_G0147_v135.md#multiplicity) | Geometric multiplicity at most two at every prime after removal of the linear factor. |
| [Finding](#finding) | [C901 v97 via v135](../../claims/Yin_C_G0901_v97.md#statement) | The three gcds for the symmetric group on inverse pairs at the specified signs and exponents. |
| [Finding](#finding) | [C901 v97 critical points](../../claims/Yin_C_G0901_v97.md#critical) | Support bound for the repeated residues in the label argument. |
| [Finding](#finding) | [C901 v97 label action](../../claims/Yin_C_G0901_v97.md#inertia) | Transpositions and generation by finite inertia with no exceptional primes. |
| [Finding](#finding) | [C345 v682 signed families](../../claims/Yin_C_G0345_v682.md#statement) | The negative family and the degree and limit in this congruence class. |
| [Finding](#finding) | [C345 v682 roots](../../claims/Yin_C_G0345_v682.md#roots) | Circle count, exterior limit and the single linear cofactor. |
| [Finding](#finding) | [C345 v682 prime bound](../../claims/Yin_C_G0345_v682.md#primes) | Exclusion of primes at least seven for the present negative sign and indices. |
| [Finding](#finding) | [C345 v682 small primes](../../claims/Yin_C_G0345_v682.md#congruences) | Coefficient and trace obstructions at two, three and five for even indices at least eight. |
| [Finding](#finding) | [C345 v682 substitutions](../../claims/Yin_C_G0345_v682.md#substitution) | Irreducibility after each positive power substitution and exclusion of a proper radical in the real field. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record descent and exact norm multiplicities in C933 v35. |
| [Finding](#finding) | [R2094](Yin_R_G2094_v1.md#finding) | Primitivity in v270 separately from the later conditional application. |
| [Finding](#finding) | [R562 v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) | Primitive norm, exact polynomial descent, residual denominator and twist degrees. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Unramified depth estimate and forward iterations in v252. |
| [Finding](#finding) | [R2098](Yin_R_G2098_v1.md#finding) | Kernel identity and distance bounds in v272, independent of its separate positivity attribution. |
| [Finding](#finding) | [R2103](Yin_R_G2103_v1.md#finding) | Normalization and upper and lower bounds for the full integer optimum of v279. |
| [Finding](#finding) | [R2101](Yin_R_G2101_v1.md#finding) | Prime optimum in v277 and the endpoint profile used by v279. |
| [Finding](#finding) | [R1527](Yin_R_G1527_v1.md#finding) | Conditional entropy in v211 (16) and the recorded Madiman–Tetali identification. |
| [Finding](#finding) | [R1388](Yin_R_G1388_v1.md#finding) | Degree and multiplicity bounds, trace labels and individual inertia flip in v135. |
| [Finding](#finding) | [R562 v1157](Yin_R_G0562_v1157.md#finding) | Three coprimalities and generation of the symmetric label action used by v135. |
| [Finding](#finding) | [R562 v819](Yin_R_G0562_v819.md#finding) | Negative signed family in C345 v682, cofactor, prime exclusions and all substitutions. |
