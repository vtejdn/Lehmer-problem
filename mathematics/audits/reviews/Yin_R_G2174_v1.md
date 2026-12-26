---
author: Yin
---

# Independent review of the uniform coefficient estimate in C0917 v237

## Finding

**I find the proof of (A) complete for the stated fixed \(r,S\), including arbitrary \(b\) and nonintegral Taylor coefficients of \(G\).**
I also find the approximation and representation lemmas valid as stated, and the unequal-contact example and arithmetic consequences correct.
The proof gives no numerical value for the implicit constant.
The exclusion of sparse equations on the specified shrinking families supplies no construction of those equations and gives no verdict on the unrestricted Lehmer problem.

At 2026-12-26T14:22 UTC I made this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I had no role in developing or repairing the proof.
I checked the entire working [candidate](../../claims/Yin_C_G0917_v237.md#statement), lines 1–874, 57,830 bytes, SHA-256 `7F49DBAF3A21B70480204CAF7838E77263EF084ECDBB0C99595CCFE6B8A4436F`.
I formed my initial findings from the candidate and the mathematical statements and arguments at the cited interfaces, including the measure and Jensen formulas in the two source units.
Only then did I check the selected input decisions, the remaining source evidence and the earlier review findings.
I used no development dialogue, author defense or alternative research materials.
This is a mathematical review of that intermediate proof, with the fixed input coverage described below.

### Approximation and the choice of rank

The conclusion of (1) is uniform for each fixed triple \(s,d,L\), over complex coefficients with the indicated size and normalization.
If any triple fails, one can choose a sequence with \(\log(1+|c|)/J\to\infty\) and then minimize the dimension of the rational span of \(q,e_1,\ldots,e_s\) among such sequences over **all** fixed triples.
Every infinite subsequence still witnesses failure.
A bound with a finite constant particular to one such subsequence suffices to contradict it since \(J\ge1\).
At order zero the geometric root bound \(1+e^J\), the normalized rational coefficients and \(B(0)=1\) already give \(e^{O(J)}\).
Thus the original \(q\) can be taken positive and contributes a nonzero vector modulo eventual equality.

I checked the split at \(e_i/q\to0\) after taking limits in the extended half-line.
There is a common \(\delta>0\) for the finitely many remaining ratios, including those tending to infinity.
An omitted homogeneous degree \(a\) with \(a\delta>1\) gives order strictly greater than \(q\).
The coefficients in the small variables are regular, so they cannot lower this order.
For the expansion, monic division gives the power basis even for reducible \(P_0\).
At \(x=0\) evaluation at its distinct roots identifies multiplication by \(P_{0,W}\) with a diagonal matrix of derivatives.
Its determinant is the signed discriminant.
Clearing normalized denominators and applying the adjugate therefore costs at most \(e^J\) for the additional constant inverse.
At each retained homogeneous degree the same matrix solves for the next root coefficient, and expansions of the rational inputs only invert polynomials with constant term one.
These finitely many operations preserve bounded degree and size \(e^{O(J)}\).
Evaluation on the selected branch respects the recurrence even when it has a kernel.
This proves (2) also for coincident substitutions, without any common radius of convergence.

### The normalized annihilator

On a shifted power-basis column the product rule gives \(\delta_x+\rho_\ell\mathrm{Id}+\mathcal M\).
Differentiating \(P_0(x,Y_0)=0\) gives exactly the minus sign and inverse in the candidate.
Each coefficient of \(\delta_x P_0\) is in \(I=(x_1,\ldots,x_{s_x})\), so the entire connection matrix vanishes at zero.
This last property makes the action on every homogeneous layer scalar on each monomial in each block, even with repeated eigenvalues.

I checked the local proofs of finite generation and (4).
Projecting to one coordinate reduces the submodule assertion to an ideal and a smaller free module.
Aligning leading terms gives the leading-coefficient ideal, and cancellation at or above the maximum chosen degree leaves a submodule in the finitely many lower coefficients.
This includes maximum degree zero.
Contraction and extension of ideals justify localization.
In the graded proof the ambient module is exactly the free module over the Rees algebra on the **degree-zero** basis.
The intersection in each degree defines a graded submodule because multiplication by \(I^j\) advances the filtration by \(j\) and preserves \(U\).
Above the largest degree of a finite homogeneous generating set, each multiplier contributing in that degree has its coefficient in \(I\).
This gives (4) and avoids the positive-degree generator issue in Mustață's Remark 4.21.

Both \(j_0\) and \(h\) are chosen in a single ring with formal parameters before any specialization.
The filtered operator need not be linear over that ring.
For \(|\beta|=a'\) and \(u\in\mathscr A\) we have \(x^\beta u\equiv x^\beta u(0)\pmod{I^{a'+1}}\) since the inverted polynomials equal one at zero.
The derivation kills \(u(0)\), leaving eigenvalue \(\rho_\ell+\omega\cdot\beta\) in block \(\ell\).
Thus the factors for that layer in (5) kill its entire image, and successive layers give membership in \(I^h\).
The factors commute since their parameters are constants of the derivation.
The same vector is a linear combination of iterates, hence lies in \(IU\) by (4).
Writing it in the first \(j_0+1\) iterates gives coefficients in \(I\) even if some specialized iterates later become dependent.
Only the prescribed product of denominators was inverted.
Clearing it on the left preserves constant term one for the clearing factor, and the correction coefficients vanish at zero.
Each resulting coefficient is a fixed polynomial in the parameters and \(x\).
The shift ratios are in \([0,1]\), the small exponent ratios tend to zero and the remaining parameters have size \(e^{O(J)}\).
Thus both the degree bound and the constant in the logarithmic size bound for the operator are independent of the sequence index.
In particular
\[
 |p_*(1)|\longrightarrow
 \prod_{|\beta|<h}\prod_{\ell\in I_0}(1-\lim\rho_\ell)>0 .
\]
This check rules out a loss from nearly equal shifts or from a small specialized minor.
When there are no small variables only the degree-zero multi-index occurs, and for empty \(I_0\) the identity works.

