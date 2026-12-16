---
author: Yin
---

# Mixed power resultants and simultaneous short block values in C933 v79

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T02:13 UTC I found [C933 v79](../../claims/Yin_C_G0933_v79.md#statement) supported throughout, including (1)–(28), the implication from the proposed supply, the formulation of its exact negation and the separate ranges for counting and for vanishing.
I found no blocking mathematical or source issue at the scope below.
The exclusions on shrinking records are conditional on having such records.
Neither alternative of the unrestricted Lehmer problem follows.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion or defense.
I received the fixed locator, digest, review questions, Task and allocation scope and the authorization for the external Jacobian input.
Before inspecting the candidate I verified SHA-256 `ADAB65A7AC8E15C80C8BBA76111E92615CE4A2B31E2779D1DA76DB8B4BAA8D42`.
This finding covers all 48,114 working bytes through line 758 before any assessment append.
I read the applicable rules and Task materials, then the candidate with its own references, the mathematical inputs and the direct source interfaces.
I formed my first findings before consulting prior project verdicts.
I then compared the selected decisions, original findings, relationships and bindings with the uses here and checked further primary passages.
I found no local `mathematics/erratum.md`.
I made no Claim or Task decision.

### Labelled factors and rational prime orders

The power basis column recovers every nonleading coefficient with its sign reversed, including the independent central coefficient in degree \(2g\).
Its restriction to the reciprocal directions has rank \(g\).
The proof uses the integral orbit and the full rings of integers in the indicated fields.
The rank statement requires no inference from the resultant or the reduced arrays.

The nontorsion unit has positive height by the measure-one criterion.
Every ordered ratio \(x=\alpha_i^b/\alpha_j^a\) satisfies
\[
             (b-a)\mu/d\le h(x)\le (b+a)\mu/d
\]
by applying subadditivity also to \(x\alpha_j^a\).
This separates every pair from torsion even when powering identifies entries within a list.
The Galois-invariant monic products are integral and keep all repetitions.
The denominators relating \(1-x\) to the differences are units.
In the splitting field the product gives the absolute resultant up to sign and a unit, and every embedding permutes both lists simultaneously.
Averaging proves both sums in (8) with no orbit-size factor.
Summing the positive parts first over the second index gives the lower bound in (4), while the total negative part of the logarithms is \(\mu\), giving the upper bound.
The zero signed sum gives half the sum of absolute differences.
Averaging over inversion of the second list gives (5), with the extra \((d-2)a\mu\) coming from the zero first logarithms in the two-root case.
The relative error from replacing \(W\) by \(db\mu\) lies between zero and \(a/b\).

For (9), extension from each pair field multiplies the local order and residue degree by the relative \(e\) and \(f\), respectively.
For an indicator only the absolute local degree acquires the product of those factors.
Summing over lifts cancels the change of global degree in each expression.
At every prime of the splitting field above \(p\) the sum of orders is the absolute ramification index times \(v_pD\), and the number of matches is \(C_p\) with all reduced multiplicities.
In particular the supports agree exactly.
For a positive integer order \(n\), the difference from the indicator charged with ramification index \(e\) costs at most \((n-1)+(e-1)\).
The different contributes at least \(e-1\) even at wild primes.
Thus (10) uses the discriminants of the pair fields only.
The comparison permits many matches over one rational prime even if each individual order is one.

### Uniform errors and prime selection

The spanning integral products in v45 give degree at most \(d^2\).
The squared absolute embedding determinant equals the absolute discriminant times the square of the integral lattice index.
Hadamard's bound contributes \(\log D_E\) and at most \(2(d-1)\mu/d\) per generator to \(\delta_E\).
With \(\gamma=\xi/(1+\xi)\), Voutier gives \(H_b>2b^\gamma/\log^3(3b)\).
Using \(D_E^{\xi/4}\le b^{\gamma/2}\) and \(\mu/H_b=d/b\) bounds the ratio in (11) by \(O(b^{-\gamma/2}(1+\log^4(3b)))\).
This includes bounded degrees and unbounded measures.

Any failure of (12) selects offending exponents and an ordered pair of root indices, possibly equal, at each input of a subsequence.
Pass to a limit of \(h(x)/H_b\) in \([0,2]\).
At zero the integer norm gives \(0\le\Delta_E\le L_E\le h(x)+\log 2\) for \(1-x\).
At a positive limit every fixed nonzero character has height \(|c|h(x)\), so v58 applies in one variable with zero nonunit weight.
The binomial \(1-T\) has a simple zero.
Its evaluated terms have common order zero and their projective height is \(h(x)\).
In particular its Euler derivative is \(-T\), a unit at the input, so the first-order loss in v58 controls precisely the excess above one.
Estimates (B), (C) and (G) give the asserted errors, including the small-set assertion since \(\sum_{\mathfrak q\mid p}f_{\mathfrak q}/D_E\le1\).
There is no uniform positive character margin required when \(a/b\) approaches one.

The uniform error per ordered pair of roots is \(o(H_b)\), so summing over \(d^2\) pairs gives \(o(db\mu)\).
For unrestricted entries (8) bounds the sum of excesses by \(\log D\le W+d^2\log 2\), giving (13) with (10).
At or above \(\sqrt{Bd}\) the single-entry estimate holds with \(\xi=\kappa/2\) and a common vanishing relative error by selection of a worst entry.
Below it the bound after summation and division by \(mdB\mu\) is
\[
 O\left(\sqrt{d/B}+(1+\log d+\mu)/(B\mu/d)\right)=o(1).
\]
Here (11) at \(B\) also gives \(\log B=o(B\mu/d)\) and \(W_{\mathcal I}\to\infty\).
This handles arbitrary repetitions and relative sizes of the weights \(b\).
The absolute errors in (3) dominate every choice of prime sets made after seeing the data, including different choices on repeated entries.
The selected mass is bounded by the total mass on each side, so changing denominators in (6) costs \(o(1)\).
Aggregation followed by the positive excess above one is contractive in the stated weighted sum.
The bound \(C_p\le d^2\) proves (7), and \(\sum\log b\le m\log B\) handles the per-entry divisors of \(ab(b-a)\).
No bound for their union tested on every entry follows from this last calculation alone.

### Frobenius divisors and common powers

The coefficient contraction in C911 (3) applies to monic integral lists with multiplicities.
In the universal symmetric polynomial ring the powered coefficient is \(c_i^p+pH_i(c)\) with integral \(H_i\), also for \(p=2\).
A change by \(p^s\) for \(s\ge1\) thus changes the image by a multiple of \(p^{s+1}\).
Telescoping from \(b/p^j\) gives the least precision \(s_p-j+1\).
All \(d\) evaluations retain it, and division of the rational product by the corresponding prime power leaves an algebraic integer.
Summing these precisions gives (14).
Frobenius permutes the reduced multiset, giving the square sum in (16).
The common set of prime divisors of \(b\) has weight at most \(\log b=o(H_b)\), so (7) includes even the orders from entries indexed by other primes.
Together with (3) and \(|A_b|db\mu\le\sum_{A_b}W\le2|A_b|db\mu\) this gives (15) under its power hypothesis.
The distinct reciprocals \(a/b\) sum to at most the indicated harmonic sum, proving the improvement for \(|A_b|\to\infty\).
The bound on the forced divisor uses \(s_p\le\log b/\log 2\) and controls only that divisor.

At a fixed prime of the splitting field above \(p\), simultaneous powering by \(p^t\) preserves exactly the matches by injectivity of Frobenius.
The unmatched differences have order zero, giving (17).
Each initial positive depth is at least \(1/d^2\) by restriction to the pair field.
In the binomial expansion the linear and last terms have orders \(1+z\) and \(pz\), and every intermediate term has order greater than \(1+z\).
The tie may increase the depth further.
A depth at or below \(1/(p-1)\) at \(L_p\) would require every earlier depth to be strictly below it, contradicting \(p^{L_p}/d^2>1/(p-1)\).
This proves (18), including \(L_p=0\) and the possible first dyadic exception in the unramified case.
For the quadratic example the difference of the quadratics is linear and the root product is one, giving the square of the trace difference.
The ternary recurrence adds one to the order starting from one.
The successive dyadic differences start at order two and increase by one since the traces are three modulo four.
Their sums have the least of these distinct orders, yielding \(s(s+1)\) at three and \(s(s+3)\) at two after squaring and multiplying.

### Strict records, height separation and the field hypothesis

The coefficient bounds at multiplicative measure at most two give attainment at every bounded degree.
The constant two is admissible.
Failure of the gap forces infinitely many strict decreases to zero.
Below the stated threshold the endpoint and content bounds, removal of zero roots, additivity and Smyth's theorem give a reciprocal irreducible unit after a possible sign change.
For \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^n)\) and \(\gamma=N_{K/L}\alpha\), all extensions of an embedding of \(L\) agree in modulus on \(\alpha\).
Thus \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\), excluding a proper degree drop even at equal measure.
Conversely a shrinking record sequence violates the full gap.

