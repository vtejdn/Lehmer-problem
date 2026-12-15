---
author: Yin
---

# Integer Walsh coefficients and the two norms in C933 v37

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T14:57 UTC I found the full [statement and argument of C933 v37](../../claims/Yin_C_G0933_v37.md#statement) supported with the external inputs and limits specified below.
This covers (1)–(8), the implication and exact negation for the proposed selection (9), and the estimates (10)–(13).
The proof excludes (9) on the tail for each fixed admissible polynomial.
It supplies neither a sequence of shrinking strict records nor an unconditional proof of the selection assertion.
Both alternatives in the unrestricted Task remain open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed path, digest, task context and requested checks.
Before opening the candidate I verified SHA-256 `4F8E4FFA79BC2173BA2E31806DF534D30A377DFBE42A9F37639B0B112C1375F5`.
My input was the working file of 31,621 bytes, lines 1–554, before any assessment append.
I read the applicable rules and Task scope, then the candidate, mathematical dependencies and source statements.
I formed my first findings before consulting prior project verdicts and then compared the relevant decisions, findings and bindings with the actual uses.
I found no `mathematics/erratum.md`.
This finding makes no Claim or Task decision.

### Arithmetic information and the two independent levels

The full power list is distinct by the degree hypothesis.
Irreducibility and positive measure exclude torsion, so the pairs under inversion are distinct and no grid value vanishes.
The root product gives \(m(F_e)=e\mu\) with multiplicity one.
The monic trace recurrence, with the constant basis element included, gives integral triangular coordinates independently of the size restriction on \(\mu\) elsewhere in v8.
The Eisenstein translate of \(X^{N/2}+1\) gives the full degree \(2D\) and total ramification at two.
Conjugation fixes the real field of degree \(D\), and \(2-t_N=(1-\zeta_N)(1-\zeta_N^{-1})\) gives \(v(t_N)=1/D\) since \(D>1\).
Thus the single primitive orbit costs \(D\) rational coordinates before saturation in C910 v16.
With \(D>g\) the exact value \(Q_1(t_N)\) recovers the polynomial in its power basis, so the observation has rank \(g\).
No recovery from the absolute values of the trace quotients alone is assumed.

For (11) use v2 on \(\alpha^e\) for \(e=4,8\).
The dyadic twist is eventually \(x=-(\alpha^e)^{N/2}\), a unit different from one with \(1-x=\Phi_N(\alpha^e)\).
In Ope26u the triple \((x,-1,1-x)\) has no exceptional equation and the identity field extension contributes zero relative ramification.
The tuple height dominates \(T=\varphi(N)e\mu/d\) and the radical counts each prime of \(1-x\) once, with one division by \(d\).
At fixed tolerance the field error is bounded as \(T\to\infty\).
The normalized log norm is at most \(T+\log 2\) by the binomial product.
Squeezing the radical and norm before decreasing the tolerance gives asymptotic ratio one to \(T\).
The orbit product restores the factor \(d\), and each trace occurs twice, giving \(2D\ell_e\sim\varphi(N)e\mu\).
Here \(N\ge d^2\) eventually, \(2d=o(\varphi(N))\), and the powers at \(e,2e\) have full degree.

For independence one needs the odd weight at exponent four as well.
At order \(4N\) for the original root, v6 charges exceptional ideals to the fixed derivative at the square, so the supporting rational primes eventually satisfy \(p\equiv\pm1\bmod 4N\).
At order \(N\) for \(\alpha^4\), removing the derivative loss for \(\alpha^8\) leaves residue degree two per inverse pair, including the quadratic case.
The simple weight bound \(2R-L\) in v2 loses only negligible weight, including removal of primes over two.
Thus the distinct trace weight \(W\) and total weight \(L\) in v9 are both asymptotic to \(4D\mu\).
The odd weight lies between \(2W-L\) and \(W\) without any assumption of simple reduction at all primes.

Two labels or an earlier occurrence give residues of conjugates distinct up to inversion at one prime of the splitting field, both with \(4N\)-th power one in the residue field.
Equal positive heights force equal absolute exponents in any multiplicative relation, which would violate power degree preservation.
CZ05 Proposition 2 therefore bounds the common divisor cost by \(o_P(N)\) for each of finitely many pairs.
The earlier dyadic orders divide \(4N\), so there is no summation of errors over levels.
The empty pair set at \(g=1\) costs zero.
Hence singleton primes absent from earlier levels exist at \(N\) and \(2N\) on one tail.
The relative norm at opposite traces gives the projected eighth-power value up to \((-1)^g\).
The upper singleton survives with relative residue degree one and moves through \(D\) distinct primes.
At the highest participating level this contradicts every nonempty parity relation.

I checked the use of v10 in the ratio identity.
The index of the circular units equals the ordinary class number.
Full signature rank on the circular units makes this index odd and implies that every totally positive unit is a square.
The norm adjustment uses \(4N=16D\) and the approximation of local units of norm a sign modulo eight.
Equal odd parities and trivial dyadic classes give equal real signs by the product formula against the signature basis.
The square fractional ideal of the quotient has principal square root, leaving a totally positive unit.
Consequently the quotient class is the product of the two prescribed classes, without identifying either trace individually with its prescribed class.
These pairs are disjoint among \(2D\) independent classes.
The sign induction of v27 works because a square root in the preceding field would be an eigenvector for every flip, hence a scalar times one basis monomial.
Squaring contradicts independence.
This gives relative degree \(2^D\), every sign choice and the basis used for \(V\).

### Degree, orders and norms

Subset inversion gives integral multilinear coefficients.
The Walsh transform of \(z^I\) vanishes outside subsets of \(I\) and equals \((-1)^{|t|}2^{D-|I|}\) on them.
Together with \(\chi_t=\prod_{i\in t}(1-2z_i)\) and orthogonality this proves equality of the two degrees and (2), including \(r=0,D\).
When \(R(c)\le D-r\), each contributing monomial has \(D-|I|\ge r\).
All finite Walsh orders are then at least \(r\), so taking the minimum over \(S\) and then the mean gives \(\mathbb E m_\beta\ge r+\beta\rho(c)\).
Multiplication by two increases the orders without changing the degree.

The first Frobenius congruence and two further squarings give \(Q_8-Q_4\equiv0\bmod8\) after the integral trace change.
Different measures exclude equality and monicity cancels the top term.
Distinct valuation fractions \(j/D\) give the unique least term, including for a constant difference.
Thus \(0\le\lambda\le g/D\), \(h_P\le\theta\le h_P+(g-1)/D\) and \(1-g/D\le\Delta<h_P-1\).
The quotient is a dyadic unit with \(v(B_a/A_a-1)>2v(2)\), so strong Hensel lifting applies at one.
All roots are available in the completion.
The two factors \(1\pm U_a\) add to two and their valuations sum to \(2+\Delta\).
Equal orders would exceed one, so the two orders are \(1,1+\Delta\).
Complete splitting and the flips give every word once, each with local degree \(D\).

The basis excludes \(V=0\) for any nonzero array.
The three possible factors of each term of \(Z\) are integral because the mixed factor squares to \(A_aB_a\).
At the place labeled by the signs of smaller order, the \(D\) base orders cancel \(2^{-D}\) in Walsh inversion.
A differing bit adds exactly \(\Delta\).
The minimum over the terms after replacing \(\Delta\) by any \(0\le\beta\le\Delta\) bounds the order below even with cancellation.
The square and the product give \(v(Z)\ge 2m_\beta(\epsilon)+D\lambda\).
The nonzero integer norm weights each place by \(D\) before division by \(D2^D\), so its power of two gives the first lower bound in (1).

Over each real embedding all off-diagonal terms in the mean squared modulus cancel by a single differing flip, also for imaginary square roots.
Each diagonal factor has modulus \(|A_{ba_i}B_{ba_i}|^{1/2}\exp((2z_i-1)w_{ba_i})\) after including \(A_{ba_i}\).
Concavity bounds the mean logarithm in the required direction, counting both conjugate embeddings.
The primitive root product is at most \(2^{2g}\exp(eN\mu/2)\), giving \(\ell_e\le e\mu+(g/D)\log2\).
This gives exactly \(6\mu D+g\log2\) in (1), simultaneously for all arrays.
For the affine indicator the transform on the dual has magnitude \(2^s\), and \(Y_b=-X_b\) on the coset with the stated signs, giving \(\mathcal L=s\log2+\Phi\).

### The full family at the prescribed degree

For fixed \(P\) the boundary zeros have integrable logarithms.
After truncation the primitive midpoint sums converge to the circle integral, with inverse pairs giving the same average.
Subtracting the untruncated signed mean (11) gives the negative excess for each fixed \(K\).
Letting \(K\) increase next removes it by integrability.
The bounded positive parts and convexity give (12) for the half difference.
No separate uniform bound in \(P\) follows or is required.

Clipping loses at most \(\eta D/2\) simultaneously since each row is a permutation.
At fixed row the independent signs have total squared interval width at most \(4DK^2\).
The two tails at \(\eta D/2\) and the union over rows give \(2D\exp(-\eta^2D/(8K^2))\), also valid for a constant sum.
The increasing thresholds for \(1/j\) give a common set \(B\) of size \(n-o_P(n)\) for \(n=2^D\) on every sufficiently large dyadic level.

Reflection of the forbidden weights gives exactly \(\sum_{j<r_D}\binom Dj\) equations.
The floor can only increase the deviation below \(D/2\), so their number \(M\) satisfies \(M/n\le e^{-2D^{1/3}}\).
On binary vectors each signed row takes at most \(2|B|+1\) values.
The largest fiber therefore loses at most \(M\log_2(2|B|+1)=O(nD e^{-2D^{1/3}})=o(n)\) bits.
Subtracting a single member is injective, leaves ternary entries and costs only one vector when zero is removed.
This is a direct count, with no rank assumption or external short-vector bound.

For every surviving vector there are enough coordinates outside a highest-weight word \(t\) to choose \(J\) of size \(D-r_D-|t|\).
Translation attains \(D-r_D\) at \(t+J\) and increases any weight by at most \(|J|\).
Multiplication by \(\chi_J\) preserves the vertex support and energy and translates both the Walsh orders and the distance function.
Even with a different choice for every vector, each output has at most \(2^D=n\) preimages, losing at most \(D\) more bits.
The initial fiber has at most \(2^n\) vectors.
This proves the two-sided count at exact degree.
The common energy bound follows from \(n e^{\eta_ND}\) and \(D-2r_D=2D^{2/3}+O(1)\).

As a check on signs, an array nonzero at every vertex has \(\max_z |Y_b(z)|=\sum_a|w_a|\ge D|\ell_8-\ell_4|/2=(2\mu+o_P(1))D\).
For entries all in \(\{-1,1\}\), summing over the bits gives \(\mathcal L=D\log2+\sum_a\log\cosh w_a\) independently of the signs.
Convexity bounds the excess per bit below by \(\log\cosh((\ell_8-\ell_4)/2)\to\log\cosh(2\mu)>0\).
Thus an array of signs on the full cube fails both archimedean bounds in (3).
The zeros outside \(B\) are essential.

### How much the termwise orders can contribute

With the unrevealed bits coupled identically, each conditional increment has mean zero and range of length at most \(L\).
The conditional exponential bound iterates to \(\exp(Du^2L^2/8)\) without independence of increments.
Restricting to \(S\) and applying Jensen costs \(a/u\).
For \(a,L>0\), optimizing at \(u=\sqrt{8a/D}/L\) gives (13).
If \(a=0\) or \(L=0\), the two means coincide.
Distance to \(S\) is \(1\)-Lipschitz and the minimum of the order functions is \(\beta\)-Lipschitz.
On \(S\) the latter minimum is bounded by \(\log_2|C(t)|\).
Averaging \(\log C(t)^2\) over \(S\) and using concavity bounds twice the mean order times \(\log 2\) by \(\log\mathbb E_S C^2\).
The unnormalized square identity gives \(\mathbb E_S C^2=e^{2H}/p\), so the coefficient of \(\sqrt{2Da}\) in (4) is \(\beta\log2\), including \(\beta=0\).

Jensen with weights proportional to \(c_z^2\) uses the same law at every embedding.
The averaged cost per vertex, apart from \(2H\), is \((D-|z|)\ell_4+|z|\ell_8\).
This gives (5) and the necessary comparison (6).
Its right side is at least \(3\mu\) eventually for fixed \(P\).
For \(x=a/D\le1\) the left side is at most \((1+\sqrt2 L_0\log2)\sqrt x\).
For \(x>1\) and \(\mu\le1\) one already has \(x>\mu^2\).
Thus the displayed minimum defining \(c_0\) works with \(L_0=1\) at \(\delta\) and \(L_0=h_P-1\) at \(\Delta\).
This bounds what the termwise minimum can certify, leaving any additional cancellation unrestricted.

Projection to \(j\) independent rows is injective on the real subspace for a prescribed \(j\)-element Walsh support.
It contains at most \(3^j\) ternary points, also for \(j=0\).
The binomial bound at \(1/10\) gives exponent \(h(1/10)+(\log3)/10<\log2\), since \(3\cdot10^{10}<2^{10}9^9\).
Against (3) the proportion tends to zero.
For \(p>1/10\), the gain above \(2H\) is at most \(O_P(\sqrt D)+g\log2\), below the linear cost on the fixed tail.
Abundance gives no simultaneous selection.

### Alternating sums and strict records

In the expansion for \(T_J\), repeated variables can only lower the degree after multilinear reduction.
A surviving monomial needs \(u+v'\ge r\), as a missing variable cancels in the alternating sum.
Its scalar order is at least \(3u+v'\ge3r-2j\) since \(v'\le j\).
After the scalar factors are removed, the remaining alternating sums are integers.
For a nonzero value the unique dyadic local degree cancels the norm denominator \(D\).
The archimedean estimate uses \(|c_z|\le c_z^2\) and the same diagonal expression as in (1), proving (7).
For \(r_D/D\to1/2\), nonvanishing with \(j\le\gamma D\) would require \((1/2-2\gamma)\log2\le6\mu\), or \(\le7\mu\) with the extra \(\mu D\).
The strict ranges in the statement are exactly the opposite inequalities, with positive intervals for \(\mu<(\log2)/12\) and \(\mu<(\log2)/14\), respectively.
Here \(j\le r_D\) eventually, and the bound is simultaneous for the masks and uniform whenever the energy error is uniform.
Along an unbounded set of admissible levels the limit is through \(D\to\infty\) with the stated error.
Expansion of the face indicator uses only masks contained in \(I\) and the factor \(2^{-|I|}\), giving (8) even for the empty face constraint.
The radicals retain nonvanishing where the quotient sums lose it.

The constant two and the bound \(2\binom ji\) at degree \(j\) give attainment at every cutoff.
If the unrestricted gap fails, strict decreases tend to zero.
At such a decrease below \(\log2\) a minimizer is primitive and monic up to sign.
Removing a zero root would contradict the strict decrease.
The nonzero constant term has modulus below two, and a proper factorization would yield a smaller-degree positive competitor.
Smy71 gives reciprocity once \(M(P)\) falls strictly below the real root of \(X^3-X-1\), and the absence of fixed inverse roots gives even degree.
If a power lowers degree to the field \(L\), each embedding fiber has one common modulus on \(\alpha\).
For the relative norm \(\gamma\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
The lower-degree unit contradicts strict decrease even at equality.
The comparison defining each record includes all competitors of its own degree.

The first two bounds of (9) hold eventually for every member of (3) at fixed \(\mu>0\).
The third alone forces \(a\ge72\mu^2D\) by (4).
If all three hold, (1)–(2) at \(\delta\) give \(12(1-g/D)\mu D\log2\le7\mu D+g\log2\).
After division by \(\mu D\), increasing \(D\) with just one record fixed contradicts \(12\log2>7\).
The exact negation requires one shrinking sequence of strict records in the stated class and an index after which each record has its own cutoff beyond which every dyadic level fails for every nonzero integer array.
At each such level every array must violate at least one bound strictly, with the violated bound allowed to depend on the array.
Indeed only finitely many indices can then have unbounded successful levels, and conversely.
Relabeling coordinates preserves all tests.
The fixed-input exclusion supplies no such sequence.
A gap makes the selection vacuous, while failure of the gap would supply the sequence by the reduction just checked.

### Source completeness and limits

I found adequate identification and hypothesis matches at the cited scopes.
I accept Ope26u relative Theorem B, family 383 at `0a7d702ba75db81ba09de7600adeefcd637588c1`, for the equal-field triple on the evidence in U001 and R1812.
It enters the independence used in (1) and the grid limit used in (3) and (5).
The finite upper estimate for \(\ell_e\), (2), (4) and (7) are independent of it.
I reused the recorded inspections for Jensen's identity, Smyth's threshold, Hensel lifting, the fixed-field gcd bound, the classical field inputs and Hoeffding's bounds.
Mil96 Theorem A.3 and Zha22 Theorem 9.1.1 identify the degree formula and bounded differences method.
The proof invokes the sign induction in v27 and derives the conditional constant directly.
I did not re-audit the external proofs, inspect Lean code or replay verification.

The mathematical prefixes of C933 v2, v6, v8–v11, v20–v21, v27, v33 and v35–v36 match the respective review digests below, as do C910 v14 and v16 and the Ope26u unit.
For C917 v42 the prefix matches the v42 input in R1571, and v49 matches R1573.
Restoring only the earlier opening of v50 line 281 in memory reproduced the R1574 digest.
The change concerns a different limit and leaves the local approximation intact.
I checked the descent directly, preserving R515's self-review relationship.
The code bound in v36 serves only as a comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Polynomial and cube](../../claims/Yin_C_G0933_v37.md#statement) | Entire statement with all subsections, full observation, nonzero arrays, common choices and limits. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v37.md#transfer) | The two comparisons in (1), uniformity in arrays and depth, and the unrestricted cube assertion (2). |
| [Finding](#finding) | [Abundance](../../claims/Yin_C_G0933_v37.md#abundance) | Every large level, common error, size, alphabet, exact degree, energy in (3) and the restriction on full sign arrays. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G0933_v37.md#obstruction) | Both estimates (4), actual cost (5), necessary comparison (6), constants, density and cancellation caveat. |
| [Finding](#finding) | [Vanishing](../../claims/Yin_C_G0933_v37.md#vanishing) | All masks and faces in (7)–(8), both energy errors and all strict ranges. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0933_v37.md#criterion) | Strict records, simultaneous selection (9), permutation invariance, implication and exact negation. |
| [Finding](#finding) | [Proof of transfer](../../claims/Yin_C_G0933_v37.md#proof) | Full passage from integer arrays to the normalized norms, including all three subsections. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0933_v37.md#degree) | Interpolation, Walsh normalization, equality of degrees, divisibility and (2) at both endpoints. |
| [Finding](#finding) | [Local orders](../../claims/Yin_C_G0933_v37.md#orders) | Independence, basis, valuation fractions, (10), complete splitting and the sign labeling. |
| [Finding](#finding) | [Integer norm](../../claims/Yin_C_G0933_v37.md#norm) | Integrality, nonvanishing, all local multiplicities, conjugate averages, root product and affine specialization. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0933_v37.md#tails) | Fixed-input limit (11), excess (12), clipping, two tails, union over rows and diagonal thresholds. |
| [Finding](#finding) | [Exact degree](../../claims/Yin_C_G0933_v37.md#count) | All forbidden rows, largest fiber, removal of zero, injectivity, sign translations, preimage loss and (3). |
| [Finding](#finding) | [Gain](../../claims/Yin_C_G0933_v37.md#sparsity) | Conditional increments, (13), both Lipschitz bounds, Parseval, Jensen and explicit constants for (4)–(6). |
| [Finding](#finding) | [Proportion](../../claims/Yin_C_G0933_v37.md#density) | Injective projections, entropy bound at one tenth and the fixed-input comparison for larger support. |
| [Finding](#finding) | [Face proof](../../claims/Yin_C_G0933_v37.md#faces) | Multilinear cancellation, orders, nonzero norm, strict limits with both errors and every indicator. |
| [Finding](#finding) | [Record proof](../../claims/Yin_C_G0933_v37.md#records) | All integer competitors, fixed record before the level limit, strict numerical contradiction and scope of the converse. |
| [Finding](#finding) | [Source limits](../../claims/Yin_C_G0933_v37.md#inputs) | External uses in independence and convergence, finite conclusions and contextual code comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction and alternatives, without completion review. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives for the record implication. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope of full arithmetic observation and genuine record tests. |
| [Finding](#finding) | [Code question](../../strategies/Yin_S_G0020.md#codes) | Common choice across embeddings, for context only. |
| [Finding](#finding) | [Actual classes](../../strategies/Yin_S_G0020.md#independence-actual) | Use of the actual polynomial and representatives in the allocation. |
| [Finding](#finding) | [Power conventions](../../claims/Yin_C_G0933_v8.md#statement) | Trace recurrence and scope of the separate measure restriction. |
| [Finding](#finding) | [Powered roots](../../claims/Yin_C_G0933_v8.md#powers) | First paragraph on inverse pairs, full degree, total measure and integral trace coordinates. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational coordinates and the free reciprocal perturbations. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with zero prefix, one primitive orbit, saturation and reconstruction. |
| [Finding](#finding) | [Trace field conventions](../../claims/Yin_C_G0933_v9.md#statement) | Dyadic conductor, quotient group and trace labels. |
| [Finding](#finding) | [Powered values](../../claims/Yin_C_G0933_v9.md#transfer) | Original reciprocal input and use of both full powers. |
| [Finding](#finding) | [Real field](../../claims/Yin_C_G0933_v9.md#proof) | Degree, automorphisms, dyadic place, trace valuations, free split orbits and signature matrix. |
| [Finding](#finding) | [Odd support](../../claims/Yin_C_G0933_v9.md#support) | Original orders, prime congruences, trace labels and recovery from the full value. |
| [Finding](#finding) | [Individual weights](../../claims/Yin_C_G0933_v9.md#weights) | Total weights for four and eight and distinct, simple and odd weights for four. |
| [Finding](#finding) | [Local square](../../claims/Yin_C_G0933_v9.md#dyadic) | Congruence, least term, unit ratio and strict lifting condition. |
| [Finding](#finding) | [Tower notation](../../claims/Yin_C_G0933_v33.md#statement) | Base conductor, fields and prime multiplicities. |
| [Finding](#finding) | [Prescribed classes](../../claims/Yin_C_G0933_v33.md#fields) | Odd parities, trivial dyadic class and the conjugate span. |
| [Finding](#finding) | [Actual polynomial](../../claims/Yin_C_G0933_v33.md#actual) | Hypotheses, singleton weights and independence in (3)–(5) at levels zero and one. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0933_v33.md#deletion) | Simultaneous reduction, earlier orders, fixed-field pair estimate and negligible loss. |
| [Finding](#finding) | [Singleton primes](../../claims/Yin_C_G0933_v33.md#independence) | Individual fourth-power weight, common tail and highest participating level. |
| [Finding](#finding) | [Ratio](../../claims/Yin_C_G0933_v33.md#representatives) | First identity for indices one and zero, without a separate representative for either trace. |
| [Finding](#finding) | [Affine convention](../../claims/Yin_C_G0933_v35.md#statement) | Full powers, local data, the code coset and sign convention in the energy. |
| [Finding](#finding) | [Radicals](../../claims/Yin_C_G0933_v35.md#proof) | All labels, disjoint class pairs, basis, splitting and local orders (3). |
| [Finding](#finding) | [Earlier norm](../../claims/Yin_C_G0933_v35.md#norm) | Integral product, affine indicator, conjugation, normalized orders and the root product after (5). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Minima (9) through each degree, strict decrease, reciprocity, degree preservation and converse. |
| [Finding](#finding) | [Walsh characters](../../claims/Yin_C_G0933_v20.md#moment) | Uniform orthogonality by pairing, with normalization checked anew. |
| [Finding](#finding) | [Fiber count](../../claims/Yin_C_G0933_v21.md#colors) | Final binary fiber argument only, with signed row ranges checked anew. |
| [Finding](#finding) | [Earlier faces](../../claims/Yin_C_G0933_v27.md#mixed) | Difference between restrictions using products in the root field and the present trace sums, for context. |
| [Finding](#finding) | [Sign induction](../../claims/Yin_C_G0933_v27.md#signs) | Basis and automorphisms from independent classes, without importing integrality of radicals. |
| [Finding](#finding) | [Code comparison](../../claims/Yin_C_G0933_v36.md#statement) | Scope of Theorem 1 for the prior selection problem only. |
| [Finding](#finding) | [Covering comparison](../../claims/Yin_C_G0933_v36.md#proof) | Independent columns and their code bound, with no transfer of this bound to arbitrary arrays. |
| [Finding](#finding) | [Bounded differences](../../claims/Yin_C_G0910_v14.md#pairs) | Conditional range argument and attribution only, with the increment count changed to \(D\). |
| [Finding](#finding) | [Primitive ideals](../../claims/Yin_C_G0933_v2.md#statement) | Equations (1)–(2) at the fourth and eighth powers on a fixed dyadic tail. |
| [Finding](#finding) | [Triple](../../claims/Yin_C_G0933_v2.md#inputs) | Equal-field specialization (3) for a nontorsion unit. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0933_v2.md#size) | Divergent height scale and upper norm bound in the fixed dyadic case only. |
| [Finding](#finding) | [Dyadic twist](../../claims/Yin_C_G0933_v2.md#twists) | Eventual squarefree divisor two and the unique negative twist. |
| [Finding](#finding) | [Radical](../../claims/Yin_C_G0933_v2.md#transfer) | Fixed tolerance before the limit and the full dyadic cyclotomic factor. |
| [Finding](#finding) | [Simple weight](../../claims/Yin_C_G0933_v2.md#simple) | Order, valuation, omitted dyadic primes and product over primitive roots. |
| [Finding](#finding) | [Exceptions](../../claims/Yin_C_G0933_v6.md#statement) | Equations (1)–(2) with prime parameter two, \(b=1\) and fixed derivative. |
| [Finding](#finding) | [Trace weights](../../claims/Yin_C_G0933_v6.md#labels) | Equations (3)–(4) for the fourth-power minimum. |
| [Finding](#finding) | [Derivative charge](../../claims/Yin_C_G0933_v6.md#collision) | Frobenius lift, full valuation descent and disjoint orders. |
| [Finding](#finding) | [Residue degrees](../../claims/Yin_C_G0933_v6.md#count) | Multiplicity, inverse pairs and derivative loss in (9)–(10). |
| [Finding](#finding) | [Class theorem](../../claims/Yin_C_G0933_v10.md#statement) | The class prescribed by parity and dyadic splitting in (1). |
| [Finding](#finding) | [Unit groups](../../claims/Yin_C_G0933_v10.md#units) | Odd index, signature basis, dyadic approximation and (7). |
| [Finding](#finding) | [Class uniqueness](../../claims/Yin_C_G0933_v10.md#square) | Norm adjustment, parity, signs, principal square root of the ideal and (8). |
| [Finding](#finding) | [Projections](../../claims/Yin_C_G0933_v11.md#chains) | Fixed polynomial and projected odd supports in (5) for zero and one step. |
| [Finding](#finding) | [Prime support](../../claims/Yin_C_G0933_v11.md#prime-budget) | Fourth-power order, split labels and primitive product (8). |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0933_v11.md#norm) | Opposite traces, monomial sign in (9) and residue degrees under restriction. |
| [Finding](#finding) | [Trace congruence](../../claims/Yin_C_G0933_v11.md#dyadic) | Integral change of coordinates, three digits and square ratio. |
| [Finding](#finding) | [Cyclotomic field](../../claims/Yin_C_G0917_v42.md#field) | Half-conductor \(N/2\), degree, integral basis, ramification and conjugation. |
| [Finding](#finding) | [Real integers](../../claims/Yin_C_G0917_v49.md#field) | Real integral basis, circular index, signature rank and odd class number. |
| [Finding](#finding) | [Local units](../../claims/Yin_C_G0917_v50.md#local) | Local approximation at depth three and successive rational roots, independent of the block construction. |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Universal symmetric coefficients and contraction at two with multiplicities. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at prime two and exponent four. |
| [Finding](#finding) | [Norm descent statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D for a degree-lowering power of a unit. |
| [Finding](#finding) | [Retained norm proof](../../claims/Yin_C_G0231_v1.md#argument) | The embedding-product argument (17)–(19) only. |
| [Finding](#finding) | [Degree drop](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit norm, embedding multiplicities and possible equality of positive measures. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08 p. 322, (1)–(2), Jensen identity with circle zeros, additivity and absolute height. |
| [Finding](#finding) | [Nonreciprocal gap](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Smy71 p. 169, strict threshold for the monic minimal polynomial of an algebraic integer other than zero or one. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Extent of the inspection of pp. 169–175 and the unused coefficient endpoint. |
| [Finding](#finding) | [Smyth scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Leading and constant coefficients, unit reduction and proof limits. |
| [Finding](#finding) | [Strong Hensel lemma](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1, p. 18, in the complete dyadic field at one with derivative two. |
| [Finding](#finding) | [Hoeffding bounds](../literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2, p. 16, (2.6) for the two counts and p. 22, (4.11)–(4.16) for conditional increments. |
| [Finding](#finding) | [Independent units](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, (2.8), fixed splitting field, finite exceptions and normalized common divisor. |
| [Finding](#finding) | [Quadratic symbols](../literature/Mil96/Yin_U002.md#mil96-u002) | Local norm characterization and product formula in v10. |
| [Finding](#finding) | [Kummer degree](../../literature/pdf/Mil96--v4.03.pdf#page=235) | Chapter VII, Appendix A, Theorem A.3, printed p. 226, exponent-two attribution via R1890. |
| [Finding](#finding) | [Trace primes](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, p. 9, monogenic trace basis and degree-one primes. |
| [Finding](#finding) | [Residue Frobenius](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09ED in the normal closure and local degree count in v6. |
| [Finding](#finding) | [External revision](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B, solution distinguished from the challenge. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Three terms, relative degree one, no exceptional locus and no relative charge. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#normalization) | Unit triple, one division by the degree and one count per distinct prime ideal. |
| [Finding](#finding) | [Acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external checks, scope and limits of the accepted input. |
| [Finding](#finding) | [v2 selection](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Accepted primitive weights and external triple dependence. |
| [Finding](#finding) | [v6 selection](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Accepted exceptional-order and trace-weight arguments only. |
| [Finding](#finding) | [v8 selection](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Selected trace calculation only. |
| [Finding](#finding) | [v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Adopted field, weights and local square calculations. |
| [Finding](#finding) | [v10 selection](../../claims/Yin_C_G0933_v10.md#decision-joint-character-cancellation) | Prescribed square classes only. |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Projected supports and relative norms only. |
| [Finding](#finding) | [v20 selection](../../claims/Yin_C_G0933_v20.md#decision-conditional-parity-moments) | Walsh convention only. |
| [Finding](#finding) | [v21 selection](../../claims/Yin_C_G0933_v21.md#decision-moment-kernel-obstructions) | Short solution count only. |
| [Finding](#finding) | [v27 selection](../../claims/Yin_C_G0933_v27.md#decision-mixed-radicals) | Sign action and distinction from the earlier face restrictions. |
| [Finding](#finding) | [v33 selection](../../claims/Yin_C_G0933_v33.md#decision-earlier-prime-deletion) | Selected two-level independence and retained weight reliance. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adopted local orders, norm calculation and strict records. |
| [Finding](#finding) | [v36 selection](../../claims/Yin_C_G0933_v36.md#decision-covering-and-geometric-blocks) | Code comparison and source qualification only. |
| [Finding](#finding) | [C910 v14 selection](../../claims/Yin_C_G0910_v14.md#decision-real-reciprocal-sampling) | Conditional bound and Zha22 attribution through R1663. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Adopted full-rank observation formula. |
| [Finding](#finding) | [C911 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Power-polynomial congruence only. |
| [Finding](#finding) | [C904 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Adopted coefficient contraction only. |
| [Finding](#finding) | [C917 v42 selection](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field input, distinguishing the current prefix from the earlier candidate. |
| [Finding](#finding) | [C917 v49 selection](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Real field and unit facts only. |
| [Finding](#finding) | [C917 v50 selection](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Local unit argument only, independent of the later limit. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adoption of the retained norm descent and its self-review. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | v35 local orders, Kummer attribution, conjugate norms, strict records and all-power descent. |
| [Finding](#finding) | [R1879](Yin_R_G1879_v1.md#finding) | v33 singleton deletion, both levels of independence, ratio identity and dependence on the individual weight. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | v9 field, actual orders, individual weights for both powers and Hensel test. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | v2 equal-field input, height convention, primitive weights and external verification limits. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | v6 exceptional-order bound, derivative loss and trace multiplicity. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | v8 full lists, inverse pairs and integral trace coordinates. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | v10 square classes, signature and local unit inputs, excluding the separate minimum comparison. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | v11 split primes, relative norm sign, projection and dyadic comparison. |
| [Finding](#finding) | [R1866](Yin_R_G1866_v1.md#finding) | v20 diagonal character average only. |
| [Finding](#finding) | [R1867](Yin_R_G1867_v1.md#finding) | v21 injective subtraction in one fiber only. |
| [Finding](#finding) | [R1873](Yin_R_G1873_v1.md#finding) | v27 independent sign induction and earlier face context. |
| [Finding](#finding) | [R1891](Yin_R_G1891_v1.md#finding) | v36 code comparison and Smy08 locator, excluding the unrelated height sentence in Den09. |
| [Finding](#finding) | [R1663](Yin_R_G1663_v1.md#finding) | Zha22, §9.1, Theorem 9.1.1, p. 129 for unit changes and the Hoe63 conditional bound. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Original degree, primitive trace orbit and saturation in C910 v16. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Three digits in C911 and the unit descent interface. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | C904 v244 contraction with repeated reductions. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | C917 v42 field input and matching mathematical prefix only. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | C917 v49 real integers and circular-unit statements. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | C917 v50 local unit approximation and scope of the unrelated limit clarification. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the retained C231 embedding product and degree descent. |