### Descent after the change of radius

On \(t^q\) the normalized Euler operator has eigenvalue one, and it preserves all order ideals.
Left multiplication by the coefficients in (3) therefore gives the multiplier \(p_*(1)\) on a discrepancy of order \(q\).
Dilation by \(e^{-1/q}\) contributes the further factor \(e^{-1}\).
Cauchy's estimate uses \(q(1-e^{-1/q})\ge1-e^{-1}\), so all fixed normalized derivatives are bounded by \(e^{O(J)}\) on the dilated disk.
The numerator recurrence in the candidate has the factor \(j+1\) from differentiating \(B^{-j-1}\).
It gives the required bounds over the common denominator \(B(\lambda t)^{k+1}\) without division by a lower bound for \(|B|\).
If \(I_1\) is empty, the normalized denominator preserves the first coefficient and the numerator bound suffices.

Otherwise the differentiated terms in \(I_1\) retain their shifts, with normalized rational coefficients after monic reduction.
Dilation multiplies variables and shifted terms by constants of modulus at most one and leaves \(P_0(0,W)\) unchanged.
For the least remaining shift \(m\), the numerator vanishes below \(m\).
On each circle of radius \(a<1\) division by \(t^m\) costs at most \(a^{-m}\), and one sends \(a\uparrow1\) at each individual index.
There is no loss depending on \(m\).
The retained sum divided by that same power suffices modulo \(t^{q-m+1}\).
Each positive shift difference can be inserted as a new variable multiplying a coefficient of the same power basis, with the dilated defining polynomial independent of these variables.