Consequently compression leaves single roots and each label consists of exactly one inverse pair.
At ceiling one the reviewed block theorem gives independent alternating actions with \(s\gg d/\log^{212}(3d)\).
Its primitive alternatives and the separate exclusion cover the same labels and all three classical cases.
For v58 (H), even sign changes give zero pair correlations by uniformity on each block.
In the oriented alternative each block product has degree at most twice the number of blocks and measure at most \(\mu\), so strict minimality forces torsion.
Averaging exponents over the stabilizer of a maximal coordinate and removing constant block powers leaves that coordinate minus the average of the others in its block.
At most \(r-1\) of those others are occupied, giving the factor \((s-r)/(s-1)\) uniformly in the signed integers.

For fixed \(a<b\), a difference of two conjugate presentations has support at most four, so equality forces identical exponent vectors for \(s>4\).
On two labels the larger absolute entry identifies the first inverse pair and the signs of both exponents specify the two roots.
On one label the distinct positive magnitudes \(b-a,b+a\) distinguish the two possibilities and the sign specifies the first root.
Embeddings fixing the ratio therefore fix both generators, proving the field equality by separability.
Transitivity on the first label and the supported action fixing it give at least \((d/2)(s-1)\) distinct images for different labels, whether in one block or two.
The upper degree is \(d^2\), and on one label the field has degree \(d\).
Taking \(r=2\) gives the lower factor \((s-2)/(s-1)\) in (21) without any dependence on \(a/b\).
The one-label heights are exact, with the extra character restriction only for the diagonal.

