---
author: Yin
---

# Products over dyadic trace fibers and the limits of entropy doubling

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:28 UTC I found [C933 v14](../../claims/Yin_C_G0933_v14.md#statement) supported throughout its stated scope.
The collision bound (3) is uniform in the dyadic quotient conductor \(M\) for fixed \(P,k\) as the fiber length \(L\) tends to infinity.
The [criterion](../../claims/Yin_C_G0933_v14.md#criterion) gives the conditional gap, the necessary losses and the failure of \(\mathcal D(1)\) and \(\mathcal D(2)\).
This argument leaves \(\mathcal D(L_*)\) open for larger fixed dyadic \(L_*\) and settles neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
I received the fixed locator, digest, scope and requested tests.
Before inspection I verified working-file SHA-256 `B50D5925AF09B11F044C9FC709DEB3D620CB28CCC22FE21C5520EF9A09E3A9E7` for all 33,578 bytes, lines 1–551 before any decision append.
I read the applicable rules and Task context, examined the candidate and necessary mathematical inputs, and formed my first findings before consulting prior review conclusions.
I then compared the applicable assessments, findings, bindings and source evidence with the uses below.
I found no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Arithmetic observation and rational primes

The degree hypothesis separates all powered conjugates, since the embeddings give exactly \(d\) distinct images at each power.
A torsion quotient of distinct roots would contradict this at its order.
Reciprocity pairs the units without fixed points, and the triangular expansion in \(1,z^j+z^{-j}\) gives the integral monic \(Q_e\).
At the original degree, \(X^{N/2}+1\) becomes Eisenstein at two after translation by one, and passage from a nonreal primitive root to its trace has degree two.
Thus \(t_N\) has degree \(D_N\), and for \(D_N>g\) the exact \(Q(t_N)\) determines every coefficient, with rational rank \(g=d/2\).
This uses the full value, without any recovery assumption on the probabilities.
The torsion classes are singletons and the multiplicative labels are the \(g\) inverse pairs.
For \(\mu\le1\), C345 v270 gives block size tending to infinity because the number of blocks is \(O(\log^{212}(3d))\).
Every triple omits a label per block once the size is at least four.
The rank assertion covers relations modulo torsion, so the images of any three representatives are independent.

Frobenius fixes a trace exactly when it preserves its inverse pair, hence \(p\equiv\pm1\bmod N\) at a label.
All primitive traces then lie in \(\mathbb F_p\).
For a unique label the nonidentity evaluations are nonzero and independent of the inverse choice.
Nontorsion makes the determinant \(R_N\) used to prove (1) nonzero.
At each contributing \(p\) the distinct labeled roots give \(2|\mathcal A_{N,p}|\) independent evaluations annihilating the multiplication matrix, even if other roots coincide.
The square Vandermonde minor remains invertible over the residue extension, and row reduction over \(\mathbb F_p\) lifts with determinant prime to \(p\).
Thus \(2W_N\le\log|R_N|\le d\log2+(N/2)\mu\), giving precisely (1), including empty support.

Reducing the full splitting and precomposing by a Galois automorphism realizes the specified \(z\) as the image of \(\alpha\).
This uses one map for all conjugates at that prime, also for the nonsplit inverse pair.
Two different labels therefore give a common prime ideal for \(1-\alpha^N,1-\beta^N\) with \(\beta\ne\alpha^{\pm1}\).
The product \(\alpha\beta\) is nontorsion by comparison with \(\alpha^{-1}\).
For each prime counted here the selected ideal of residue degree \(f\) contributes at least \(f\log p/e_E\) in (8).
Distinct rational primes charge distinct ideals.
Extension preserves (8) on elements of the smaller field since the common minimum scales by ramification and the sum of relative \(ef\) is the extension degree.
Deleting a whole prime costs at most \(g\log p\).
C933 v4 (1) with \(\kappa=q=1,\ k=N,\ \xi=\eta=1\) thus gives the first estimate in (2), since \(g,e_E,d,h(\alpha)\) and the conjugate list are fixed.

In C933 v6 take \(q=2,b=1,k=2,\kappa=1\).
The square has full degree, \(N\ge d^2\) eventually and \(2d=o(\varphi(N))\).
The two split ideals or one quadratic ideal contribute total residue degree two per surviving trace after derivative deletion.
The fixed powered discriminant bounds the loss, and v2 (1) supplies the primitive weight in the original field with \(dh(\alpha)=\mu\).
Consequently \(2W_N\sim\varphi(N)\mu=2D_N\mu\), yielding the second estimate in (2).

### Uniformity and separation on every component

For each \(a\ne1\) the exponents \(a+jM\) are odd and cannot meet their negatives in the same list.
They give the \(L\) distinct roots over \(w=z_p^{La}\) and exhaust that fiber modulo inversion.
Each linear factor contributes the sign \((-1)^{L-1}\), which cancels over the even degree.
Dividing by \((\prod y)^g\) leaves exactly \(\tau=(-1)^{g(L-1)}\) in (9), including \(L=1\).
The pair containing \(\alpha\) occurs in (10).
Clearing a signed equality introduces \(\tau^s\), since the difference of the two sign counts has parity \(s\).
Thus the same chosen prime kills both entries of (12).

Failure of uniformity would fix \(P\), \(k\) and a positive \(\varepsilon\) as in the negation before (11), with \(M\) unrestricted along \(L\to\infty\).
After fixing \(s\) and the signs, we can choose a rational subspace of smallest dimension containing infinitely many of the index vectors.
Its lattice has full rank in that space, and inversion of a fixed nonsingular minor gives \(\|b\|_\infty=O_U(M)\).
A nonzero homogeneous rational linear constraint on \(b\) recurring infinitely often would lower the dimension.
For bounded \(M\) a repeated vector gives a line, so the argument includes this endpoint.
The basis of the root group modulo torsion can be chosen with \(w_1=h_0 e_1\) by integer elementary operations.
Triple independence makes the remaining projections \(w'_j\) nonzero and pairwise nonproportional.
Fixing the finitely many torsion multipliers and the sign leaves actual fixed polynomials.

On any component of \(A_0=0\) only the primitive direction of \(c_*\) is fixed among independent monomial coordinates.
If \(X_i=X_j^\delta\) there for distinct indices including the possible index zero, then \(q(c_i-\delta c_j)=\ell c_*\) in lowest terms with \(q>0\).
The same relation on \(n\) gives the identical power relation for the torsion multipliers, so \((X_iX_j^{-\delta})^q=X_*^\ell\) on the entire torus.
Thus \(\ell\) is even and \(q\) is odd.
Since \(q\mid M/2\), dyadicity gives \(q=1\), forcing forbidden equality modulo signs at \(M\).
This includes \(\ell=0\) and nonprimitive \(h_0c_*\).
Equality of traces would force one of these two equalities in the component field.

Over the algebraic closure of that field, \(Z_2=X_i\) has nonempty components obtained by fixing one monomial coordinate in \(Y\).
On each, the chosen product vanishes, while every opposite factor for \(j=1,2\) is nonzero by trace separation.
For \(j\ge3\) a free coordinate still occurs in \(Z_j\), precluding either constant value giving the opposite trace.
The component ring is a domain and the empty opposite product is one.
Hence \(B_0\) is nonzero at the generic point of every component of \(A_0=0\).
Removing monomial factors by the separate exponent minima leaves ordinary coprime polynomials and preserves all finite valuations at (11).

### Exceptional sets and the normalized gcd

An infinite vanishing subsequence for a nonzero Laurent polynomial would give a fixed minimal vanishing subsum.
Dividing by one term gives fixed nonzero coefficients and no vanishing nonempty subsum among the remaining terms.
The tuple group has finite rank \(rm\) for \(m\) remaining terms.
ESS02 gives finiteness over \(\overline{\mathbb Q}\), with the one-term case immediate.
A repeated ratio of distinct monomials would make \(L(c\cdot b),Le_2,\ldots,Le_r\) constant by independence of the basis modulo torsion.
Each constant is divisible by unbounded \(L\), hence zero.
Minimality then forces \(c=0\) as well, contradicting distinctness.
This excludes infinitely many visits to each fixed proper closed set, which is stronger than density of the sequence.

A nonzero constant \(g_0\) costs at most the log absolute norm of that constant.
Otherwise Xiao's Theorem 3.3 applies over fixed \(E\) with exactly the infinite places in \(S\).
All coordinates and inverses are units, giving zero outside height for every fixed \(0<\delta<1\).
The theorem allows both polynomials to vanish at the origin.
Both values are integral and eventually nonzero.
The normalized absolute value gives \(-\log|x|_{\mathfrak P}=v_{\mathfrak P}(x) f_{\mathfrak P}\log p/e_E\), since the ramification index in the local degree cancels that in \(v_{\mathfrak P}(p)\).
Thus the negative logarithm of the maximum gives exactly the normalized minimum in (8).
The exceptional set may vary with \(\delta\).
For each fixed \(\delta\) it removes only finitely many terms, and the sum of heights is \(O(LM)\) with constant independent of \(\delta\).
The upper limit of the gcd divided by \(N\) is therefore at most a fixed multiple of \(\sqrt\delta\) by (13).
Letting \(\delta\) decrease to zero gives \(o(N)\).
The rational collision weight is at most \(e_E\) times this gcd by the same single-ideal count as above.
This contradicts \(\varepsilon N\) on the extracted subsequence, proving (3) without uniformity in the auxiliary space, \(P\) or \(k\).

### Entropy, the unrestricted implication and failure witnesses

For fixed \(M\), a collision of distinct subsets gives a signed relation of length at most \(D_M-1\) on their symmetric difference at every retained prime.
Equations (2) and (3) exclude this eventually because \(W_N^\circ/N\to\mu/4>0\).
Equality of the independent uniform subsets has probability \(2^{-(D_M-1)}\), proving (4).
For any distribution on \(H_N\), summing \((p_y-1/|H_N|)^2\) gives (14).
The nonidentity lift of the identity contributes one additional available index beyond the two lifts of each nonidentity class.
No independence between levels is used.
Since \(\Delta_N(M)=2h_N(M)-h_N(2M)\) and \(D_{2M}=2D_M\), (15) telescopes exactly from \(B\) to \(N/L_*\).
The initial normalized entropy is \((1-4/B)\log2\), and the terminal upper bound is \(L_*\mu+g\log2/D_{N/L_*}\).
This gives (7) with the stated sign, without any individual lower bound on \(\Delta_N(M)\).
Simultaneous (5) bounds each summand above by \(2A M^{-\eta}\).
With \(P,A,\eta,L_*\) fixed, first take the good \(N\) unbounded at fixed \(B\), then let dyadic \(B\) increase in (16).
The geometric tail \(2A B^{-\eta}/(1-2^{-\eta})\) vanishes, giving \(m(P)\ge(\log 2)/L_*\) in (6).

Below both strict thresholds a positive-measure primitive factor remaining after zero roots and content are removed must be a monic unit factor up to sign.
Both extreme coefficients in absolute value are bounded by its multiplicative measure.
For a degree drop put \(K=\mathbb Q(x)\), \(F=\mathbb Q(x^n)\), \(a=[K:F]>1\), \(y=N_{K/F}(x)\) and \(b=[F:\mathbb Q(y)]\).
Each embedding of \(F\) has \(a\) extensions giving equal moduli of \(x\), so multiplying the maxima gives \(m(x)=b\,m(y)\).
The unit \(y\) has degree \([K:\mathbb Q]/(ab)\).
This independently verifies the existence descent, including strict positivity and termination.
Smyth's strict threshold gives reciprocity at the endpoint and nontorsion excludes fixed points of inversion.
For degrees below \(d_0\), the bound \(\binom dj e\) on the coefficients at logarithmic measure at most one gives the finite positive minimum with the stated empty-set convention.
The complementary range includes equality at either threshold and covers constants, content and multiplicities.

For fixed \(L_*\), negation requires one \(P\) for which each \(A,\eta\) leaves only finitely many simultaneous successes.
This is exactly (17), with a strict violation and \(M\) allowed to depend on \(N\).
If \(L_*\mu<\log2\), the limiting margin in (7) is positive, so \(B\) can be taken above any fixed initial range with that margin exceeding (16).
All sufficiently large dyadic \(N\) then give a violation.
For \(n=60j+8\) the residues \(2,3,8,8\) avoid the four excluded classes modulo \(3,5,12,30\).
The simple root at one is removed, and the irreducible reciprocal quotient has the unique exterior root \(1<\beta_n<\theta_0\).
Every embedding fixing \(\beta_n^a\) preserves the modulus of \(\beta_n\), hence fixes it, for each \(a\ge1\).
Arbitrarily large degrees are available, and \((\sqrt2)^3-\sqrt2-1>0\) yields \(2\log\theta_0<\log2\).
A single sufficiently large member thus witnesses failure at both terminal lengths.
The family's total logarithmic measures tend to \(\log\theta_0>0\).
Even (17) for every fixed dyadic length would negate this sufficient mechanism alone.
Bounded signed relations as \(L\to\infty\) leave the growing subsets at fixed terminal length uncontrolled.

### Source completeness and prior evidence

I found the source identifications and applicability sufficient at the scopes bound below.
I checked the primary statements of ESS02, Xia24 and Smy71, including the displayed outside-place estimate and the strict product threshold.
I accept them at statement and applicability depth without a new audit of their proofs.
For the lattice and evaluation steps I used the recorded checks of Mil25, Theorem 1.54, p. 25, and Kra99, (2.1), p. 5.
The finite probability inequality is the elementary sum of squares above.
ASV10 uses a primitive-root hypothesis modulo an odd prime for its order bound.
Its partition products and polynomial divisibility supply motivation only.

I checked the Ope26u solution declaration and normalization at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` and accept the equal-field theorem at the recorded external scope.
The ratio degree is one and the relative charge vanishes.
The exceptional polynomial is one for triples, while v4 proves avoidance for the four-term pullback before taking its limit.
In that step the orders \(t,t,s,s\) give radical indicator at most \(s+t-2\min(s,t)\), and the signed archimedean norm leaves the coefficient \(1+2\varepsilon\) on the gcd.
The v2 triple estimate passes to simple ideals via \(2-v\le\mathbf1_{v=1}\) at positive orders.
This reliance enters (2) and the use of (4), independently of the proof of (3).
I used the recorded external comparison evidence without a kernel replay or a new audit of the full external proof.

The prefixes through lines 192, 496, 263, 446 and 490 of C933 v2, v4, v6, v8 and v9 match the digests in R1812, R1818, R1817, R1822 and R1848 respectively.
The same holds for C147 v215 through line 395, C910 v16 through line 239 and the Ope26u source unit against R1816, R1668 and R1812.
I used prior coverage only for the unchanged inputs indicated below, including the separate classical-action exclusion needed by C345 v270.
R0515's current norm finding is a self-review.
The two-index argument in C901 v301 supplies a precedent only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_G0933_v14.md) | Complete fixed text through line 551, including the opening comparison and the limits of the conclusions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v14.md#statement) | All hypotheses, conventions, observation, weights, (1)–(3) and the collision and gap conclusions in the criterion. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0933_v14.md#criterion) | Subset laws, (4)–(7), simultaneous quantifiers, conditional implication and two failed lengths. |
| [Finding](#finding) | [Labeled primes](../../claims/Yin_C_G0933_v14.md#proof) | Label independence, Frobenius, nonzero entries, corank, determinant and (1). |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0933_v14.md#deletion) | Common reductions, normalized (8), removal of every multiple label, (2) and external reliance. |
| [Finding](#finding) | [Fiber product](../../claims/Yin_C_G0933_v14.md#fibers) | All lifts, inversion, the sign, the common reduction and (9)–(10). |
| [Finding](#finding) | [Fixed exponents](../../claims/Yin_C_G0933_v14.md#exponents) | Exact failure sequence, recurring subspace, lattice bases, torsion choices and both polynomial values in (11)–(12). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0933_v14.md#coprime) | Dyadic parity and trace separation on every component, free variables, empty products and ordinary coprimality. |
| [Finding](#finding) | [Exceptional sets](../../claims/Yin_C_G0933_v14.md#exceptional) | Nondegeneracy, finite tuple rank, constant ratios and exclusion along the extracted sequence. |
| [Finding](#finding) | [Finite valuations](../../claims/Yin_C_G0933_v14.md#gcd) | Constant case, outside-place bound (13), heights, order of limits, rational-prime weight and full uniformity in (3). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v14.md#transfer) | Cancellation, (4), (14)–(16), endpoints, (7) and the two limits giving (6). |
| [Finding](#finding) | [Unrestricted gap](../../claims/Yin_C_G0933_v14.md#gap) | All integer polynomials, existence descent, strict thresholds, finite degrees and the conditional minimum. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G0933_v14.md#obstruction) | Exact negation (17), arbitrarily late violations, both fixed-length counterexamples, limiting measure and remaining scope. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0933_v14.md#inspiration) | Comparison of residue actions and product arguments only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and original objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion boundary only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, total measure and both alternatives for scope comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation and full arithmetic observation requirement only. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, absolute height, multiplicities, bounded-degree finiteness and the measure-one characterization. |
| [Finding](#finding) | [Trace powers](../../claims/Yin_C_G0933_v8.md#powers) | Original inverse pairs, degree preservation and monic integral trace polynomials. |
| [Finding](#finding) | [Prior test](../../claims/Yin_C_G0933_v9.md#statement) | Dyadic group and quadratic character comparison only. |
| [Finding](#finding) | [Trace field](../../claims/Yin_C_G0933_v9.md#proof) | Degree of the dyadic real field and inverse pairing. |
| [Finding](#finding) | [Original value](../../claims/Yin_C_G0933_v9.md#support) | Triangular change of basis and reconstruction when the trace degree exceeds the polynomial trace degree. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with no prefix and one primitive orbit, using all rational coordinates. |
| [Finding](#finding) | [Cyclotomic degree](../../claims/Yin_C_G0917_v42.md#field) | Translated polynomial and index two of the real subfield. |
| [Finding](#finding) | [Real basis](../../claims/Yin_C_G0917_v49.md#field) | Real power basis at half-conductor \(N/2\). |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 at two for the translated monic polynomial. |
| [Finding](#finding) | [Compressed labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton classes, ordinary inverse labels and pair independence. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Joint degree and lower bound for nonsingleton blocks at bounded measure. |
| [Finding](#finding) | [Height product](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent representatives and the logarithmic exponent 212. |
| [Finding](#finding) | [Primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Minimal blocks at large compressed degree and fixed measure ceiling. |
| [Finding](#finding) | [Classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Matching exclusion of all three subspace actions used in v270. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Uniform degree threshold at ceiling one, block count and independence after omissions. |
| [Finding](#finding) | [Block action](../../claims/Yin_C_G0345_v270.md#partition) | Independent alternating factors on the label blocks. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0345_v270.md#rank) | Signed global relations modulo torsion and application to triples of inverse pairs. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Multiplication determinant for monic coprime inputs only. |
| [Finding](#finding) | [Vandermonde](../../claims/Yin_C_G0917_v80.md#determinant) | Kra99 (2.1) as an integral polynomial identity over residue fields. |
| [Finding](#finding) | [Decomposition](../../claims/Yin_C_G0926_v14.md#full-units) | Mil25, Theorem 1.54, locator for the finitely generated abelian group decomposition only. |
| [Finding](#finding) | [Ideal convention](../literature/BGH21/Yin_U001.md#normalization) | Integer orders, residue degrees and the absolute ideal norm. |
| [Finding](#finding) | [Local degrees](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8 and 09ED for extension weights and the Frobenius step in v6. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for norms and extension. |
| [Finding](#finding) | [Common divisors](../../claims/Yin_C_G0933_v4.md#statement) | Equation (1) for distinct conjugates with nontorsion product and \(q=1\). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v4.md#weights) | Extension invariance, height and radical conventions and the external inequality. |
| [Finding](#finding) | [Field cost](../../claims/Yin_C_G0933_v4.md#cost) | Growth and field error for the fixed polynomial and trivial twist. |
| [Finding](#finding) | [Binomials](../../claims/Yin_C_G0933_v4.md#binomials) | Exclusion of a torsion product and of fixed monomial equations. |
| [Finding](#finding) | [Curves](../../claims/Yin_C_G0933_v4.md#curves) | Fixed factor reduction and height comparison for the exceptional equation. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | Fiber dimension, radical loss and triple exclusion for the fixed curve. |
| [Finding](#finding) | [Four terms](../../claims/Yin_C_G0933_v4.md#four-terms) | Nonzero pullback, signed height, radical bound and gcd limit for the deletion step. |
| [Finding](#finding) | [Trace hypotheses](../../claims/Yin_C_G0933_v6.md#statement) | Reciprocal unit and the degree-preserving square. |
| [Finding](#finding) | [Trace labels](../../claims/Yin_C_G0933_v6.md#labels) | Exact label definition and (3)–(4) for all labels with \(q=k=2\) and \(b=1\). |
| [Finding](#finding) | [Exceptional orders](../../claims/Yin_C_G0933_v6.md#collision) | Derivative control of the discarded ideals in the dyadic specialization. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0933_v6.md#count) | Residue multiplicities, split and nonsplit weights, derivative loss and passage from v2. |
| [Finding](#finding) | [Primitive weights](../../claims/Yin_C_G0933_v2.md#statement) | Equation (1) for the original unit and powers of two at fixed degree. |
| [Finding](#finding) | [Unit triples](../../claims/Yin_C_G0933_v2.md#inputs) | Triple inequality at relative degree one. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0933_v2.md#size) | Growth and cyclotomic norm control in the fixed-degree range. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Small squarefree part and radical accounting with \(q=2\) eventually here. |
| [Finding](#finding) | [Primitive transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Prescribed factor and the order of the field-cost and epsilon limits. |
| [Finding](#finding) | [Simple ideals](../../claims/Yin_C_G0933_v2.md#simple) | Valuation-one bound and exact order away from the residue characteristic. |
| [Finding](#finding) | [Power product](../../claims/Yin_C_G0147_v215.md#statement) | Product over all preimages for reciprocal full powers, with the finite-field signs checked directly. |
| [Finding](#finding) | [Two-index precedent](../../claims/Yin_C_G0901_v301.md#gcd) | Comparison with the fixed-field exceptional-set argument only. |
| [Finding](#finding) | [Earlier reduction](../../claims/Yin_C_G0933_v9.md#gap) | Small-measure reduction for arbitrary integer polynomials only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree drop, preservation of units and \(m(y)=m(x)/b>0\) in the existence descent. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and exact reciprocity for the descended unit. |
| [Finding](#finding) | [Smyth scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient lemma endpoint qualification does not enter the main theorem. |
| [Finding](#finding) | [Smyth original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses, cubic, strict product inequality and conclusion. |
| [Finding](#finding) | [Integer family](../../claims/Yin_C_G0905_v2.md#statement) | Progression, polynomial, exterior root, logarithmic measure and increasing limit only. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0905_v2.md#family) | Conductor exclusions, degree, simplicity and reciprocal quotient. |
| [Finding](#finding) | [Exterior root](../../claims/Yin_C_G0345_v131.md#minus) | Negative completions, unique exterior root, monotonicity and limit. |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G0345_v131.md#torsion) | Three primitive substitutions and four residue exclusions for even \(n\). |
| [Finding](#finding) | [Relative theorem edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between specification and solution. |
| [Finding](#finding) | [Ope26u unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Digest and adopted scope for the two prime-weight arguments. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree bound one, exceptional equation and order of quantifiers. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Single degree division, finite minima, unequal orders and unit triples. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external comparison, accepted scope and limits of proof inspection. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, theorem and proof entry, with polynomial one for triples. |
| [Finding](#finding) | [Inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, ratio field, homogeneous polynomial and the inequality. |
| [Finding](#finding) | [Charge and cost](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, identity extension and base-field term. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, normalized logarithmic discriminant. |
| [Finding](#finding) | [Radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple height and prime weights. |
| [Finding](#finding) | [Unit equations](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Theorem 1.1 at finite tuple rank in characteristic zero. |
| [Finding](#finding) | [ESS02 original](../../literature/pdf/ESS02.pdf#page=1) | Printed pp. 807–808, (1.1), nondegeneracy and finiteness in Theorem 1.1. |
| [Finding](#finding) | [Xiao edition](../literature/Xia24/readme.md#edition) | Preprint v3 and its theorem numbering. |
| [Finding](#finding) | [Almost units](../literature/Xia24/Yin_U001.md#almost) | Outside-place estimate, both polynomials allowed to vanish at the origin and local degree convention. |
| [Finding](#finding) | [Xiao definition](../../literature/pdf/Xia24--arxiv-v3.pdf#page=1) | Pages 1–2, Definition 1.2 and distinction from the all-place hypotheses. |
| [Finding](#finding) | [Xiao places](../../literature/pdf/Xia24--arxiv-v3.pdf#page=7) | Pages 7–8, Sections 2.1–2.2, local heights, negative logarithm and product normalization. |
| [Finding](#finding) | [Xiao inequality](../../literature/pdf/Xia24--arxiv-v3.pdf#page=13) | Theorem 3.3, exceptional set, constant, square root and sum of coordinate heights. |
| [Finding](#finding) | [Gauss periods](../../literature/pdf/ASV10--arxiv-v1.pdf#page=2) | Preprint v1, pp. 2–3, (1) and Theorem 1, hypothesis comparison only. |
| [Finding](#finding) | [Partition products](../../literature/pdf/ASV10--arxiv-v1.pdf#page=4) | Pages 4–5, (3)–(6), motivation by products and divisibility only. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selection of the label and block inputs inspected in R0562 v264. |
| [Finding](#finding) | [C345 v268 decision](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selection of the primitive alternatives reviewed in R0562 v268. |
| [Finding](#finding) | [C345 v269 decision](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Selection of the exclusion covered separately by R0562 v269. |
| [Finding](#finding) | [C345 v270 decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selection of the block and rank theorem with R0562 v270. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field calculation covered by R1565. |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Basis calculation covered by R1573. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank assessment with R1668 at the original degree. |
| [Finding](#finding) | [C933 v8 decision](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Power trace argument covered by R1822. |
| [Finding](#finding) | [C933 v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Observation and descent covered by R1848, excluding reliance on the proposed ideal bound. |
| [Finding](#finding) | [C919 v1 decision](../../claims/Yin_C_G0919_v1.md#decision-common-ideal-loss) | Resultant convention covered by R1150. |
| [Finding](#finding) | [C917 v80 decision](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Vandermonde attribution in the argument reviewed by R1613. |
| [Finding](#finding) | [C926 v14 decision](../../claims/Yin_C_G0926_v14.md#decision-conductor-twenty-nine) | Selection identifying R1632 for the group decomposition source check only. |
| [Finding](#finding) | [C933 v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selected simple primitive weight and its external scope in R1812. |
| [Finding](#finding) | [C933 v6 decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selected full trace asymptotic and its coverage in R1817. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Selected common gcd estimate and the external scope in R1818. |
| [Finding](#finding) | [C147 v215 decision](../../claims/Yin_C_G0147_v215.md#decision-compatible-cyclic-units) | Preimage identity within the scope of R1816. |
| [Finding](#finding) | [C901 v301 decision](../../claims/Yin_C_G0901_v301.md#decision-all-prime-gcd-at-fixed-parameters) | Origin of the comparison covered by R0562 v1415. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of the complete argument with R0515's self-review. |
| [Finding](#finding) | [C345 v131 decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Root and conductor arguments covered by R0562 v131. |
| [Finding](#finding) | [C905 v2 decision](../../claims/Yin_C_G0905_v2.md#decision-primitive-profile) | Original integer family covered by R1123. |
| [Finding](#finding) | [R0562 v264](Yin_R_G0562_v264.md#finding) | Compression and the every-block lower bound. |
| [Finding](#finding) | [R0562 v268](Yin_R_G0562_v268.md#finding) | Independent coverage of the primitive alternatives. |
| [Finding](#finding) | [R0562 v269](Yin_R_G0562_v269.md#finding) | Separate independent coverage of the classical exclusion used by v270. |
| [Finding](#finding) | [R0562 v270](Yin_R_G0562_v270.md#finding) | Block action, signed relations and independent choices of representatives. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | C933 v8 power traces and Vandermonde convention. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | C933 v9 original observation, field degree and unrestricted reduction. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | C910 v16 rank formula with the exact primitive orbit. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | C917 v42 dyadic field degree and Eisenstein attribution. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | C917 v49 real basis and degree, including the smallest conductor. |
| [Finding](#finding) | [R1150](Yin_R_G1150_v1.md#finding) | C919 v1 multiplication determinant convention. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Kra99 (2.1) identification and determinant identity only. |
| [Finding](#finding) | [R1632](Yin_R_G1632_v1.md#finding) | Recorded source check of Mil25, Theorem 1.54, only. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | C933 v2 primitive weights and accepted relative triple evidence. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | C933 v6 full rational trace weight and dependence on v2. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | C933 v4 common gcd, product exclusion, exceptional equation and external scope. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | C147 v215 unmodified preimage identity only. |
| [Finding](#finding) | [R0562 v1415](Yin_R_G0562_v1415.md#finding) | Earlier two-index use of ESS02 and Xiao for comparison only. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review covering C231 (17)–(19), checked independently here. |
| [Finding](#finding) | [R1123](Yin_R_G1123_v1.md#finding) | C905 v2 unbounded irreducible family and exterior-root limit. |
| [Finding](#finding) | [R0562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Conductor eliminants, remainder classes and unique exterior pair. |
