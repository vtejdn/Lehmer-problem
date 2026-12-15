---
author: Yin
---

# The radical of a power minus one and exceptional exponents

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T06:49 UTC I found the full mathematical argument of [C933 v1](../../claims/Yin_C_G0933_v1.md#statement) supported at its stated scope.
The interval estimate (2) and the extension bound (3) are unconditional.
The uniform limit (4) for \(H_n\ge d^\rho\) and its consequence \(W_n(N)=o(n\mu)\) for every exponent in the stated intervals as \(d\to\infty\) use (H).
The proof establishes neither (H) nor the selection in (21).

I reviewed this for Yin in a fresh agent context outside proof development, with no collaborator dialogue or role in any repair.
I verified the supplied working-file SHA-256 `F68CE5993C139BF8FB2B1B1E65B368E8F571C39CEED5D7C6746DECAC36FA03FF` before reading the candidate.
I received the assignment and fixed locator, read the applicable rules and Task scope, then examined the pre-decision text, the relevant arguments and source passages.
I formed my own findings before reading the dependency decisions and their reviews.
I then checked the earlier coverage and compared the numerical conventions with the prose in Ope26u.
This finding covers the identified text through the gap test, with no assessment of a later decision or a claim of Task completion.

### From the two norm formulas to the first contributing index

The marked unit determines its monic minimal polynomial.
The original field retains every embedding even when distinct conjugates have equal powers.
Nontorsion ensures that the norm and every distance inside a logarithm are nonzero.
For the conjugates outside the disk, factoring out their \(n\)-th powers gives exactly \(n\mu\) in (5).

Distinct roots of unity of orders at most \(2N\) have circular separation at least \(1/(4N^2)\) in turns and chordal separation at least \(1/N^2>2r\).
Thus the assignments are unique for the entire interval.
When an assigned order divides \(n\), the geometric sum has modulus between \(n/2\) and \(n\) by the stated bound on its difference from \(n\).
Otherwise a distance \(|1-w_i^n|<r/4\) would give a principal logarithm \(s\) with \(|s|<r/2\), and the root \(w_i e^{-s/n}\) would lie within \(2|s|/n<r\).
This would force an assignment of order dividing \(n\).
The error in (6) is therefore \(O(\log(2N))\) per embedding for **all** integers \(1\le n\le2N\).

At each prime ideal the cofactor prime to \(p\) preserves the valuation because the geometric sum reduces to that cofactor.
Consequently the divisor sum of the claimed cyclotomic valuations telescopes to \(b_{v_p(n)}\) when the order divides \(n\), and vanishes otherwise.
This also determines the individual layers uniquely.
In integer valuations the competing terms in the lift have orders \(e+b_j\) and \(pb_j\), with all intermediate terms strictly above \(e+b_j\).
The increments are positive.
A tie requires \(e=(p-1)p^j b_0\) since all previous steps multiply the valuation by \(p\).
It occurs at most once and implies \(p^{j+1}\le2e\).
For \(e=1\) only \(p=2,j=0,b_0=1\) permits cancellation.

Subtracting one copy at the first return and all the excesses in (9) leaves between zero and \(e\,v_p(n)\) per ideal.
Weights \(f\log p\) and \(\sum_{\mathfrak p\mid p}ef=d\) give (10).
With \(D_q=A_q+J_q\), (11) thus expresses the deficit as a sum of nonnegative \(D_q\) up to an absolute error \(O(d\log(2N))\).
Using the same assignments at \(n=q\), even below \(N\), gives \(D_q\le q\mu+O(d\log(2N))\) since the other terms and \(R_q\) are nonnegative.

### Uniform count for real \(N\ge d^{1+\kappa}\)

Here \(1-2\gamma=1/(1+\kappa)\), so \(d/Q\le N^{-\gamma}\).
Voutier's bound on the original degree gives
\[
 \frac{d\log(2N)}{Q\mu}\ll N^{-\gamma}\log^4(3N)=o(1).
\]
The product bound for the divisor count in the proof gives \(\tau(n)\ll_\kappa N^{\gamma/2}\) throughout the interval, with only finitely many small prime factors requiring constants.
Consequently the sum for \(q\le Q\), divided by \(n\mu\), is \(O_\kappa(N^{-\gamma/2})\).
The error in (11) is also negligible on this scale, and \(D_q\le2q\mu\) for \(Q<q\le2N\) once \(N\) is large enough.

For (15) the reduced trace pairing kills the nilradical because multiplication by any product with a nilpotent is nilpotent.
The reduced quotient has dimension \(\sum f\), so at least \(\sum(e-1)f\) rows can be made divisible by \(p\) without changing the determinant valuation.
In (16) the power-basis index is squared and \(|N_{K/\mathbb Q}P'(\alpha)|=|\operatorname{disc}P|\) by multiplication of root differences.
Squaring the product of the Vandermonde row bounds gives the upper bound \(d^d\exp(2(d-1)\mu)\).
Counting ramified ideals by (15) and ideals dividing \(P'(\alpha)\) by its norm gives (17), even with overlap or a nonmaximal power order.
The simple-root condition tests only the chosen residue root.

The archimedean assignments and unramified binary cancellations each supply at most \(d\) indices.
Any remaining cancellation with \(q>Q\) has \(o_{\mathfrak p}\ge q/(2d)>N^\gamma/2\), while an initial term has \(o_{\mathfrak p}=q\).
Thus each relevant ideal costs at least \((\gamma/2)\log N\) in log norm for large \(N\).
The budget in (17) is \(O(d\log N)\) since \(\mu\le1\).
For \(p\le Y\) the budget is at most \(dY\log Y=O_{L_0}(d\log N)\).
Each ideal contributes at most two indices, so \(\#\mathcal B\ll_{\kappa,L_0}d\) regardless of valuation depth.

Counting all positive multiples up to \(2N\) gives
\[
 \sum_{N\le n\le2N}\ \sum_{\substack{q\mid n\\q\in\mathcal B}}D_q
 \le \sum_{q\in\mathcal B}(2N/q)(2q\mu)=4N\mu\,\#\mathcal B .
\]
Each threshold violation costs more than \(\eta N\mu/3\), giving at most \(12\#\mathcal B/\eta\) exceptional integers.
Among \(q>Q\) outside \(\mathcal B\), the only initial terms omitted by \(W_n(N)\) have \(p>Y\ge2\) dividing \(n\).
Their orders divide \(n/p\) even if \(p^2\mid n\).
For each such \(p\) their sum is bounded by \(\log C_{n/p}\), and there are at most \(\log(2N)/\log Y\) distinct such primes.
After division by \(n\mu\) the first bound in the last line of (19) tends to \(1/L_0\) since \(\log Y\sim\log\log N\), and the second tends uniformly to zero by (13).

Taking \(L_0>6/\eta\) leaves a third of the tolerance for (19) once \(N\) is sufficiently large, a third for (18) outside its exceptions and a third for (14) together with the absolute error.
Subtracting the subsum \(W_n(N)\) permits overcounting in these upper bounds and leaves only the error capable of a negative contribution.
This proves the two-sided estimate including composite exponents and both endpoints.
All thresholds depend only on \(\kappa,\eta\).
Below their maximum \(N_0\), the interval contains at most \(N_0+1\) integers, absorbed in \(B_{\kappa,\eta}d\).
There is no upper restriction on \(N\), including for fixed small degree.

### Field change, conditional limit and the remaining selection

A common scalar adds cancelling log norms to the two parts of the height and shifts all orders equally.
In an extension of relative degree \(s\), orders multiply by the relative ramification index, so the support lifts to every prime above it.
Using \(\sum e_{\rm rel}f_{\rm rel}=s\) over each base prime leaves the weight \((e_{\rm rel}-1)\log\mathrm N\mathfrak P/(sd)\) in the difference of radicals.
The absolute ramification index dominates the relative one, giving (3) by (15), including equality of radicals for unramified support.
A field cost \(o(H_n)\) as specified thus permits only \(o(H_n)\) savings.

The three nonzero coordinates sum to zero, with \(\alpha^n,-1\) units and \(1-\alpha^n\) integral.
Hence the finite height term vanishes, the radical is \(R_n/d\), and the triangle inequality gives \(H_n\le h(x_n)\le H_n+\log2\).
Inequality (16) gives \(\delta_K\le\log d+2\mu\) unconditionally.
Applying (H) over \(K\) and multiplying by \(d\) gives (20).
For fixed \(\varepsilon>0\) and \(0<u<\rho\) its error divided by \(n\mu\) is \(O_{\varepsilon,u}(d^{u-\rho}(1+\log d))\) uniformly for \(H_n\ge d^\rho\).
The ratio \(R_n/(n\mu)\) is at most \(1+\log(2)/H_n\) by (5) and ideal factorization.
Taking the lower limit before sending \(\varepsilon\) to zero proves (4).
Voutier gives \(H_n\ge d^{\kappa/2}\) eventually on every allowed interval, so \(0\le W_n(N)\le\log C_n-R_n\) yields the conditional conclusion even on the exceptional set.

For \(1<M(f)<2\), multiplicativity forces unit content and allows a choice of irreducible factor with positive logarithmic measure.
The factor \(X\) has logarithmic measure zero, and the chosen factor's leading and nonzero constant coefficients have absolute values bounded by its multiplicative measure, hence equal to one.
A linear unit factor would be torsion.
The chosen logarithmic measures still shrink to zero, so (13) forces the degrees to diverge.
On each such sequence, the supremum of \((1-R_n/(n\mu))_+\) over \(H_n\ge d^\rho\) exists in \([0,1]\) since arbitrarily large integer exponents are available and \(R_n\ge0\).
A positive limsup for one fixed \(\rho\) gives witnesses on a subsequence at a strictly smaller positive threshold, without requiring attainment.
Conversely (21) gives a limsup at least \(\theta\).
Thus convergence to zero for every fixed \(\rho>0\) negates precisely that selection on the given sequence.
Under (H), (20) excludes (21) by taking \((1+\varepsilon)(1-\theta)<1\).

A witness has \(n\ge d^{1+\rho}\), so the lower dyadic endpoint exceeds \(n/2\) and eventually dominates \(d^{1+\rho/2}\).
Estimate (2) forces the stated half-deficit in \(W_n(N)\) only outside its exceptions.
In the reverse direction (5) and (10) give a relative deficit at least \(\theta-\log(2)/H_n\) from \(W_n(N)\ge\theta n\mu\).
The interval count allows adaptive exceptional choices.
It neither forces a witness on every shrinking sequence nor constructs such a sequence, leaving both alternatives of G0001 open.

### Sources and limits of reliance

I checked Voutier's Corollary 2 in the author version for nonzero nontorsion numbers of degree at least two and accept its strict lower bound on \(d h(\alpha)\) at statement scope.
I did not audit its proof.
Smyth's normalization agrees with the total measure used here.
The Conrad and Mahler attributions match the two discriminant bounds proved locally.
Stewart's distance comparison requires no use of his exceptional count or the disputed range in his display (4.7).
For the FM26 comparison the quotient \((\mathrm N\mathfrak p-1)/o_{\mathfrak p}\) is prime to \(p\), so a non-Wieferich ideal has \(b_0=1\).
Two distinct ideals exchanged by inversion can likewise give a square norm with zero excess when both have depth one.

The earlier findings in R527, R531 and R574 are self-reviews of their respective inputs.
R1668 independently reviews the separate observation problem.
I checked the interfaces directly and found no unresolved mathematical or attribution issue for the stated implications.
The numerical hypothesis agrees with the equal-field prose for \(r=2,b=1\).
ZY26 displays coefficient two with a nonvanishing condition and does not by itself supply (H).
I used no proof of (H), audited no Lean material and made no code comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v1.md#statement) | Entire claim for nontorsion units in the original field, with total measure, multiplicities and all interval quantifiers. |
| [Finding](#finding) | [Initial excess](../../claims/Yin_C_G0933_v1.md#initial-excess) | Exact filters and weights in (1), uniform absolute error and exceptional count in (2). |
| [Finding](#finding) | [Numerical hypothesis](../../claims/Yin_C_G0933_v1.md#hypothesis) | Projective conventions, parameter order, uniformity and absence of an exceptional set assumed in (H). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0933_v1.md#application) | Unconditional (3), conditional (4) and the uniform consequence for all interval exponents. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_G0933_v1.md#argument) | Whole proof of (2) by contributions retained at multiples of a common index. |
| [Finding](#finding) | [Archimedean part](../../claims/Yin_C_G0933_v1.md#archimedean) | (5)–(6), separation, logarithm estimate, fixed assignments and uniformity down to one. |
| [Finding](#finding) | [Finite part](../../claims/Yin_C_G0933_v1.md#finite) | (7)–(10), individual lifts, ties, binary and ramified cases and weighted remainder. |
| [Finding](#finding) | [Decomposition](../../claims/Yin_C_G0933_v1.md#decomposition) | (11)–(14), first-index bound, degree range and uniform small-divisor error. |
| [Finding](#finding) | [Discriminants](../../claims/Yin_C_G0933_v1.md#discriminants) | (15)–(17), trace nullity, power-basis index, derivative and union bound. |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0933_v1.md#count) | All groups of large indices, multiplicities in (18), primes dividing the exponent in (19), absolute error and bounded real intervals. |
| [Finding](#finding) | [Field cost](../../claims/Yin_C_G0933_v1.md#field-cost) | Relative indices, discriminant cost, (20), order of limits and all-exponent excess bound under (H). |
| [Finding](#finding) | [Gap test](../../claims/Yin_C_G0933_v1.md#gap-test) | Factor reduction, (21), exact sequencewise negation, dyadic transfer, converse and remaining obstruction. |
| [Finding](#finding) | [C256 v1, norm](../../claims/Yin_C_G0256_v1.md#content-versus-ideal-norm) | (1) and (3) for the full ideal norm and the original embeddings. |
| [Finding](#finding) | [C256 v1, lifting](../../claims/Yin_C_G0256_v1.md#fixed-prime-actual-growth) | Prime-to-\(p\) equality in (8) after multiplication by the ramification index. |
| [Finding](#finding) | [C265 v1, layers](../../claims/Yin_C_G0265_v1.md#primitive-cyclotomic-local-layers) | Individual ideal valuations before taking norms, including repeated reduction. |
| [Finding](#finding) | [C265 v1, critical equality](../../claims/Yin_C_G0265_v1.md#old-layer-exception-threshold) | (4)–(5) with \(b_j=e u_j\), including the exact tie and first doubling. |
| [Finding](#finding) | [C256 v1, local table](../../claims/Yin_C_G0256_v1.md#finite-exact-local-cyclic-table) | Background to C265 on residue orders and prime-to-\(p\) cofactors only. |
| [Finding](#finding) | [C254 v1](../../claims/Yin_C_G0254_v1.md#ramified-valuation-capture) | Normalized binomial bound (3) behind C256, with \(p=2\) included. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and absolute height, checked against (2)–(5) on pp. 322–323. |
| [Finding](#finding) | [Smyth, author version](../../literature/pdf/Smy08.pdf#page=1) | Product and height conventions on PDF pp. 1–2. |
| [Finding](#finding) | [Vou96-U001](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for (13), growth of the power height and exclusion of bounded degrees. |
| [Finding](#finding) | [Voutier, author version](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Corollary 2 on p. 4 with the normalization on p. 1 and hypotheses on pp. 3–4, statement only. |
| [Finding](#finding) | [Con26g-U001](../literature/Con26g/Yin_U001.md#con26g-u001) | Attribution of (15), checked against Theorem 4.8 and (4.12) on pp. 11 and 18. |
| [Finding](#finding) | [Conrad, different](../../literature/pdf/Con26g--author.pdf#page=11) | Norm of the different in Theorem 4.8 and the lower exponent bound on p. 18. |
| [Finding](#finding) | [Mah64, Theorem 1](../../literature/pdf/Mah64--reprint.pdf#page=6) | Attribution of (16) for degree at least two on p. 261, reprint p. 636. |
| [Finding](#finding) | [Ste13](../literature/Ste13/readme.md#ste13-discovery-screen) | Comparison only with the conjugate normalization and distances in §4, pp. 5–6. |
| [Finding](#finding) | [Stewart, author manuscript](../../literature/pdf/Ste13.pdf#page=5) | Section 4, pp. 5–6, for the distance comparison only. |
| [Finding](#finding) | [Ste77-U001](../literature/Ste77/Yin_U001.md#ste77-imprimitive-bound) | Distinct large-index bound cited in the C265 background, unused in the count. |
| [Finding](#finding) | [FM26](../literature/FM26/readme.md#fm26-s8-initial-depth-screen) | Definition and direction of the conditional counts on pp. 2–4, with no transfer of their hypotheses. |
| [Finding](#finding) | [Fellini and Murty, preprint](../../literature/pdf/FM26.pdf#page=2) | Non-Wieferich condition for unit bases and Theorems 1.2–1.4 on pp. 2–4, comparison only. |
| [Finding](#finding) | [C361 v1](../../claims/Yin_C_G0361_v1.md#primitive-inversion-orbits) | Comparison for the two-ideal orbit with equal valuation and residue degree. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the observation problem compared with the marked unit. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on reciprocal perturbations only. |
| [Finding](#finding) | [Limits of the rank test](../../claims/Yin_C_G0910_v16.md#filters) | Full input versus processing a prescribed compressed list. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | Date and SharpHigherABC section of the retained report for provenance only. |
| [Finding](#finding) | [ZY26 v1](../../literature/pdf/ZY26.pdf#page=11) | Proof of Proposition 6.2 in §6.4 and reference number 5 on p. 12, for the displayed specialization only. |
| [Finding](#finding) | [Ope26u-U001, equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Numerical prose for three coordinates, \(b=1\) and vanishing relative term, as a comparison only. |
| [Finding](#finding) | [Ope26u-U001, conventions](../literature/Ope26u/Yin_U001.md#normalization) | Height and radical formulas for a unit triple, with the last two coordinates interchanged. |
| [Finding](#finding) | [Ope26u-U001, comparisons](../literature/Ope26u/Yin_U001.md#comparisons) | Scope of the ZY26 comparison only. |
| [Finding](#finding) | [R527 v1, cyclic norms](Yin_R_G0527_v1.md#current-cyclic-table-finding) | C256 self-review for ideal weights and lifting. |
| [Finding](#finding) | [R527 v1, ramification](Yin_R_G0527_v1.md#current-ramified-capture-finding) | C254 self-review for the elementary lift. |
| [Finding](#finding) | [R531 v1](Yin_R_G0531_v1.md#current-primitive-escape-finding) | C265 self-review for individual layers and cancellation. |
| [Finding](#finding) | [R574 v1](Yin_R_G0574_v1.md#current-primitive-inversion-cost-finding) | C361 self-review for the paired-ideal comparison. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Independent C910 v16 coverage of the observation boundary only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective for the scope comparison. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and the limits of a sufficient condition. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives over all nonzero integer polynomials, solely to delimit what the gap test establishes. |
