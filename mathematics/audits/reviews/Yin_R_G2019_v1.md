---
author: Yin
---

# Simple primes, simultaneous residues and square values in C933 v72

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T01:31 UTC I found [C933 v72](../../claims/Yin_C_G0933_v72.md#statement) mathematically supported throughout (1)–(24), including the two limits, the finite examples and the qualifications on all six growth tests.
The simple-prime conclusion applies to the specified composition.
The bounded-coefficient example defeats its proposed extension to arbitrary moving supports.
The argument establishes neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, discussion of the derivation or an author defense.
I received the fixed locator, digest, task and review scope, questions to test and the authorization for the SharpHigherABC sources.
Before inspection I verified working-file SHA-256 `3E4DC0B2E015BB6153F5CABAB0D1A3FCEC1D98E6B8B36FA1F0826638DC685130`.
This finding covers lines 1–751, all 46,099 bytes before any decision append.
I read the applicable rules and Task materials, then the candidate with its citations, the necessary mathematical inputs and the relevant source evidence.
I formed my first findings before reading the prior project verdicts on those inputs.
I then compared the selected decisions, review relationships, bindings and limits with the uses below.
I found no local `mathematics/erratum.md` or relevant pending objection.
I make no Claim or Task decision.

### Which pairs and which fields qualify

At bounded degree the coefficient bounds at multiplicative measure at most two give attainment, with the constant two available.
Failure of the gap forces infinitely many strict drops with positive minima tending to zero.
Below two the leading coefficient has modulus one, a zero root is removable and the nonzero constant coefficient also has modulus one.
Additivity rules out a proper factorization at a drop.
Smyth's strict threshold gives reciprocity, with no fixed point of inversion.
For \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^n)\) and \(\xi=\mathrm N_{K/L}\alpha\), all extensions of a given embedding of \(L\) agree in modulus on \(\alpha\).
Hence \(m(P)=[L:\mathbb Q(\xi)]m(\xi)\), so a degree drop would give a lower-degree positive competitor even at equality.
This proves power preservation and excludes torsion quotients between distinct roots.
Conversely shrinking records themselves violate the gap.
The marked multiplication column retains the negative of every nonleading coefficient and is injective on the \(d/2\) reciprocal directions, including the middle coefficient.
The scalar norm estimates alone carry no such recovery assertion.

For records the two labels are distinct after compression.
At measure ceiling one the reviewed block results give \(b_0=d^{1-o(1)}\).
The sign correlation or the oriented stabilizer calculation of v58 gives the lower factor \((b_0-2)/(b_0-1)\) times \(\max(|a|,|b|)\) in (6).
In the oriented case strict minimality forces the block products of degree less than \(d\) and measure at most \(\mu\) to be torsion.
The estimate is uniform over the labels for each fixed nonzero character.
For the quartic the trace equation is \(u^2-u-3=0\).
The conjugate negative discriminant excludes a square over the trace field, giving degree four, one exterior root \(1<a<2\) and a nonreal pair on the circle.
A torsion quotient would give two exterior roots of the same modulus after conjugation.
Adjoining the nonreal root to the real quartic field doubles its degree and gives the splitting field.
The eight images exhaust the allowed pairs.
The disjoint supports of the logarithms of the moduli give \(h_*=2H\) and \(h(x^iy^j)=(|i|+|j|)H\).

The roots of \(R\) are distinct units and \(m(R)=\mu\) by grouping their \(N\)-th powers.
For each root \(\gamma\), \(h(\gamma)=\mu/(dN)=H/N^2\), irrespective of its degree or the factor containing it.
The products in the three generators span by monic reduction and finite dimensionality.
For any independent full subset, changing from an integral basis multiplies the absolute discriminant by the square of a positive index.
The row bound on the embedding determinant thus gives
\[
 \delta_F\le\log d_F+4(d-1)\mu/d+2(s-1)\mu/s\le\log d_F+6\mu .
\]
The bound without the last generator suffices for \(E\).
Voutier's Corollary 2 gives \(H>2N/(d\log^3(3d))\ge2\sqrt N/\log^3(3N)\).
The three generator degrees give \(d_F\le d^2s=d^3N\le N^{5/2}\).
Thus \(\log s=o(H)\) and the cost at rate \(1/10\) is \(O(N^{1/4}(1+\log N))=o(H)\) in both limits, including \(N=d^2\).

### The Jacobian input and the uniform error