A positive lower limit in (22) supplies a fixed \(\xi\) in (11).
Conversely even the smallest possible degree forces \(d^u=o(H_b)\), hence \(b/d\ge d^u\) eventually since \(\mu<1\).
For \(b\le d^{1+o(1)}\) the cost ratios are at least \(d^{u-o(1)}/\mu\) and, on distinct labels, \(d^{2u-o(1)}/\mu\).
For a bounded relative extension of degree at most \(c\), the base degree is at least \(d/c\) eventually.
For each fixed \(u>0\) the ratio of \(H'=O(H_b)\) to the base cost tends to zero, so its supremum over all indices is finite.
Adding one gives a single allowed function of \(u\) defeating every rate at every index, even along an ultrafilter there.
Failure of (22) supplies such a subsequence.
This argument concerns the specified scales and fields and gives no failure of (3) itself at smaller powers.

For fixed \(\kappa>0\), offending choices of \(b\ge d^{1+\kappa}\) along infinitely many shrinking records would contradict (15) on that subsequence.
Supply in (23) would thus imply the gap and is vacuous under a gap.
Its negation requires for each \(\eta,\kappa>0\) an actual shrinking sequence with a tail excluding every qualifying \(b\), allowing \(D_b=1\) in the logical negation.
The conditional exclusion provides no such sequence.

### Dependent rows and the divided derivatives

For any two members of \(V\), the embedding average in Lemma 4 bounds the normalized log norm of each nonzero digit difference in row \(i\) by \(t_i<\log B_i\).
Such a difference cannot be divisible by \(B_i\).
The first differing digit therefore prevents a zero encoded difference.
Its log norm divided by \(d_i\) is at most \(t_i+\log\sum_{j=0}^{r-1}B_i^j<M_i\), excluding membership in \(I_i\) by the index inequality.
These arguments still hold with upper bounds in place of \(t_i\).
The floor gives \(e^{t_i}<B_i\le2e^{t_i}\), including \(t_i=0\), and the simpler sufficient test follows.
A unit ideal cannot satisfy (24).

Within a fiber of the earlier exact rows every block difference belongs to \(G_i\).
Using the same integer coefficients on the entire vectors for this one row makes its encoded residue relative to a fixed member lie in \(H_i\).
Distinct next rows inject there.
The projection kernel contains \(\rho(G_{i+1})\), so the branching bounds multiply to at most \(|\rho(G)|\).
This accommodates arbitrary correlations without assuming coordinatewise scaling preserves \(G\).
In the repeated-row example \(B_i=q,s,q\) in order, and the respective largest encoded bounds before taking logs are \(q^r-1,s^r-1,q^r-1\).
The third coordinate repeats the first exactly, giving \(q^rs^r\) on both sides, also when a base is two.

For Corollary 5, \(n/w\to\infty\), and differences of box elements have coefficients bounded by \(L\).
Every integral coefficient in \([-L,L]\) is such a difference, so the comparison also covers the signed short pairs of v57.
The coefficient of \(Y^t\) uses \(\binom{i}{t}\beta_j^{i-t}\) for \(i\ge t\), with no factorial denominator in the integer ring.
The same envelope bounds both blocks before taking the mean.
At \(t=0\) the binomial cost vanishes.
The function \(t\log(ew/t)\) increases for \(0<t<w\) and at \(ck/\log d\) equals \(ck(1+(1+\log\log d-\log c)/\log d)\).
The remaining height term is at most \(k2^J\mu=o(k)\).
Consequently twice the upper bound in (27) lies below \((k-t)\ell\) by a fixed positive multiple of \(k\), absorbing the constant in (24).

For each \(j\), the powered polynomial is congruent to \(P\) modulo two and vanishes at \(\beta_j\).
In a multiple of \(2^{k-h}P_{[2^j]}^h\), a coefficient of order \(t\) vanishes for \(h>t\), and otherwise retains at least \(2^{k-t}\) as a divisor.
Thus every row factors through the same quotient.
Monic division gives exactly \(d\) independent coefficient residues modulo \(2^{k-h}\) at each digit \(0\le h<k\), even at repeated roots modulo two.
The resulting representatives have degree below \(w\), proving the image equality and final size in (26).
Voutier and \(2^J\mu\to0\) give \(J=O(\log\log(3d))\), hence \((J+1)(T+1)=o(k)\).
The separate target sizes then give the claimed little-oh estimate.
The strict count \(2wk\ell/3>dk(k+1)\ell/2\) for \(k>3\) concerns coefficient lists only.

For a first nonzero pair of differences at order \(t\) in a chosen level, all lower coefficients of the second difference vanish there.
The product rule leaves exactly (28).
The generator \(\beta_j\) has degree \(d\), the last exponent satisfies \(n\ge d^2\) eventually and the full-ring ideal has normalized log radical at most \(\ell\).
Thus v52 applies with \(N=2\), \(\kappa=1\), adjacent cost \(H_j\ge M/2\) and threshold \(\tau=M/2\), including equality at the transition.
For \(j\le J_0\) the difference between \(\tau\) and the mean cost is at least \(k(\ell/6-c-o(1))\), a fixed positive fraction of \(H_j\).
The mean exclusion in v52 forces exact vanishing uniformly by selection of any offending row.
With a nonzero pair both entries must then be nonzero.
The projective height of the pair is \(H_j\) and is bounded above by the same mean since the entries are integral, a contradiction.
Conversely all exact coefficients through \(T\) determine the reduced sum through \(T\) by multiplication of the truncated series.

Each fixed level bound therefore works eventually.
The increasing indices in the proof can enforce both the implication through level \(h\) and \(2^h\mu_l\le1/h\) on the same tail.
Taking the largest attained \(h\) gives the asserted increasing range without a rate.
For prescribed growing levels the available margin of order \(k\) need not be a fixed fraction of \(H_j\).
The conditional test at \(j=1,t=0\) and the general count respect this distinction.

### Sources and limits of reliance

I checked [Ope26u-U001 (J)](../literature/Ope26u/Yin_U001.md#jacobian) against the retained declaration and defining interfaces at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The unit has SHA-256 `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`.
I accept (J) at statement and applicability depth under the stated literature authorization.
The equal-field application has relative degree one and zero relative charge.
A fixed positive rate absorbs each fixed multiplier separately by (11) or the corresponding v52 bound.
Both the v58 evaluation field and the chart field in v51 are generated by finitely many elements over \(\mathbb Q\) and hence are essentially of finite type.
Representatives preserve zero, one and each fixed sum and product eventually.
Inverses keep fixed nonzero denominators nonzero there, and height inequalities give the required bound separately for each rational expression.
In v51 the initial chart entries are ratios of minors of projective height \(O(H)\).
In v58 differentiation takes place in the generated field before specialization, using \(d\log z=dz/z\).
Each application fixes a finite list with nonzero determinants before the eventual assertion for every place assignment.
This permits the maxima in the two proofs.

The generated-field height divides by the degree once.
The embedding multiplicities and relative local degree sum preserve it under extension.
At a prime above \(p\) the weight \(ef/D\) converts \(\log|z|_v\) to \(-v_{\mathfrak q}(z)\log N\mathfrak q/D\).
It converts the single step \(\log p/e\) to \(\log N\mathfrak q/D\) for a selected tuple with any nonunit entry.
At infinity the penalty is zero and multiplicities one and two count all embeddings.
The final solution invokes `relativeJacobianBound`.
The published configuration and logs concern `sharp_higher_abc` alone, with kernel acceptances and a successful comparison after separate exports despite package warnings.
They supply no separate challenge comparison for (J).
I performed no local replay or transitive Lean proof audit.

The mathematical prefixes of C933 v35, v45, v51, v52, v57, v72 and C910 v16 match the candidate digests in their reviews.
For v58 I reproduced the 72,296-byte digest in R1999 from lines 1–1097 omitting lines 755–757, later attribution and scope for the unused fourth-moment calculation.
The Laurent and character inputs here are unchanged.
R515 and R531 are self-reviews.
I checked the product convention, descent and binomial calculation directly.
I used prior independent findings only for the fixed interfaces below, including the separate reviews of the primitive group alternatives and their classical exclusion.
I did not repeat the underlying classification or external theorem proofs.
For the powering map, Milne's symmetric polynomial theorem and the distinct leading monomials in (11) apply over both \(\mathbb Z\) and \(\mathbb F_p\).
Hungerford's Frobenius lemma applies in a finite residue splitting field, and the splitting-field extension theorem applies over the pair field since \(P\) has rational coefficients.
The other standard inputs match the conventions and hypotheses used, and the radix comparisons supply no additional premise.
I found no outstanding source identification for the reviewed assertions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v79 statement](../../claims/Yin_C_G0933_v79.md#statement) | All hypotheses, conclusions (1)–(28), finite assertions and limits for variable polynomials, lists, primes and levels. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v79.md#origin) | Opening claims, project provenance and comparisons at their mathematical scope. |
| [Finding](#finding) | [Powered lists](../../claims/Yin_C_G0933_v79.md#data) | Multiplicity, (1)–(5), support, full arithmetic observation and mean exponent condition. |
| [Finding](#finding) | [Prime sets](../../claims/Yin_C_G0933_v79.md#selection) | Adaptive choices, excess for one common set, (6)–(7) and the entrywise example. |
| [Finding](#finding) | [Individual fields](../../claims/Yin_C_G0933_v79.md#proof) | Orders, normalized norms, excess and discriminant in the full rings of integers. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0933_v79.md#labels) | All identities and bounds (4)–(5) and (8)–(10), including wild ramification. |
| [Finding](#finding) | [Uniform single entry](../../claims/Yin_C_G0933_v79.md#single) | Both height limits, field cost (11), (12) and the estimate on small prime sets. |
| [Finding](#finding) | [Unbounded lists](../../claims/Yin_C_G0933_v79.md#lists) | Finite bound (13), cutoff, uniform supremum and total error including small exponents. |
| [Finding](#finding) | [Prime power divisors](../../claims/Yin_C_G0933_v79.md#frobenius) | All of (14)–(16), cross contributions, leading asymptotic and forced divisor size. |
| [Finding](#finding) | [Common powers](../../claims/Yin_C_G0933_v79.md#local) | Matching set, exact depths, tie, strict threshold, (17)–(18) and unramified comparison. |
| [Finding](#finding) | [Trace examples](../../claims/Yin_C_G0933_v79.md#quadratic) | Exact resultant and orders at three and two for every positive exponent index. |
| [Finding](#finding) | [Fields of ratios](../../claims/Yin_C_G0933_v79.md#threshold) | Records (19), separation, equality of fields, uniform (20)–(22), bounded extensions and arbitrary positive rates. |
| [Finding](#finding) | [Supply assertion](../../claims/Yin_C_G0933_v79.md#gap) | All quantifiers of (23), vacuity, negation, conditional exclusion and remaining scales. |
| [Finding](#finding) | [Lemma 4](../../claims/Yin_C_G0933_v79.md#radix) | Arbitrary additive subgroup, joint embedding bounds, floor, sufficient test and (24)–(25). |
| [Finding](#finding) | [Exact fibers](../../claims/Yin_C_G0933_v79.md#fibers) | First differing digit, strict norm comparison, conditional injection, kernel direction and sharp example. |
| [Finding](#finding) | [Corollary 5](../../claims/Yin_C_G0933_v79.md#interpolation) | Box, shift, all divided derivatives, moduli and both ranges of (26). |
| [Finding](#finding) | [Images](../../claims/Yin_C_G0933_v79.md#application) | Uniform (27), quotient, representatives, logarithmic sizes and limitation of the coefficient count. |
| [Finding](#finding) | [Exact arrays](../../claims/Yin_C_G0933_v79.md#bounded) | First surviving order, (28), mean threshold, projective contradiction, converse and diagonal choice. |
| [Finding](#finding) | [Source use](../../claims/Yin_C_G0933_v79.md#inputs) | Actual dependencies, comparison roles, earlier evidence, rate convention and external verification limits. |
| [Finding](#finding) | [Individual selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active unrestricted objective, for scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic normalization, primitive reduction and criteria for resolution. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC scope and requirement to retain the original arithmetic input. |
| [Finding](#finding) | [S4](../../strategies/Yin_S_G0004.md#periodic-lifts) | Context for the periodic quotient comparison only. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational reciprocal directions and full rank at the middle coefficient. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation scope only. |
| [Finding](#finding) | [C231 v1 products](../../claims/Yin_C_G0231_v1.md#mixed-power-resultant-identities) | Ordered pairs and repeated powers with either order of the polynomials. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, degree drop and exact multiplicity in (17)–(19). |
| [Finding](#finding) | [C231 v1 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Retained product and descent argument. |
| [Finding](#finding) | [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) | Full monic lists and precision at every prime, including two. |
| [Finding](#finding) | [C911 v1 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Coefficient scope only, without the window hypothesis. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal powering coordinates and increase from one positive precision to the next. |
| [Finding](#finding) | [C904 v244 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Contraction used in C911. |
| [Finding](#finding) | [C265 v1 (4)–(5)](../../claims/Yin_C_G0265_v1.md#old-layer-exception-threshold) | Local valuation normalized on the rational prime, tie and strict onset. |
| [Finding](#finding) | [C265 v1 selection](../../claims/Yin_C_G0265_v1.md#decision-complete-retained-proof-adoption) | Retained binomial proof. |
| [Finding](#finding) | [C906 v2 comparison](../../claims/Yin_C_G0906_v2.md#local-slope) | Ratio equal to the good prime and the exceptional first doubling. |
| [Finding](#finding) | [C906 v2 selection](../../claims/Yin_C_G0906_v2.md#decision-local-growth-on-salem-progressions) | Good-reduction comparison only. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment including constants, content, zero roots, factors, reciprocity, norm descent and equivalence. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Strict-record reduction only. |
| [Finding](#finding) | [v45 weights](../../claims/Yin_C_G0933_v45.md#weights) | Absolute norms and the normalized positive excess over the first order. |
| [Finding](#finding) | [v45 conventions](../../claims/Yin_C_G0933_v45.md#proof) | Height, index, extension and radical formulas for full rings. |
| [Finding](#finding) | [v45 (5)–(6)](../../claims/Yin_C_G0933_v45.md#field) | Determinants for one and two integral generators and uniform field cost. |
| [Finding](#finding) | [v45 counting](../../claims/Yin_C_G0933_v45.md#counting) | Comparison with counting distinct exact evaluations only. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Field and ideal estimates only. |
| [Finding](#finding) | [v58 theorem](../../claims/Yin_C_G0933_v58.md#statement) | Conditions (1), (A) and (2) and conclusions (B), (C) for one moving unit and the fixed binomial. |
| [Finding](#finding) | [v58 ultraproduct](../../claims/Yin_C_G0933_v58.md#proof) | Field of slow elements and order and height conventions. |
| [Finding](#finding) | [v58 evaluations](../../claims/Yin_C_G0933_v58.md#evaluation-field) | Finite generation, eventual laws, heights and nonzero denominators. |
| [Finding](#finding) | [v58 maxima](../../claims/Yin_C_G0933_v58.md#jacobians) | Fixed lists, reference tuple, rate and the single prime charge in (5). |
| [Finding](#finding) | [v58 slow field](../../claims/Yin_C_G0933_v58.md#slow) | Derivations and shortest relation at the scope needed for a unit of positive relative height. |
| [Finding](#finding) | [v58 differentiation](../../claims/Yin_C_G0933_v58.md#derivatives) | Fixed coefficients and (6) for the Euler derivative of the binomial. |
| [Finding](#finding) | [v58 (G)](../../claims/Yin_C_G0933_v58.md#small-sets) | Arbitrary sets of prime ideals of negligible normalized weight. |
| [Finding](#finding) | [v58 heights](../../claims/Yin_C_G0933_v58.md#heights) | Product formula, common order, squarefree excess and sequential conclusions. |
| [Finding](#finding) | [v58 record hypotheses](../../claims/Yin_C_G0933_v58.md#records) | Strict drops and inverse pairs with full power degree. |
| [Finding](#finding) | [v58 (H)](../../claims/Yin_C_G0933_v58.md#galois) | Uniform character height for support at most four, both signed actions and torsion under minimality. |
| [Finding](#finding) | [v58 selection](../../claims/Yin_C_G0933_v58.md#decision-varying-laurent-coefficients-and-product-fields) | Laurent and character inputs, separate from the later attribution for (15). |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Compression, product and quotient tests and inverse pairs. |
| [Finding](#finding) | [C345 v264 (2)](../../claims/Yin_C_G0345_v264.md#block) | Joint degree and rank-two bound with exponent 212. |
| [Finding](#finding) | [C345 v264 selection](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Block-size input only. |
| [Finding](#finding) | [C345 v268](../../claims/Yin_C_G0345_v268.md#statement) | Uniform primitive alternatives on every minimal block. |
| [Finding](#finding) | [C345 v268 selection](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Reviewed alternatives used by v270. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | Exclusion of all three subspace cases at the same measure ceiling. |
| [Finding](#finding) | [C345 v269 selection](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Separate reviewed exclusion used by v270. |
| [Finding](#finding) | [C345 v270 (1)](../../claims/Yin_C_G0345_v270.md#statement) | Independent natural alternating factors and size of each block at ceiling one. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Size bound, projections and exclusion of linked blocks. |
| [Finding](#finding) | [C345 v270 selection](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Reviewed action on the actual labels. |
| [Finding](#finding) | [C345 v274 signs](../../claims/Yin_C_G0345_v274.md#statement) | Dichotomy for reciprocal units without torsion quotients. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Supported double flips or compatible pure alternating actions. |
| [Finding](#finding) | [C345 v274 products](../../claims/Yin_C_G0345_v274.md#fields) | Degree and height bound forcing torsion on records. |
| [Finding](#finding) | [C345 v274 selection](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Alternatives and oriented product bound only. |
| [Finding](#finding) | [C345 v276 correlation](../../claims/Yin_C_G0345_v276.md#inversions) | Mean absolute logarithm and extraction of one coordinate. |
| [Finding](#finding) | [C345 v276 selection](../../claims/Yin_C_G0345_v276.md#decision-bounded-radicals-of-monomials-reviewed) | First sign correlation only. |
| [Finding](#finding) | [v57 setting](../../claims/Yin_C_G0933_v57.md#statement) | Unit, powers, fields and original rank. |
| [Finding](#finding) | [v57 blocks](../../claims/Yin_C_G0933_v57.md#blocks) | Coefficient norm, widths, shift and congruence in (4). |
| [Finding](#finding) | [v57 ideal digits](../../claims/Yin_C_G0933_v57.md#colon) | Monic division, coefficient moduli and full image in degree below the width. |
| [Finding](#finding) | [v57 supply](../../claims/Yin_C_G0933_v57.md#supply) | Parameters at \(k=d\) and the proposed nonzero test at level one. |
| [Finding](#finding) | [v57 selection](../../claims/Yin_C_G0933_v57.md#decision-simultaneous-contour-obstruction) | Interpolation inputs only. |
| [Finding](#finding) | [v52 setting](../../claims/Yin_C_G0933_v52.md#statement) | Full ring, two powers, last exponent, radical and mean with truncation by one. |
| [Finding](#finding) | [v52 (1)](../../claims/Yin_C_G0933_v52.md#costs) | Single adjacent cost and threshold at and above the transition. |
| [Finding](#finding) | [v52 (3)](../../claims/Yin_C_G0933_v52.md#nonzero) | Uniform exclusion for a nonzero value with a fixed relative margin in mean. |
| [Finding](#finding) | [v52 exact rows](../../claims/Yin_C_G0933_v52.md#proof) | Power scale, field error and exact relation costs. |
| [Finding](#finding) | [v52 levels](../../claims/Yin_C_G0933_v52.md#separation) | Gap argument through v51 and determination of the last level. |
| [Finding](#finding) | [v52 mean bound](../../claims/Yin_C_G0933_v52.md#mean) | Complementary annihilator argument for the nonzero-value exclusion. |
| [Finding](#finding) | [v52 selection](../../claims/Yin_C_G0933_v52.md#decision-all-fixed-lengths-and-nonzero-values) | Mean exclusion in the two-term full-ring case. |
| [Finding](#finding) | [v51 setting](../../claims/Yin_C_G0933_v51.md#statement) | Scale, local forms and the finiteness hypothesis. |
| [Finding](#finding) | [v51 determinant](../../claims/Yin_C_G0933_v51.md#joint) | Fixed chart field, contractions and inequality (4). |
| [Finding](#finding) | [v51 evaluations](../../claims/Yin_C_G0933_v51.md#proof) | Heights of chart entries and individual rational expressions. |
| [Finding](#finding) | [v51 choices](../../claims/Yin_C_G0933_v51.md#charts) | Finite nonzero determinants fixed before choosing a chart at each place. |
| [Finding](#finding) | [v51 local terms](../../claims/Yin_C_G0933_v51.md#local) | Penalty inside and outside the prime set. |
| [Finding](#finding) | [v51 summation](../../claims/Yin_C_G0933_v51.md#sum) | Product formula and finiteness for the required gap. |
| [Finding](#finding) | [v51 units](../../claims/Yin_C_G0933_v51.md#units) | Full-ring congruence kernels, radical margin and exact rows. |
| [Finding](#finding) | [v51 unit argument](../../claims/Yin_C_G0933_v51.md#unit-proof) | Complementary minima, tolerances and eventual vanishing. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Unit input to v52 through the relative Jacobian inequality. |
| [Finding](#finding) | [C926 v37 attribution](../../claims/Yin_C_G0926_v37.md#sources) | Classical integer radix in AR14 only. |
| [Finding](#finding) | [v64 comparison](../../claims/Yin_C_G0933_v64.md#statement) | Nonvanishing by the first differing digit in (2). |
| [Finding](#finding) | [v60 comparison](../../claims/Yin_C_G0933_v60.md#pair) | The separate two-sign conclusion at one power. |
| [Finding](#finding) | [v72 comparison](../../claims/Yin_C_G0933_v72.md#descent) | Discriminant bound for loss under relative norms only. |
| [Finding](#finding) | [v72 square example](../../claims/Yin_C_G0933_v72.md#obstruction) | Different moving polynomial and simultaneous square values. |
| [Finding](#finding) | [v72 selection](../../claims/Yin_C_G0933_v72.md#decision-powered-sums-and-prime-descent) | Comparison of composition and unrestricted supports only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, multiplicities and the nonzero measure-one criterion. |
| [Finding](#finding) | [Smy08 limitation](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Powering can lower degree and lose multiplicity in a minimal polynomial. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold for the monic irreducible record. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2, resultant product with monic first polynomial and multiplicities. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders, absolute norms and division by ramification for the local convention. |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for all primes in a finite separable extension and the value group. |
| [Finding](#finding) | [Conrad](../literature/Con26g/Yin_U001.md#con26g-u001) | Norm of the different and lower bound on each different exponent. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for degree at least two, used at both exponent scales and to bound the number of levels. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/Yin_U006.md#hun74-u006) | V.5, Lemma 5.5 for injectivity and the action on the finite splitting field. |
| [Finding](#finding) | [Amoroso and David](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 with two independent labels and the absolute joint degree, through C345 v264. |
| [Finding](#finding) | [Liebeck and Shalev](../literature/LS99/Yin_U001.md#almost-simple) | Theorem 1.3 alternatives as used in the reviewed primitive input. |
| [Finding](#finding) | [Classical cases](../literature/LS99/Yin_U001.md#subspace-action) | Scope of the three types in Section 1.1 at the v268 and v269 interface. |
| [Finding](#finding) | [Conrad edition](../literature/Con26g/readme.md#author-edition) | Author notes and page correspondence. |
| [Finding](#finding) | [Sutherland edition](../literature/Sut21c/readme.md) | MIT 18.785, Fall 2021, Lecture 6. |
| [Finding](#finding) | [Mahler edition](../literature/Mah64/readme.md) | Page correspondence for the 2019 facsimile. |
| [Finding](#finding) | [Milne edition](../literature/Mil22/readme.md#editions) | Kea Books pagination of the 2022 edition. |
| [Finding](#finding) | [Conrad 4.8](../../literature/pdf/Con26g--author.pdf#page=11) | Absolute discriminant for every number field. |
| [Finding](#finding) | [Conrad (4.12)](../../literature/pdf/Con26g--author.pdf#page=18) | Lower inequality including wild primes. |
| [Finding](#finding) | [Principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 on field norms and multiplicativity. |
| [Finding](#finding) | [Prime and extended ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 for residue and extension degrees. |
| [Finding](#finding) | [Additive index](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for nonzero ideals of the full integer ring. |
| [Finding](#finding) | [Absolute ideal norm](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 on positive generators and absolute principal norms. |
| [Finding](#finding) | [Voutier original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict lower bound \(2/\log^3(3d)\) on total logarithmic measure. |
| [Finding](#finding) | [Splitting fields](../../literature/pdf/Hun74.pdf#page=286) | V.3.8, printed pp. 260–261, extension of an embedding of the pair field to the splitting field. |
| [Finding](#finding) | [Frobenius](../../literature/pdf/Hun74.pdf#page=306) | V.5.5, printed p. 280, powers in characteristic \(p\) and automorphisms of finite fields. |
| [Finding](#finding) | [Hadamard bound](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, complex determinant estimate applied after transposition. |
| [Finding](#finding) | [Symmetric polynomials](../../literature/pdf/Mil22.pdf#page=110) | Theorem 5.36 and leading monomials (11), printed pp. 99–101, over the integers and the prime field. |
| [Finding](#finding) | [Arnold and Roche](../../literature/pdf/AR14--arxiv-v2.pdf#page=1) | Section 1, pp. 1–2, ordinary Kronecker substitution as a comparison. |
| [Finding](#finding) | [OpenAI family 383](../literature/Ope26u/readme.md#edition) | Fixed revision and distinction between the challenge and the solution. |
| [Finding](#finding) | [Ope26u heights](../literature/Ope26u/Yin_U001.md#normalization) | Projective normalization in (2), finite minimum orders and complex multiplicities. |
| [Finding](#finding) | [Relative Theorem B](../literature/Ope26u/Yin_U001.md#equal-field) | Identity extension and separate scope of the final result. |
| [Finding](#finding) | [Ope26u (J)](../literature/Ope26u/Yin_U001.md#jacobian) | Statement, evaluations, fields, scales, nonzero tuples and determinants, error and place quantifiers. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Absolute height, generated field, relative degree, rates, single step and weights. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Direct theorem entry and the absence of an independent challenge comparison for this input. |
| [Finding](#finding) | [Solution evidence](../literature/Ope26u/Yin_U001.md#evidence) | Outside verification and limitations for the final solution. |
| [Finding](#finding) | [Mathlib revision](../literature/The26c/readme.md#edition) | Pinned height conventions for the recorded source. |
| [Finding](#finding) | [Tuple height](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, local maxima and logarithm. |
| [Finding](#finding) | [Number field height](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, infinite multiplicities and the finite ideal factor. |
| [Finding](#finding) | [Jacobian declaration](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, type and direct proof entry by transfer. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, variable-rate quantifiers and all hypotheses and conclusions of the relative inequality. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost of the base and relative ramification charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm of absolute discriminant divided by degree. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four eventual laws and one step per selected nonunit tuple. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, normalization on nonzero elements. |
| [Finding](#finding) | [Element height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, generated field, adjoining one and normalization. |
| [Finding](#finding) | [Places](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values and weights. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, final theorem invokes the relative Jacobian declaration. |
| [Finding](#finding) | [Sutherland report](../literature/Sut26/readme.md#edition) | Identification and scope of the published verification artifacts. |
| [Finding](#finding) | [Comparator configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Selected theorem, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16, reported acceptances by four external kernels and the default kernel. |
| [Finding](#finding) | [Comparison log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Separate exports, package warnings, reported acceptance and exit status. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 v1, used only for the full multiplicities and norm descent. |
| [Finding](#finding) | [R531](Yin_R_G0531_v1.md#current-primitive-escape-finding) | Self-review of C265 v1, restricted to the threshold, possible tie and later increments. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coverage of the coefficient contraction in C904 v244. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent check of the coefficient precision in C911 v1 (3). |
| [Finding](#finding) | [R1134](Yin_R_G1134_v1.md#local-finding) | Independent good-reduction comparison at the local finding only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the observation space in C910 v16. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent review and bindings for the strict-record reduction of v35. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, descent, endpoint conditions and the converse for shrinking records. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent review of v45 ideal weights, extension, determinant and field error. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Independent compression and uniform block-size bound. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Independent coverage of the primitive alternatives on minimal blocks. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separately reviewed exclusion of all three classical subspace actions. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Independent coverage of the direct product action, conditional on the separately checked exclusion. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Independent coverage of signed lifts, oriented products and the least-degree condition. |
| [Finding](#finding) | [R562 v276](Yin_R_G0562_v276.md#finding) | Independent check of the first correlation on each even sign group. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent determinant and unit application in v51, including the fixed-list source scope. |
| [Finding](#finding) | [R1992](Yin_R_G1992_v1.md#finding) | Independent v52 mean threshold and its v51 inputs in the full-ring case. |
| [Finding](#finding) | [R1997](Yin_R_G1997_v1.md#finding) | Independent v57 block parameters, integral quotient and nonzero test. |
| [Finding](#finding) | [R1999](Yin_R_G1999_v1.md#finding) | Independent v58 coverage of (A)–(C), (G), (H), evaluation fields and source limits. |
| [Finding](#finding) | [R2019](Yin_R_G2019_v1.md#finding) | Independent evidence for the v72 comparisons and identification of the v58 attribution addition. |