After fixing the minimizing index and the zero differences, the new exponents are the small \(e_i\) and the positive \(m_\ell-m\), with new order \(q'=q-m\).
All belong to the restriction of the old rational span and have ratio tending to zero **relative to the old \(q\)**.
They lie in a proper linear subspace because the old \(q\) has ratio one, even if some other ratios in that span have no finite limit.
Restriction cannot raise rank.
This argument needs neither \(q'\) bounded nor the small exponents to be small compared with \(q'\).
The new size parameter can be \(C J\) for one fixed \(C\), and the multiplier \(e^{-1}p_*(1)\) is bounded away from zero.
The resulting sequence still witnesses failure, contradicting minimality or the order-zero estimate.

### Scalar sizes, the two subsequences and the valuation

I checked the scalar argument with equations of varying degree and with zero entries.
Removing zero roots before reversal bounds every nonzero scalar and its inverse.
The products over independent root lists are separately symmetric, including multiplicities.
Successive cancellation of the largest monomial by the products of elementary symmetric functions terminates in bounded total degree and uses integer coefficients.
Thus bounded powers of the leading coefficients clear all denominators, and both degrees and logarithmic coefficient sizes have the required bounds.
For adjoining a root, a nonzero coefficient at that index has a list containing no zero, so every polynomial factor in the second product is nonzero.
A missing root or a reciprocal assigned zero is covered by the equation \(Z=0\).
These estimates apply to each fixed finite expression, with no bound needed simultaneously for the countable union.

Each round of scalar closure adds countably many finite expressions and root lists, so the union remains countable.
The first diagonal choice stabilizes scalar equalities and both sign and integrality for every rational combination of the labeled exponents, \(q\) and one.
Nested infinite subsets with constant test outcomes give a diagonal subsequence settling each fixed test on a tail.
The scalar root lists factor each fixed nonconstant polynomial over \(k\) on a tail where its degree has stabilized.
Each nonzero class is eventually nonzero and has the recorded reciprocal as inverse, giving an algebraically closed field of characteristic zero.
Signs of differences order \(\Gamma\), and distinct monomials with nonzero scalar coefficients have a unique least term eventually.
This gives an embedded countable fraction field, with value group \(\Gamma\).
Dividing by the entire initial monomial of the denominator gives the asserted normalized representation for every member of \(\mathcal O_0\).

The second diagonal choice can be made because there are only countably many expressions in the finitely many root labels and this field, and countably many candidate orders in \(\Gamma\).
It preserves every first-stage distinction.
The zero tests make nonzero classes invertible on a tail, and the coordinatewise factorization exhibits a finite splitting field even if labels repeat.
For \(a\ne0\) in this field, a polynomial relation forces two terms of minimum order at every sufficiently late index.
One of the finitely many possible slopes in the candidate occurs infinitely often.
Its integrality there forces eventual integrality by the first diagonal choice, so it was among the order tests of the second, which now give eventual equality.
This proves \(v(E^\times)=\Gamma\), with the valuation laws inherited on finite common tails.
Scaling a relation for an integral element by the inverse monomial of the least coefficient value leaves a nonzero reduction over \(k\).
Algebraic closure forces the residue into \(k\), and positive value of the difference from that residue identifies the actual constant coefficients eventually.
No common index for all expressions is assumed.

### Separation and logarithmic differentiation

In the tower of root adjunctions the minimal polynomial at each step divides \(H\) and is separable by characteristic zero.
Each prior embedding carries it to a split polynomial with precisely its degree in distinct roots.
Counting extensions and using finite dimensionality gives the claimed number of automorphisms.
Repeating over their fixed field gives the same count and hence fixed field \(F_0\).
This also checks the use of the splitting-field facts attributed to Milne when \(H\) has repeated factors.

If a nonidentity \(\tau\) preserved \(v\), it would fix residues since it fixes their representatives in \(k\).
For \(x\ne\tau x\) the normalizing monomial of \(x-\tau x\) belongs to the base by equality of the value groups.
The translates of the normalized difference sum to zero by telescoping, whereas their residues sum to a positive integer times a nonzero element in characteristic zero.
This proves the required distinctness without assuming that analytic continuation acts on the sequence field.

For two differing valuations, normalizing at the first leaves value zero there and nonzero value at the second.
Excluding finitely many rational choices of \(c_0\), the residues of \(x/(1+c_0x)\) at positive and negative values of \(x\) are respectively zero and \(1/c_0\).
At value zero the residue \(u/(1+c_0u)\) differs from both.
Weighting one separator per pair by successive powers of a rational number excludes only finitely many more choices.
The resulting distinct residues give \([E:F_0]\) distinct conjugates of \(y\), proving generation.
Every conjugate difference is a unit at every conjugate valuation by permutation.
The orbit polynomial therefore has unit discriminant.
For an element integral at all these valuations the conjugated power-basis system has integral right side at \(v\) and unit Vandermonde determinant.
Its solution in \(F_0\) is in \(\mathcal O_0\) coordinatewise, proving (8).
For the trivial group \(P_1=W\) and the basis consists of the constant alone.

The coordinate maps \(n_i\) are additive with fixed rational values, so the \(D_i\) are well defined on the monomial algebra and its fraction field.
They preserve normalized fractions of nonnegative value.
The relation for \(D_i y\) is forced by \(P_1\) and is integral at every \(v_\sigma\) by the unit derivative.
Equation (8) then gives preservation of \(\mathcal O\).
For (9) the normalized \(x=t^{-v_\sigma(a)}a\) need only be a unit at the chosen valuation.
Both \(x/(1+c_0x)\) and \(1/(1+c_0x)\) are integral everywhere and units there.
Subtracting their logarithmic derivatives gives \(D_i x/x\) integral there, and restoring the monomial adds a rational constant.
This tests (9) also when other valuations of \(a\) have different signs.

I checked (10) as an identity on a common tail for the finitely many expressions used.
The numerical linear combination of derivatives agrees with \(\partial/q\) on each needed monomial by its exponent identity and kills the scalars.
Differentiating the actual relation for \(y\) then forces agreement on \(y\) since \(P_1'(y)\) is a unit, and the power-basis expression forces agreement on \(h\).
There is no need for the separate \(D_i\) to act on a single specialized field of germs.
By (8)–(9) the coefficients needed **before** the numerical combination are normalized finite fractions over \(k\).
The factors \(\gamma_i/q\) are bounded because the original exponents are \(O(q)\).
They enter only as multipliers and require no height or inverse estimate.
Replacing the finitely many positive exponents by variables preserves the constant of every normalized fraction.
The discriminant at zero is the nonzero scalar residue already controlled with its inverse, independent of the numerical multipliers.
Uniqueness for a simple root identifies the specialized branch, even if the monomials satisfy relations.
The additional dilation changes no constant term.
These facts give one fixed triple and \(J=O(K)\) on the extracted subsequence, exactly what (1) needs.

### Contact orders and the analytic bound

Removing the common monomials preserves the coefficient, including the case when the reduced order is zero.
For positive order the specialization is nonzero and vanishes at one.
I checked the local argument of v99 for the two uses here.
For a nonzero root of multiplicity \(k\), writing the perturbation as \(\epsilon=\delta^k\) makes each of its \(k\) derivative factors have order \(k-1\) in \(\delta\).
Their product contributes \(k-1\) in \(\epsilon\), so away from the finite exceptional set the distinct count is constant.
Disjoint root disks then retain their multiplicities and the derivative of order \(k-1\) gives the analytic labels.
Their permutation is killed by \(r!\), and the root bound has only polynomial growth in \(1/|t|\).
No bound on the original degree in \(z\) enters.
The nonzero extreme coefficients exclude identically zero labels.

Reduction after subtracting the minimum coefficient order is multiplicative since the two reduced polynomials have nonzero product.
It gives (11), canceling exactly the pole contributions to the order.
The terms of least order for a root give a nonzero integral polynomial for its leading scalar, since for each fixed \(w\)-degree at most one \(t\)-power contributes.
Its length is at most \(\ell(Q)\), and its leading coefficient has modulus at least one.
Thus all noncontact differences have initial modulus at most \(2+\ell(Q)\).
The remaining differences have finite positive orders since an exact root would give the excluded identity.
The substitution \(z=t^{r!}\) multiplies the order but preserves \(a\).
In particular (12) bounds \(\log(1+|a|)\) by \(O_r(K)+r\max_{i\in I}\log(1+|c_i|)\) in the positive-order case.
This justifies selecting one contact even when their orders differ without bound.

For that contact, deleting terms above \(rq\) leaves order greater than \(rq\) on insertion of the unit \(h\).
The specialization still contains at least two powers of \(w\), and removing a new common \(w\)-power does not change this order.
The retained exponents are multiples of \(r!\), so the same cover suffices.
Applying (11) again gives either exact agreement or a sum of at most \(r\) positive orders exceeding \(rq\).
One difference therefore has order strictly greater than \(q\), preserving both \(q\) and \(c\).
This gives the representation lemma its degree bound at the individual scale, with no bound needed on another contact.

The covering map preserves probability arclength and hence the original \(M,T\).
In the reflection of v86 the unit-circle factors follow by damping.
For \(1/2\le a<1\) and \(|\beta|=|\zeta|=1\), the bounds \(\sqrt a\,|1-\beta\zeta|\le|1-a\beta\zeta|\le2\) give integrable domination of the logarithms.
Differentiating the analytic kernel on compact subdisks gives \(2z\zeta/(\zeta-z)^2\).
Averaging its modulus on the chosen circle and applying Fubini gives a reflected mean after division by \(q\) of at most \(T/(q\sinh(\eta/q))\le T\).
For each original Blaschke product the derivative bound after division by \(q\) is at most \(2/(1-e^{-1})\).
The logarithmic derivative additionally costs \(1/|D_0|\), and centered Jensen bounds the mean of \(-\log|D_0|\) by the corresponding polynomial measure.
Using \(1/b\le1\) and \(1+\sum_j u_j\le\prod_j(1+u_j)\) for nonnegative moduli, I obtain the first estimate in (14) by concavity on the reflected term.

An interior pole from a zero \(\alpha\) of an original covered entry has depth \(\log(\lambda/|\alpha|)\le\log(1/|\alpha|)\).
The poles are at most simple even at multiple or common zeros.
Counting both original zero lists with multiplicities costs \(M\), including zero charge at the unit circle.
The choice of \(\eta\) excludes a finite set and ensures \(J_0\) holomorphic near the closed disk.
Thus \(D_1(0)\ge e^{-M}\) and \(\log^+|J_0|\) is continuous even at zeros.
The real part of \(U\) converges uniformly to these boundary data by unit mass and uniform decay off each angular neighborhood.
The maximum modulus bound follows on expanding circles, with both holomorphic factors bounded by one.
Their common normalization has logarithm \(U(0)-\log D_1(0)=O(K)\) and makes the denominator one at zero.
This also covers \(R=0\) and the empty pole set.

Since \(h(0)=1\), the quotient \(g/h\) has first correction \(c t^q\).
Euler logarithmic differentiation gives \(q c\), and the common dilation after division by \(q\) leaves \(e^{-\eta}c\).
The multiplier is at least \(e^{-2}\) in modulus.
Applying (1) on the represented subsequence contradicts (13), ruling out unbounded ratios for each fixed \(r,S\).
The test \(G=1+z^j\) has \(M=0\) and fixed \(T\) by the same circle invariance.
The two leading differences have coefficients \(1,-1\) at orders \(j,1\), so using \(j+1\) in both divisions would indeed cost \((j+1)^2/j\).

### Arithmetic consequence and limits

The elimination is over the complex span of integer basis elements.
After dropping shifts at least \(N\), the solution with nonzero specialization persists.
At the first failing coefficient each nonzero pivot is initial and integral using only the coefficients below \(N\).
The off-pivot coordinates give a scalar diagonal matrix of full column rank, proving that the combinations span the kernel.
No saturation of an integer lattice is required.
The length estimate \(L_{j+1}\le2L_j\max_i|a_i|\) uses (A) at unchanged support and \(w\)-degree bounds.
At most \(S-1\) steps yield the claimed logarithmic length bound, and at least one final basis element specializes nontrivially.
For \(M\le C,\ V\le CN\), v99 (1) accepts precisely this integer equation, including exact agreement.
Its \(S^{2r}\) cost is bounded at fixed \(r,S\), and sublinear growth of \(\log(1+T)\) yields a uniform bound for \(T\).

For full conjugate lists the measures are \(j\mu\) by the linear factor formula, and multiplicities give degree \(D_0\) even if some powers coincide.
At \(b=2^k\) with \(k\ge1\), v25 (16) gives \(F_b/F_{2b}=1+2^{k+1}Z\) with \(Z\in z\mathbb Z[[z]]\).
The coefficient of \(Z^l\) in its \(1/b\) power has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\), and at odd primes the coefficient recursion divides by a unit.
Inversion preserves integrality and gives the required orientation.
Eventually \(u_0\le b\mu<2u_0\), so \(M<6u_0<(\log2)/8\), while \(V/N\le2/c_0\).
The unequal measures exclude a torsion-only quotient, and for every exterior base \(\gamma\) of \(Y\), the base \(\gamma^2\) occurs in \(X\) before cancellation.
In v41 (3)–(4) the normalized measure for the choice of both cyclotomic products equal to one is bounded below by the diverging normalized infimum.
The triangle inequality gives \(m(X-Y)\le\log2+m(Y)+bT\), forcing \(T\to\infty\).
Thus even an infinite subsequence with the prescribed fixed \(r,S,c_0,u_0\) and such complex equations is impossible.
Below \(\log2\), the leading and trailing nonzero integer coefficients have modulus one by the total measure bound.
After stripping zero roots an irreducible factor of positive measure then gives a nontorsion unit minimum of at most the original measure.
To conclude the unrestricted gap by this argument one would still need the requisite equations on a subsequence of every shrinking family.

### Inputs and scope of verification

I checked the earlier linear and rotation estimates as comparisons.
The new proof of (A) uses the local labeling and dilation arguments, with the change of radius checked above.
For the arithmetic application I used the selected v99 (1), v25 (16) and v41 (3)–(4) at the indicated interfaces.
I checked the relevant decisions, earlier findings and bindings without repeating the full proofs of those earlier global estimates.
The first 45,015 bytes of v99 and 13,546 bytes of v41 match the respective digests in R1660 and R1563.
For v100 the current mathematical text through line 268 has 16,634 bytes.
Replacing only the fraction `\frac{R-R_i}{n}` at line 127 by `(R-R_i)/n` in memory reproduces the 16,628-byte digest in R1661.
That finding explicitly places division inside each factor.
The clarification leaves the dilation and elimination passages unchanged.

I checked the cited local source evidence for the total measure convention, centered Jensen including boundary zeros, the disk Poisson kernel, Noetherian modules, the graded argument and the finite splitting-field facts.
The real logarithmic modulus and positive interior zero charges use Hayman's centered (1.2), avoiding the display issue recorded for Theorem 1.
The local algebra proofs supply the stated steps independently of the two classical attributions.
I found no unresolved source issue affecting the uses here.
I did not re-audit the original books or papers, perform proof-assistant verification or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and scope](../../claims/Yin_C_G0917_v237.md#origin) | Comparison with the assigned objective. Strategy and execution references are contextual only. |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0917_v237.md#statement) | All hypotheses and quantifiers of (A), natural log normalization, comparison estimates and (B). |
| [Finding](#finding) | [Approximation lemma](../../claims/Yin_C_G0917_v237.md#approximation) | (C), (D) and (1), arbitrary positive substitutions and meromorphic quotients. |
| [Finding](#finding) | [Exponent rank](../../claims/Yin_C_G0917_v237.md#rank) | Minimal rank across fixed triples, order zero and subsequence limits. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0917_v237.md#expansion) | Discriminant inverse, implicit recursion, truncation and the shifts in (2). |
| [Finding](#finding) | [Shifted derivative](../../claims/Yin_C_G0917_v237.md#operator) | Quotient derivation, matrix at zero and the required symbol in (3). |
| [Finding](#finding) | [Finite generation](../../claims/Yin_C_G0917_v237.md#noetherian) | Local proofs of the ring and module facts and the graded inclusion (4). |
| [Finding](#finding) | [Annihilator](../../claims/Yin_C_G0917_v237.md#annihilator) | Universal localization, filtration, (5)–(6), specialization and nonvanishing at one. |
| [Finding](#finding) | [Rank descent](../../claims/Yin_C_G0917_v237.md#descent) | Normalized derivative bounds, both shift cases, variable division and strict rank drop. |
| [Finding](#finding) | [Representation lemma](../../claims/Yin_C_G0917_v237.md#representation) | Sequential hypotheses, (7), fixed bounds and subsequent dilation. |
| [Finding](#finding) | [Scalar heights](../../claims/Yin_C_G0917_v237.md#scalar-bounds) | Integer equations, inverse estimates, symmetric products and root adjunction. |
| [Finding](#finding) | [First diagonal choice](../../claims/Yin_C_G0917_v237.md#stabilization) | Scalar closure, equality tests and sign and integrality on the rational span. |
| [Finding](#finding) | [Germ field](../../claims/Yin_C_G0917_v237.md#germ-field) | Second diagonal choice, splitting, slope alternatives, residue field and actual tails. |
| [Finding](#finding) | [Automorphisms](../../claims/Yin_C_G0917_v237.md#splitting) | Embedding counts, fixed field and distinctness of the conjugate valuations. |
| [Finding](#finding) | [Separating generator](../../claims/Yin_C_G0917_v237.md#separation) | Pair separators, orbit polynomial, discriminant and the integral power basis (8). |
| [Finding](#finding) | [Coordinate derivations](../../claims/Yin_C_G0917_v237.md#derivations) | Extension, preservation of integrality and logarithmic derivatives in (9). |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0917_v237.md#specialization) | Actual Euler derivative (10), coefficient bounds, branch choice and dilation. |
| [Finding](#finding) | [Contacts](../../claims/Yin_C_G0917_v237.md#contacts) | Common monomials, finite cover, cancellation (11), leading scalars and (12)–(13). |
| [Finding](#finding) | [Single contact](../../claims/Yin_C_G0917_v237.md#truncation) | Cutoff at r times the selected order, same cover and strict preservation of the coefficient. |
| [Finding](#finding) | [Holomorphic quotient](../../claims/Yin_C_G0917_v237.md#quotient) | Choice of radius, (14), simple poles, depth and normalization in (C). |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G0917_v237.md#conclusion) | Common parameter, dilated discrepancy and contradiction for fixed degree and support. |
| [Finding](#finding) | [Unequal contacts](../../claims/Yin_C_G0917_v237.md#example) | Pair of orders, boundary normalization and exact product loss. |
| [Finding](#finding) | [Arithmetic consequence](../../claims/Yin_C_G0917_v237.md#elimination) | Complex span, integer pivots, length, absorption, dyadic exclusion and remaining implication. |
| [Finding](#finding) | [Inputs and evidence](../../claims/Yin_C_G0917_v237.md#inputs) | Scope of actual logical reliance, attribution and earlier independent coverage. |
| [Finding](#finding) | [v99 equation bound](../../claims/Yin_C_G0917_v99.md#statement) | Precise hypotheses and cost in (1) for the integral equation after elimination. |
| [Finding](#finding) | [v99 perturbation](../../claims/Yin_C_G0917_v99.md#resultant) | Nonvanishing of the perturbed coefficient used to locate exceptional points. |
| [Finding](#finding) | [v99 local labels](../../claims/Yin_C_G0917_v99.md#roots) | Distinct count and local analytic labels with fixed multiplicities. |
| [Finding](#finding) | [v99 contact](../../claims/Yin_C_G0917_v99.md#contact) | Monodromy, meromorphic growth and order identity (5) on the cover. |
| [Finding](#finding) | [v99 full powers](../../claims/Yin_C_G0917_v99.md#powers) | Dyadic normalization, powered multiplicities and weighted lengths. |
| [Finding](#finding) | [v100 normalization](../../claims/Yin_C_G0917_v100.md#statement) | Root, measure, degree and boundary conventions. |
| [Finding](#finding) | [v100 first coefficient](../../claims/Yin_C_G0917_v100.md#pivot) | Comparison with (3), including Taylor integrality and the root-order factor. |
| [Finding](#finding) | [v100 dilation](../../claims/Yin_C_G0917_v100.md#dilation) | Derivation of (4), reflected kernel, Blaschke corrections and pole depths. |
| [Finding](#finding) | [v100 product notation](../../claims/Yin_C_G0917_v100.md#domain) | Line 127 only for identification of the text reviewed in R1661. |
| [Finding](#finding) | [v100 rotations](../../claims/Yin_C_G0917_v100.md#rotations) | Comparison with the single-valued product and its cost. |
| [Finding](#finding) | [v100 elimination](../../claims/Yin_C_G0917_v100.md#elimination) | Kernel construction and previous length recurrence, rechecked with (A). |
| [Finding](#finding) | [v86 reflected factors](../../claims/Yin_C_G0917_v86.md#reflection) | Normalization, cancellation and boundary modulus with the factor 1/b. |
| [Finding](#finding) | [v86 Poisson logarithm](../../claims/Yin_C_G0917_v86.md#outer) | Poisson extension and the integrable limit for boundary zeros and poles. |
| [Finding](#finding) | [v86 unit reduction](../../claims/Yin_C_G0917_v86.md#criterion) | Positive measures below log 2 and extraction of a shrinking family of unit minima. |
| [Finding](#finding) | [v97 notation](../../claims/Yin_C_G0917_v97.md#statement) | Raw quantities in the linear comparison. |
| [Finding](#finding) | [v97 linear case](../../claims/Yin_C_G0917_v97.md#coefficient) | Scope of (3) for arbitrary root order without Taylor integrality, used for comparison. |
| [Finding](#finding) | [v25 integral root](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and the ensuing root at prime two with the full lists. |
| [Finding](#finding) | [v41 divergence](../../claims/Yin_C_G0917_v41.md#statement) | (3)–(4) for the first dyadic crossing with both correcting factors one. |
| [Finding](#finding) | [v41 arithmetic hypotheses](../../claims/Yin_C_G0917_v41.md#applications) | Orientation, distinct measures, exterior labels and strict mass ceiling. |
| [Finding](#finding) | [v99 decision](../../claims/Yin_C_G0917_v99.md#decision-arbitrary-extreme-coefficients) | Selected proof and review for (1), local branches and powered inputs. |
| [Finding](#finding) | [v100 decision](../../claims/Yin_C_G0917_v100.md#decision-sparse-complex-equation) | Selected dilation and elimination arguments and scope of the product clarification. |
| [Finding](#finding) | [v86 decision](../../claims/Yin_C_G0917_v86.md#decision-reflected-least-squares) | Selected reflection, Poisson inputs and arithmetic criterion. |
| [Finding](#finding) | [v97 decision](../../claims/Yin_C_G0917_v97.md#decision-sparse-prefix) | Identification of the linear comparison. |
| [Finding](#finding) | [v25 decision](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) | Selected prime-power application and congruence input. |
| [Finding](#finding) | [v41 decision](../../claims/Yin_C_G0917_v41.md#decision-fixed-positive-window) | Selected powered-list theorem and arithmetic application. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 convention, probability arclength, total logarithm and linear factors. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered Jensen with multiplicities and boundary zeros. |
| [Finding](#finding) | [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Unit mass and continuous harmonic reproduction on the disk, pp. 12–15. |
| [Finding](#finding) | [Mustață on graded modules](../literature/Mus22/readme.md#graded) | Fall 2022, pp. 13–17, Noetherian facts, graded proof and Remark 4.21 qualification. |
| [Finding](#finding) | [Milne edition](../literature/Mil22/readme.md#editions) | Identification of the 2022 book pagination. |
| [Finding](#finding) | [Milne on splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | Chapters 2–3, separability, automorphisms, fixed field and orbits for attribution. |
| [Finding](#finding) | [R1660](Yin_R_G1660_v1.md#finding) | Earlier independent coverage of v99 (1), local labels, contact and powered specialization. |
| [Finding](#finding) | [R1661](Yin_R_G1661_v1.md#finding) | Earlier independent coverage of v100 (4), elimination and interpretation of the product. |
| [Finding](#finding) | [R1563](Yin_R_G1563_v1.md#finding) | Earlier independent coverage of v41 (2)–(4), full congruence, integral root and thresholds. |