I accept [Ope26u-U001, (J)](../literature/Ope26u/Yin_U001.md#jacobian) as literature at statement and applicability depth at OpenAI revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The retained declaration has the relative inequality as its type.
For (7) the source base and extension are both \(F_i\), and for \(w\) both are \(E\).
The relative degree is one and the relative charge vanishes even at absolutely ramified primes.
At the constant positive rate each function of the rate contributes a fixed multiplier.
The field \(L\) used to form \(\Omega_{L/\mathbb Q}\) in v58 is generated by a finite coefficient list and the coordinates.
It is essentially of finite type over \(\mathbb Q\).
Representatives give the four eventual evaluation laws, fixed nonzero denominators survive and the height bound is elementwise.
The logarithmic differential is \(df/f\).
The finite list and nonzero determinants are fixed before the eventual bound for every place selection, so taking the local maximum is legitimate.

The height is divided by the absolute degree once.
The embedding multiplicities and the sum of relative \(ef\) preserve that normalization under extension.
At a prime over \(p\) the weight \(ef/d_F\) times \(\log p/e\) is \(\log\mathrm N\mathfrak q/d_F\).
This is one charge for the selected tuple if any entry is a nonunit.
The weighted logarithm uses the negative integer order times this quantity.
Infinity has zero charge and multiplicities one and two.
The solution entry invokes the declaration, and the published comparisons concern `sharp_higher_abc`.
They give no separate challenge comparison for (J).
I performed no transitive Lean audit, local replay or independent reconstruction of that external proof.

In v58 the basis tuple makes the corrected local maximum nonnegative.
The one-column replacements show that the dual derivations preserve the slow elements in \(L\) and that each logarithmic derivative of a coordinate is slow.
For a shortest relation over the whole slow field one puts just its finitely many coefficients in the generating list.
After division by one term, differentiation removes the constant term and minimality forces every remaining term to have zero differential.
Such an element is algebraic over \(\mathbb Q\), contradicting (6) after removing its slow coefficient.
This permits differentiation with the coefficients held fixed.
The fixed Vandermonde inversion bounds archimedean loss and the orders on sets of small weight.
The coprime estimate uses the single charge for the triangular two-column replacement and induction in fewer variables.
Together with the derivative estimate this controls squarefree excess.

For (7) and the assertions about \(w\), each use of v58 has a single squarefree linear polynomial \(X+Y-\gamma\) or \(X+Y-1\) on fixed support, zero common orders, unit coordinates of height \(H\) and monomial height \(h_*\) between \(H\) and \(2H\).
Absolute heights in (6) persist on adjoining \(\gamma\).
Infinitely many zeros or errors exceeding a fixed fraction of \(H\) would select a subsequence with one offending pair and root at each index, still satisfying every hypothesis of v58.
Consequently the uniform bound precedes the sum with weights \(n_i\) totaling \(s\).
No growing list of Jacobians or simultaneous adjunction of all the roots enters this step.

### Descent at every prime

For each irreducible factor the relative norm of \(z-\gamma_i\) is \(R_i(z)\).
At \(\mathfrak p\) its order is the sum of \(f_{\mathfrak q}b_{i,\mathfrak q}\) over the primes above it.
Here the orders already belong to the full rings upstairs.
Pullback multiplies an order by the ramification index.
The multiplier \(n_i\) cancels the relative degree in the denominator of each normalized sum.
In units of \((\log\mathrm N\mathfrak p)/D\), subtracting the excesses gives zero for \(m_{\mathfrak p}=0\) and \(t_{\mathfrak p}-1\) otherwise, including repeated orders in any number of factors.

Monic division embeds the power order in the product of the localized integral closures.
Both are free of rank \(s\) over the base discrete valuation ring.
For \(m_{\mathfrak p}>0\), reduction of the latter lattice surjects by Chinese remaindering onto the selected residue fields of total dimension \(t_{\mathfrak p}\).
Every selected generator reduces to \(z\), so the former lattice maps precisely onto the diagonal base field.
This uses no scalar action of a residue field on a higher prime-power quotient.
The reduced square change-of-basis matrix has nullity at least \(t_{\mathfrak p}-1\).
Lifting a basis of its kernel and completing it gives that many columns divisible by the uniformizer.
The trace matrix on the larger lattice is integral, while the power-basis trace matrix is \(V^{\mathsf T}V\) over the splitting field.
Thus \(v_{\mathfrak p}(\operatorname{disc}R)\ge2v_{\mathfrak p}(\det M)\ge2(t_{\mathfrak p}-1)\), also at index primes.
For degree one the loss is zero.
The value \(2-\sqrt2\) has order one at the ramified prime above two, of residue degree one.
For \(1-\sqrt5\), the reduction of \((1+\sqrt5)/2\) generates the field of four elements, and the value has order one at this prime of residue degree two.
The extra downstairs order is exactly half the order of \(20\).

Mahler's bound for the squared Vandermonde gives \(\log|\operatorname{disc}R|\le s\log s+2(s-1)\mu=o(sH)\).
Since the discriminant is a nonzero rational integer, its normalized log norm in \(E\) equals its log absolute value.
This proves (2) from (4) and (7).
Orders at least two cost at most twice the excess, and deleting the remaining primes over the discriminant costs at most its normalized log norm.
This proves both versions of (3).

### Simultaneous values and original orders

Embeddings of each representative field extend to the splitting field, and the ordered images determine the embedding.
Each orbit is therefore counted once with its own degree, giving \(d(d-2)\) embeddings, (8) and \(S=16H=s\mu\) for the quartic.
Changing representatives transports all labelled ideals.
The product in (9) counts every residue field separately, even at a shared rational prime.
The error is \(o(sH)\sum_a D_a=o(sS)\).
No independence of the evaluated coordinates is required.

For any nonzero component lost by reduction, divisibility forces its normalized log norm to be at least the sum in (3).
The fixed margin in (10) excludes this simultaneously for all differences.
For (11) the number of terms is at most \((s+1)^2\), leaving that margin at degree below \(s/2\).
In the rectangle of (12) the degree in the second coordinate is at most \(d-3\).
The \(d-2\) distinct values of \(\beta^N\) for each fixed first root force all row polynomials to vanish there.
At least one value of \(\alpha^N\) has modulus at least \(e^H>2\) eventually, where the leading ternary term strictly dominates all lower ones.
Counting these independent bits gives precisely the lower bound in (12).

For (13) the terms cost at most \(2(t-1)h_*+(t-1)\log 3+2\log t\) in normalized log norm.
The last two terms are \(o(sH)\), so (10) applies.
After recovery, cancel the first common power of \(w_a\ne0\) in each field and reduce modulo \(w_a\) to distinguish the first different simultaneous row.
This yields (14) for the indicated basis, whose expansion need not be binary in \(X,Y\).

For each of the two orders, monic division gives \(G_x\) in the order and substitution gives kernel \((Y-(1-x),G_x)\) in (15).
The map from \(\mathcal B_A\) is injective by conjugating the representative values and using the \(d-2\) distinct zeros of its reduced polynomial at the fixed first root.
Consequently multiplication by \(x+Y-1\) is injective there before quotienting.
The product defining \(\lambda_x\) over all first embeddings counts all allowed ordered pairs once.
The determinant of multiplication on either full lattice gives the same absolute norm and hence (16), without any maximal-order hypothesis.
Classes modulo \(\lambda_x\) determine the separate residues, with no assertion of injectivity in that direction.
Cancellation in \(\mathcal B_A\) before (15) proves (17).
For \(k=\lfloor d/4\rfloor\) the largest conjugate again prevents a nonzero ternary difference from vanishing.
Its log absolute norm is bounded by \(d\log k+(k-1)N\mu<q\) eventually since \(q\ge(1-o(1))(d-2)N\mu\) and \(\log d=o(H)\).
This includes \(k=1\).

For the quartic, doubling the two traces yields successively \((3,-1),(7,-17),(79,127),(5983,4159)\) for their sum and product.
Using \(x^2=ux-1\) gives \(x\lambda_x=1+(c-1)(x^2-x)\).
Multiplying over the first inverse pair gives \(5-6c+2c^2+p(1-c)\), symmetric in the traces.
At \(N=16\) I obtained \(46\,677\,547\) and independently evaluated the displayed companion determinant as \(2\,178\,793\,393\,937\,209\).
The norm over the eight ordered pairs is the same square, giving divisors eight and four for the two normalized logarithms.

### How much of the residue space is attained

For (18) restricted to the first \(J=\lfloor(1-\epsilon)s\rfloor\) rows, division of the difference bound by \(s h_*\) gives at most
\[
 1-\epsilon+2/N+\log(3)/H+\log(2sJ)/(sH).
\]
For each fixed \(\epsilon>0\) in the stated range this leaves the margin \(\epsilon/2\) eventually.
Set later rows to zero, recover the values and apply the same cancellation in the order with generator \(\alpha\).
This gives (19) without needing recovery for the full \(s\) rows.

In v62 a residue fiber gives a single state via the inverse exterior roots.
The sign energy identity and convexity give \(B(\mu)\), and the fourth-moment estimate with no prescribed digits gives the absolute cubic error.
For a quotient the strict norm comparison on an initial segment still holds when the rounding argument is integral.
Conditioning on the other bits preserves the independent fair law on that segment.
Thus (15) of v62 applies to one length-\(2s\) word in the original generator and the nonzero ideal \(\lambda_x\mathbb Z[\alpha]\).
The largest probability is at least the reciprocal of the occupied count, giving the lower bound in (21) with error \(d\log(4s)\).
By (8) and (16), \(q/S\to1\) and \(S\le2s\mu\), so \(\min(q,2s\mu)/S\to1\).
Also \(d\log(4s)=o(S)\) since \(S\ge d(d-2)H\).
For \(\mu\to0\) the relative error \(C\mu^2\) disappears, giving \(\log|\mathcal J_\alpha|/S\to1\).
The lower limit for \(\log|\mathcal M|/(sS)\) is at least \(1-\epsilon\) for every fixed \(\epsilon\), while (9) bounds the upper limit by one.
This proves (20) for logarithms only.
It gives no positive lower bound for the fraction of all residues occupied.

### Uniform growth and its negation

Fix \(N=d^2\) here.
On every shrinking record sequence the three image logarithms divided by \(s^2\) are bounded above by \((1+o(1))S/s\).
The three row logarithms divided by \(s\) have the same upper bound by the quotient sizes.
Since \(S/s\le2\mu\), each tends to zero, so any one uniform positive lower bound in (22) suffices for the gap.
The factor \(t/s\to1/4\) transfers either powered row bound to the image in (14).

Conversely a gap gives a common \(\mu_0>0\).
If record degrees are bounded the tail condition is vacuous.
Otherwise \(d\log l+(l-1)\mu<q\) uniformly for \(l=\lfloor s/4\rfloor\), by the same lower estimate on \(q\).
The original-generator quotient preserves distinct values of these words.
By irreducibility and v62 (1) their logarithmic count is at least \(lB(\mu_0)\), with \(B(\mu_0)>0\) by the displayed derivative.
This gives a common positive constant for \(\mathcal J_\alpha\) and then for \(\mathcal M\) by (19) with fixed \(\epsilon\).
All eventual assertions used here are uniform over eligible records, since violations at arbitrarily large degrees would form a violating sequence.

For a specified test the negation requires that for every \(c>0\) and every sufficiently large cutoff \(d_0\) some eligible record have \(d\ge d_0\) and \(U(P)<c\).
Equivalently one can choose increasing degrees with that test tending to zero.
Only for the last two tests has equivalence with the gap been established here.
A failed estimate for a row proves no such negation.

### The bounded-coefficient obstruction

The counting argument uses all \(d^2\) pairs, including the diagonal and inverse pairs.
Half-open cells of width \(1/2\) give differences of modulus below one also at complex places, where two real coordinates are counted.
The integer norm separates distinct values in each representative field.
The sum of the logarithmic maxima is at most \(2dN\mu\), giving (24) with the stated \(6M\).
Since \(r\ge8s\mu=8d^2H\), the logarithmic overhead divided by \(r^2\) is \(O(\log r/(rH))=o(1)\) even for unbounded choices of \(r\).
The remaining cost is at most \(r^2/4\).
The resulting fiber has log size at least \(((\log 2)/2-1/4-o(1))r^2\), exceeding \(0.01M\) eventually.
Subtracting a fixed member is injective, and the weighted count of sparse differences has logarithm at most \(M(\log(1000)/1000+\log(1.002))<0.01M\).
Thus the same ternary \(Q\) vanishes everywhere required, has degree below \(r\), has no constant term and survives modulo two.

The disjoint degrees of \(2Q\) and \(L^2\) give the asserted coefficient bound, vertices, degree and support size.
Oddness makes \(X-1\) a simple factor of \(X^r-1\) modulo two, giving Eisenstein irreducibility of \(\bar L\) in \(Y\).
In any rational factorization into two nonconstant factors, Gauss's lemma and monicity would give integral monic factors of positive \(Y\)-degree, both still nonconstant modulo two.
Unique factorization forces each reduction to be \(\bar L\).
Comparing the lifts modulo four would give \(\bar L\mid\bar Q\), impossible by degree.
The characteristic-zero derivative is coprime to \(F\) over \(\mathbb Q(X)\), and Bézout persists over \(\overline{\mathbb Q}(X)\).
Monicity excludes any factor in \(X\) alone, proving geometric squarefreeness.

Only the fixed linear target is used at \((x^r,y^r)\).
The scale \(rH\) improves the field cost, preserves every character ratio and gives monomial height \(rh_*\) for this target.
For \(u=x^r+y^r-1\) the same subsequence argument gives uniform nonvanishing, \(L_E(u)=rh_*+o(rH)\) and \(\Delta_E(u)=o(rH)\) over \(r\) and the pairs.
Since \(Q(x,y)=0\), the value is \(u^2\) and its normalized log norm doubles.
At each positive order \(b\) the new excess is \(2b-1=b+(b-1)\), so the total excess is \(L_E(u)+\Delta_E(u)=rh_*+o(rH)\) and the simple-prime sum vanishes exactly.
The three vertices give height \(2rh_*\) for \(F\), with zero common order by its constant term.
The first odd integer at least \(100s\) qualifies since \(\mu<\log 2\) in both limits.
The smallest admissible odd integer is \(8s\mu+O(1)=o(s)\) on a shrinking sequence.
This obstruction does not apply to the special composition in (3).

### Source completeness and prior evidence

I found adequate identification and support for the inputs used here.
I checked the cited local passages of Sut21e, Sut21c, Hun74 and Mah64 and used the recorded source inspections for the other established arithmetic inputs.
The lattice determinant argument of Sut21c applies to both free orders, without invoking its monogenic ideal factorization theorem.
The fixed data in Xia24, the prime-counting quantifiers in BV19b and the common inner-coefficient congruence in JT26 supply no uniform estimate (22) under (1).

I reproduced the candidate digests of R1890, R1999 and R2003 from v35 lines 1–438, v58 lines 1–1097 excluding 755–757 and v62 lines 1–499 excluding 494–497, respectively.
The excluded lines concern attribution and the zero-root endpoint outside this use.
The current Ope26u unit also matches the digest in R1999.
I reused the independent findings at the indicated record, character, Laurent and entropy interfaces, including the separately reviewed classical exclusion underlying the block action.
I did not re-audit the classification literature or the original proofs of the accepted external theorems.
R515 and R535 supply self-review only.
I checked the norm descent and the cell count directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v72.md#origin) | Opening assertions, provenance, fixed-support comparisons and the two types of rows. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0933_v72.md#statement) | Both limits, (1)–(3), pair exclusions, normalizations, rank and all uniformity assertions. |
| [Finding](#finding) | [Relative norms](../../claims/Yin_C_G0933_v72.md#descent) | Full finite statement (4), every local order in (5), lattice comparison and discriminant. |
| [Finding](#finding) | [Primes over two](../../claims/Yin_C_G0933_v72.md#local-tests) | Ramified and inert examples, full residue fields and sharp local loss. |
| [Finding](#finding) | [One root at a time](../../claims/Yin_C_G0933_v72.md#proof) | Degrees, discriminants, (6)–(7), uniform selection, summation and removal of primes in (3). |
| [Finding](#finding) | [Fixed field](../../claims/Yin_C_G0933_v72.md#quartic) | Irreducibility, degree preservation, eight embeddings and all character heights. |
| [Finding](#finding) | [Labelled image](../../claims/Yin_C_G0933_v72.md#image) | Orbits, transport, product size, simultaneous recovery, rectangle and both sides of (8)–(12). |
| [Finding](#finding) | [Powered rows](../../claims/Yin_C_G0933_v72.md#rows) | Moduli, margins, first different row, (13)–(14) and the distinction from (11). |
| [Finding](#finding) | [Two orders](../../claims/Yin_C_G0933_v72.md#order) | Monic quotient, injection, cancellation, indices, (15)–(17) and the first \(k\) bits. |
| [Finding](#finding) | [Finite norms](../../claims/Yin_C_G0933_v72.md#quartic-norm) | Trace recurrence, product, companion determinant, signs and both normalizations at sixteen. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0933_v72.md#mixed) | Original generator, (18)–(21), uniform margins, quotient entropy and the order of the limits. |
| [Finding](#finding) | [Growth tests](../../claims/Yin_C_G0933_v72.md#gap) | Uniform quantifiers for each of the six tests in (22), transfer, empty tails, two converses, exact negations and open scope. |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0933_v72.md#obstruction) | All odd admissible \(r\), both choices of size, common polynomial, support, height and (23). |
| [Finding](#finding) | [Common relation](../../claims/Yin_C_G0933_v72.md#count) | Enlarged Cartesian product, cell dimensions, (24), uniform overhead and dense ternary difference. |
| [Finding](#finding) | [Factorization and orders](../../claims/Yin_C_G0933_v72.md#mod-two) | Eisenstein, integral lifts, geometric squarefreeness, scaling, repeated orders and scope. |
| [Finding](#finding) | [Evidence limits](../../claims/Yin_C_G0933_v72.md#inputs) | Selected proofs, source interfaces, normalization, literature comparisons and open alternatives. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Original domain, both completion criteria and comparison with (22). |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the common contract only. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | All bounded-degree competitors, strict drops, reciprocity, power descent and shrinking sequences. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected proof of the record reduction only. |
| [Finding](#finding) | [C231 norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Only the degree-lowering power and relative norm assertion. |
| [Finding](#finding) | [C231 argument](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), equal moduli in a fiber and multiplicity of the norm conjugates. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Norm argument and its actual self-review. |
| [Finding](#finding) | [C910 domain](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and preserved powers. |
| [Finding](#finding) | [C910 observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank and the middle coefficient. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Limits of the deficient-rank result. |
| [Finding](#finding) | [v45 conventions](../../claims/Yin_C_G0933_v45.md#weights) | Integral principal ideals and normalized excess. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Ideal conventions only. |
| [Finding](#finding) | [v51 comparison](../../claims/Yin_C_G0933_v51.md#joint) | Fixed dimensions and finite list only. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Scope of the earlier estimate only. |
| [Finding](#finding) | [v53 comparison](../../claims/Yin_C_G0933_v53.md#statement) | Fixed number of terms and dependent truncation. |
| [Finding](#finding) | [v53 selection](../../claims/Yin_C_G0933_v53.md#decision-fixed-sum-truncation) | Earlier truncation result only. |
| [Finding](#finding) | [v54 example](../../claims/Yin_C_G0933_v54.md#curves) | Quartic and power preservation only. |
| [Finding](#finding) | [v54 determinant](../../claims/Yin_C_G0933_v54.md#field) | Integral products, index direction, embedding average and Hadamard bound. |
| [Finding](#finding) | [v54 selection](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Earlier determinant and quartic scopes. |
| [Finding](#finding) | [v61 method](../../claims/Yin_C_G0933_v61.md#faithful) | Strict norm comparison for nonzero differences only. |
| [Finding](#finding) | [v61 selection](../../claims/Yin_C_G0933_v61.md#decision-carry-chain-and-two-sign-tests) | Earlier quotient argument only. |
| [Finding](#finding) | [v58 theorem](../../claims/Yin_C_G0933_v58.md#statement) | (1)–(3), (A), nonvanishing, (B) and (C) on one linear support at a time. |
| [Finding](#finding) | [v58 slow field](../../claims/Yin_C_G0933_v58.md#proof) | Ultraproduct, inversion and finite prime weights. |
| [Finding](#finding) | [v58 evaluation fields](../../claims/Yin_C_G0933_v58.md#evaluation-field) | Finite coefficient lists, evaluations, heights and differential kernel. |
| [Finding](#finding) | [v58 local maxima](../../claims/Yin_C_G0933_v58.md#jacobians) | Rate, identity extension, determinant list, single penalty and (5). |
| [Finding](#finding) | [v58 independence](../../claims/Yin_C_G0933_v58.md#slow) | Stability under derivations and the shortest relation. |
| [Finding](#finding) | [v58 differentiation](../../claims/Yin_C_G0933_v58.md#derivatives) | Fixed coefficients and the finite and infinite parts of (6). |
| [Finding](#finding) | [v58 small sets](../../claims/Yin_C_G0933_v58.md#small-sets) | Adjugate and exceptional prime contribution. |
| [Finding](#finding) | [v58 elimination](../../claims/Yin_C_G0933_v58.md#gcd) | Coprime values used for squarefree excess. |
| [Finding](#finding) | [v58 common primes](../../claims/Yin_C_G0933_v58.md#shared) | Triangular Jacobian, single charge and induction. |
| [Finding](#finding) | [v58 conclusions](../../claims/Yin_C_G0933_v58.md#heights) | Product formula, coefficient removal, excess and sequential quantifiers. |
| [Finding](#finding) | [v58 records](../../claims/Yin_C_G0933_v58.md#records) | Definition (13), power preservation and full arithmetic observation. |
| [Finding](#finding) | [v58 character bound](../../claims/Yin_C_G0933_v58.md#galois) | Both actions, torsion from strict minimality and (H) on two labels. |
| [Finding](#finding) | [v58 separate powers](../../claims/Yin_C_G0933_v58.md#powered) | Equation (17) with both exponents equal to \(N\) and fixed rank two. |
| [Finding](#finding) | [v58 degree comparison](../../claims/Yin_C_G0933_v58.md#degree-cost) | Motivation for keeping fields separate only. |
| [Finding](#finding) | [v58 sources](../../claims/Yin_C_G0933_v58.md#inputs) | Direct Jacobian declarations and earlier Galois inputs at their recorded scope. |
| [Finding](#finding) | [v58 decision](../../claims/Yin_C_G0933_v58.md#decision-varying-laurent-coefficients-and-product-fields) | Adopted Laurent and character estimates used in (6), (7) and (23). |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton compression classes, inverse pairs and two-label independence. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Joint degree and exponent 212 at fixed measure ceiling. |
| [Finding](#finding) | [Block selection](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Selected size estimate only. |
| [Finding](#finding) | [Primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Same minimal blocks and fixed bound. |
| [Finding](#finding) | [Primitive selection](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Adopted alternatives only. |
| [Finding](#finding) | [Classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Uniform exclusion of all three subspace cases. |
| [Finding](#finding) | [Exclusion selection](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Adopted exclusion at this ceiling. |
| [Finding](#finding) | [Independent actions](../../claims/Yin_C_G0345_v270.md#statement) | Natural alternating factors at large compressed degree. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Block size, kernel and exclusion of linked factors. |
| [Finding](#finding) | [Action selection](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Selected partition theorem. |
| [Finding](#finding) | [Signed alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Even inversions or oriented selections. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Local permutations, double flips and orientation compatibility. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0345_v274.md#fields) | Degree and height of a selected block product. |
| [Finding](#finding) | [Sign selection](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Selected actions and descent only. |
| [Finding](#finding) | [v62 binary theorem](../../claims/Yin_C_G0933_v62.md#statement) | Equation (1), normalization of the largest fiber and the increasing positive lower function. |
| [Finding](#finding) | [v62 conditioning](../../claims/Yin_C_G0933_v62.md#law) | Fair signs on a single state. |
| [Finding](#finding) | [v62 lower bounds](../../claims/Yin_C_G0933_v62.md#cost) | Equations (5) and (6) without prescribed digits. |
| [Finding](#finding) | [v62 energy](../../claims/Yin_C_G0933_v62.md#proof) | Terminal state, chain rule and convexity. |
| [Finding](#finding) | [v62 digit estimate](../../claims/Yin_C_G0933_v62.md#digits) | Sign law and fourth-order term. |
| [Finding](#finding) | [v62 deviations](../../claims/Yin_C_G0933_v62.md#budget) | Small-cost reduction with empty prescribed set. |
| [Finding](#finding) | [v62 errors](../../claims/Yin_C_G0933_v62.md#errors) | Predictable state, coefficient bounds and (11). |
| [Finding](#finding) | [v62 second moments](../../claims/Yin_C_G0933_v62.md#variance) | Centered errors and (12). |
| [Finding](#finding) | [v62 fourth moments](../../claims/Yin_C_G0933_v62.md#fourth) | Conditional iteration, summed losses and (14) for signs. |
| [Finding](#finding) | [v62 cubic error](../../claims/Yin_C_G0933_v62.md#combine) | Absolute constants, sign coefficient and absorption. |
| [Finding](#finding) | [v62 residues](../../claims/Yin_C_G0933_v62.md#application) | Exterior roots, reversal, sign fibers and both lower terms of (1). |
| [Finding](#finding) | [v62 finite quotients](../../claims/Yin_C_G0933_v62.md#quotients) | Equation (15) for min-entropy, one word and the ideal in (21). |
| [Finding](#finding) | [v62 attribution](../../claims/Yin_C_G0933_v62.md#scope) | Later source notes and the irrelevant zero-root endpoint. |
| [Finding](#finding) | [v62 decision](../../claims/Yin_C_G0933_v62.md#decision-largest-fiber-through-cubic-order) | Selected original-generator fiber and quotient estimates. |
| [Finding](#finding) | [C281 domain](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero input and the original support estimate. |
| [Finding](#finding) | [C281 method](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Real and complex cells and integer norm separation. |
| [Finding](#finding) | [C281 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Cell argument and self-review only. |
| [Finding](#finding) | [Vandermonde identity](../../claims/Yin_C_G0917_v80.md#determinant) | Square determinant and Kra99 (2.1) attribution only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independently reviewed v35, verified digest and binding to the record argument. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, strict decrease, reciprocity and the degree-drop contradiction only. |
| [Finding](#finding) | [R1999](Yin_R_G1999_v1.md#finding) | Independently reviewed v58 including the Jacobian input, fixed supports, (B), (C), (H) and (17). |
| [Finding](#finding) | [R2003](Yin_R_G2003_v1.md#finding) | Independent v62 checks of (1), (15), the sign law and the zero-root citation limit. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 (17)–(19) only. |
| [Finding](#finding) | [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of the original cell count only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the perturbation space and rational rank. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent check of the ideal weights and normalization in v45. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Coverage of the fixed-dimensional comparison in v51 only. |
| [Finding](#finding) | [R1994](Yin_R_G1994_v1.md#finding) | Coverage of the fixed-sum statement in v53 only. |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent v54 determinant and quartic checks before the present extensions. |
| [Finding](#finding) | [R2001](Yin_R_G2001_v1.md#finding) | Independent v61 strict norm separation only. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Independent label and block bound check. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Independent coverage of the uniform minimal-block alternatives. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate independent coverage of all three classical cases. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent action and partition check with its classical exclusion dependency. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Independent lift, orientation and product descent checks. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, total logarithm, field invariance and nonzero measure-one criterion. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Squared Vandermonde and normalization of the upper bound. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and proof inspection limits. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict comparison at a monic irreducible positive minimum. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Prime orders](../literature/BGH21/Yin_U001.md#normalization) | Integer exponents, absolute residue norms and ramification. |
| [Finding](#finding) | [Height product](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent labels and the joint degree. |
| [Finding](#finding) | [Local degrees](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for finite separable extensions, including ramification. |
| [Finding](#finding) | [PID module theorem](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.5 for finitely generated torsion-free modules. |
| [Finding](#finding) | [Lecture 5](../literature/Sut21e/readme.md#edition) | Fall 2021 edition and page mapping. |
| [Finding](#finding) | [Higher powers](../literature/Sut21e/readme.md#quotient) | Limit on the scalar action in the proof on page 11. |
| [Finding](#finding) | [Lecture 6](../literature/Sut21c/readme.md) | Fall 2021 edition and distinction from the monogenic theorem. |
| [Finding](#finding) | [Mahler edition](../literature/Mah64/readme.md) | Facsimile and original pagination. |
| [Finding](#finding) | [Fixed data](../literature/Xia24/Yin_U001.md#almost) | Theorem 3.3, prescribed field, polynomials and places, comparison only. |
| [Finding](#finding) | [Prime counts](../literature/BV19b/Yin_U002.md#bv19b-bad-primes) | Theorem 4, quantifiers and lack of an individual labelled bound, comparison only. |
| [Finding](#finding) | [Congruences](../literature/JT26/Yin_U001.md#statement-and-constants) | Theorem 1.1 at fixed modulus and residue, comparison only. |
| [Finding](#finding) | [Integral closures](../../literature/pdf/Sut21e.pdf#page=7) | Proposition 5.22 and Corollary 5.27 under separability. |
| [Finding](#finding) | [Localization](../../literature/pdf/Sut21e.pdf#page=10) | Lemma 5.33, finite free lattices over the localized base. |
| [Finding](#finding) | [Source qualification](../../literature/pdf/Sut21e.pdf#page=11) | Higher prime-power argument excluded from the descent. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6 and 6.7, principal ideals and multiplication. |
| [Finding](#finding) | [Prime norm](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and the relative residue degree. |
| [Finding](#finding) | [Lattice index](../../literature/pdf/Sut21c.pdf#page=7) | Section 6.4 and Proposition 6.12, full-rank lattices and absolute norms. |
| [Finding](#finding) | [Absolute determinant](../../literature/pdf/Sut21c.pdf#page=8) | End of the index calculation and Remark 6.13. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) | Printed page 131, III.2.25 for comaximal primes in each factor. |
| [Finding](#finding) | [Freeness](../../literature/pdf/Hun74.pdf#page=247) | Printed page 221, IV.6.5 over the base discrete valuation ring. |
| [Finding](#finding) | [Splitting fields](../../literature/pdf/Hun74.pdf#page=286) | Printed pages 260–261, V.3.8 extending pair embeddings. |
| [Finding](#finding) | [Gauss's lemma](../../literature/pdf/Hun74.pdf#page=188) | Printed pages 162–164, III.6.11–13 and passage to integral factors. |
| [Finding](#finding) | [Eisenstein](../../literature/pdf/Hun74.pdf#page=190) | Printed pages 164–165, III.6.14–15 over the polynomial ring in the first variable. |
| [Finding](#finding) | [Hadamard](../../literature/pdf/Mah64--reprint.pdf#page=2) | Printed page 257, Lemma 1 on the transposed embedding matrix. |
| [Finding](#finding) | [Mahler's inequality](../../literature/pdf/Mah64--reprint.pdf#page=6) | Printed page 261, Theorem 1 at degree \(s\) with multiplicative measure \(e^\mu\). |
| [Finding](#finding) | [OpenAI edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and the two different theorem entries. |
| [Finding](#finding) | [Ope26u unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Rolling unit at the digest matched to R1999, limited to the following uses. |
| [Finding](#finding) | [Height convention](../literature/Ope26u/Yin_U001.md#normalization) | Absolute projective maxima, fractional orders and complex multiplicities. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Normalized discriminant and identity extension only. |
| [Finding](#finding) | [Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | Full (J), fields, scales, evaluation laws, fixed tuple list and order of all place choices. |
| [Finding](#finding) | [Substitution](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Constant rate, single prime cost, generated subfield and place weights. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Direct input to the final theorem and absence of separate challenge evidence. |
| [Finding](#finding) | [Solution evidence](../literature/Ope26u/Yin_U001.md#evidence) | Scope of reported checks, challenge warning and limits on replay. |
| [Finding](#finding) | [Declaration](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, type and proof entry only. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost, global hypotheses, determinants and eventual selections. |
| [Finding](#finding) | [Evaluations and local step](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four laws, prime step and tuple penalty. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Discriminant definition](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, single absolute-degree division. |
| [Finding](#finding) | [Differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, inverse scaling on nonzero elements. |
| [Finding](#finding) | [Generated field](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, degree, projective and affine height. |
| [Finding](#finding) | [Place definitions](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, finite normalization and local weights. |
| [Finding](#finding) | [Tuple height](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, normalization and distinction from the tuple radical. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, actual invocation of the relative theorem. |
| [Finding](#finding) | [Recorded version](../../literature/pdf/Ope26u/lean-toolchain) | Lean v4.34.1 as identified by the source only. |
| [Finding](#finding) | [External verification](../literature/Sut26/readme.md#edition) | Identity of the archived MIT report and logs. |
| [Finding](#finding) | [Report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Revision and the solution named for this challenge. |
| [Finding](#finding) | [Configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Sole compared theorem and permitted axioms. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Comparator log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, separate exports, challenge and package warnings, reported success. |
