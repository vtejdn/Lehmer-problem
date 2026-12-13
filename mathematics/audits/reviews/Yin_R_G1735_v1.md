---
author: Yin
---

# Independent review of the two perturbed polygon estimates in C0917 v139

## Finding

**I recommend acceptance of (2) and (3) at their stated scopes.**
I found no mathematical gap or unresolved necessary input in the [fixed candidate](../../claims/Yin_C_G0917_v139.md#statement).
On the shorter interval one prescribed integer list has bounded total error and unbounded last-octave mass.
On the longer interval bounded local norm for even one sequence of admissible lists would force all exterior moduli of the fixed \(Q\) to coincide.
The proof gives no converse for equal moduli.

At 2026-12-13T11:19 UTC I reached this finding for Yin, the human record author, as a separate Codex reviewer outside proof development and repair.
I reviewed all 311 lines of `mathematics/claims/Yin_C_G0917_v139.md`, 19,305 bytes, SHA-256 `F91FA0CFFEF9E05D0DFFB908FBD9B6B7F77D0E1E45DC78AE85E993A2772175C0`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the working input independently of that base.
I received the fixed assignment and checking scope without proposer discussion, defense or a prior verdict.
I reconstructed the argument and checked the mathematical premises and their uses before consulting the earlier project findings below.
This is a whole-proof mathematical review, without proof-assistant verification, adoption or Task completion.

### Quantifiers, locations and total measure

Reciprocity pairs the nonzero roots by inversion, with no fixed point or circle root, so \(s=\#E=d/2>0\).
The reversed factorization has constant one and gives \(Q(z)=\prod_a(1-az)\).
Separability gives distinct factors and symmetric integral power sums give \(T_j\in\mathbb Z\), including \(T_0=d\).
The [total logarithm](../literature/Den09/Yin_U001.md#mahler-measure) counts the \(s\) exterior depths with no division by \(d\).

Fix the monic irreducible reciprocal \(Q\in\mathbb Z[z]\) of the statement first.
For every sufficiently large odd prime the perturbations are exactly \(d_a=p a^{-L}\), including their phases, with
\[
  40\log p\le\lambda L<40\log p+4\lambda,\qquad
  \max_{a\in E}|d_a|\le p^{-39}.
\]
The freedom is one lift per powered occurrence, subject to joint conjugation invariance, and the choices may vary with \(p\).
On the unit circle \(|a|-1>|d_a|\) eventually.
At \(z=\xi(1+w/p)\) with \(a\xi^p=1\), the nonlinear remainder is at most \(e^{|w|}-1-|w|=O(|w|^2)\).
Thus on \(|w|=4|d_a|\) the original modulus is at least \(2|d_a|>|d_a z|\).
The original separation \(2|\xi|\sin(\pi/p)\) eventually exceeds \(8|\xi||d_a|/p\), twice the disk radius.
Both [disk comparisons](../literature/Sha23/Yin_U001.md#rouche-disk) apply to polynomials, giving all \(p\) zeros inside and one simple zero per small disk.
No separation between different lists is needed.

For a zero \(\zeta\), the powered depth is \(-\log|\zeta|=(\log|a|+O_Q(|d_a|))/p\).
The absolute product of the zeros is \(1/|a|\), so their depths sum exactly to \(\log|a|\).
Conjugate lists pair and a real reciprocal admits a real odd root.
Each lift divides its depth by \(p\), giving \(\mu=m(Q)/p\).
Pairing lifts with inverses gives a monic real reciprocal polynomial.
The signed list counts both depths before weighting, giving \((1+1/p)m(Q)\), eventually in the fixed window precisely when \(m(Q)<M_0\).
Only the conventions of [v136 (1)–(2)](../../claims/Yin_C_G0917_v136.md#statement) are used here.
At both horizons its deep count is \(sp\) eventually, since the powered depths times \(N\) are at least \(40\log p-o(1)\) and the lower depths times \(H_2\) are \(o(1)\).
Its small-count theorem cannot be invoked.

### Projection and the shorter interval

For \(p\nmid n\) the reflected regular polygon has zero power sum.
Each reflected point moves \(O_Q(|d_a|/p)\) in the closed disk, hence its \(n\)-th power moves at most \(n\) times that distance.
Summing \(p\) terms and dividing by \(pn\) costs \(O_Q(|d_a|/p)\) per order and \(O_Q(L|d_a|)\) in total.
For each lift the two lower terms have the same phase and opposite signs.
With \(v=\log|\beta|=O_Q(p^{-2})\) their combined cost is at most \(2ve^{nv}/p\).
Since \(H_2v=o(1)\), summing gives \(O_Q(H_2/p^2)=o(1)\), uniformly in the lifts.

The identity \(Z_a=\prod_{\gamma}(1-\gamma z)\) gives the sign and factor \(1/(pn)\) in the logarithm.
Projection removes the whole unperturbed logarithm.
The linear and quadratic terms have respective coefficients \(a^{l-L}\) at \(1+pl\) and \(p(l+1)a^{l-2L}/2\) at \(2+pl\), \(l\ge0\).
These classes are distinct and retained.
At \(\rho_a\) the weighted absolute sum of the inner series in (4) is \(t=L\rho_a|d_a|\).
The contribution starting with power \(k\) through \(H\) is at most \(\rho_a^{-H}t^k/(p(1-t))\), even counting all returns modulo \(p\).
For \(H=\lfloor cN\rfloor\), \((1-1/L)^{-H/p}=O_c(1)\) and \(|a|^{H/p}\ll_Q |a|^{cL}\) for the fixed \(c\)'s here.
The costs at \((c,k)=(5/2,3),(3/2,2)\) are respectively \(O_Q(L^3p^{-18})\) and \(O_Q(L^2p^{-19})\).
For \(c=2-\eta>0\) the latter calculation gives \(O_Q(pL^2e^{-\eta\lambda L})\), explaining the dependence on \(\eta\) for arbitrarily small positive margins.

All nonzero columns of \(e^0\) start at or after \(N\), in class one.
Those meeting the prefix through \(H_1<2N\) contribute only their first term there.
Before \(N\) the first progression costs at most \(\sum_{a\in E}1/(|a|-1)\).
From \(N\) onward the trace replacement costs at most \(\sum_{a\notin E}(1-|a|)^{-1}\).
This proves (2), and weighting by \(n/m\le1\) gives a density of bounded integral norm for every prefix.
The error does not tend to zero, since \((K_pJe^0)_N=d\) and \((R_pr)_N\to s=d/2\).
Removing the shift \(z^N\) gives \(\sum_{j\ge0}T_j z^{pj}=\sum_a(1-az^p)^{-1}\).
The poles are simple and disjoint between summands, so the denominator is exactly \(Q(z^p)\) and infinitely many \(T_j\) are nonzero.
The last octave contains all \(N+pj\) for \(0\le j\le L/2\), proving divergence by integrality even if many traces vanish.

### Arbitrary earlier data and the second progression

Failure of uniform divergence would give unbounded primes, choices of lifts and admissible lists through \(H_2\) with \(W_{H_2}(X)\le C_0\) along a subsequence.
Each \(e_n\) is an arbitrary signed integer for \(p\nmid n\) and zero for \(p\mid n\).
The norm bounds the infimum of total variation separately at every \(1\le m\le H_2\) for the prescribed data \(\widehat\sigma_m(n)=(n/m)X_n\), \(1\le n\le m\), including the zeros.
One can allow an extra unit above a bounded infimum.
No attainment, bound on individual input integers or compatibility across primes is needed.
In \(K_pJ\) the term \(D_pJ/p\) removes precisely the divisors divisible by \(p\).
At multiples of \(p\) every remaining input index is a multiple of \(p\), so the output there is zero.

Put \(f=(e-e^0)\mathbf1_{n\le H_1}\).
Triangularity, restriction and (2) give \(W_{H_1}(K_pJf)\ll_{C_0,Q}1\).
At endpoint \(m\), lifting a measure at \(k=\lfloor m/p\rfloor>0\) uniformly to the \(p\)-th roots and scaling by \(pk/m\) gives the weight \(pj/m\) at \(pj\) and zero off multiples.
Use zero for \(k=0\).
Thus \(D_p\) contracts the norm and the finite geometric inverse costs at most \(p/(p-1)\).
The signed integer list \(f\) now satisfies the full hypothesis of [v105 (2)](../../claims/Yin_C_G0917_v105.md#statement) through \(H_1\), with separate complex measures at every scale.
For \(T>H_1\) its remaining indices in \(I_T\) lie in \(I_{H_1}\).
The same octave bound therefore holds through \(H_2\).
The converse and \(\|K_p\|\le1+1/p\) bound the change \(K_pJf\) on this whole interval, including every later harmonic.
Subtracting \(f\) leaves all later integers untouched.

Since \(4\mid L\), \(H_1=1+3pL/2\) and \(H_2=2+5pL/2\).
For \(n_j=2N+pj\), \(J_-=-L/2\) and \(J_+=L/4\), the two endpoints are \(H_1+1\) and \(9N/4-1/4\).
The entire range lies on the plateau and below \(3N\).
Only divisors one and two can reach the new support.
The half-index occurs exactly for even \(j\), when it is \(N+pj/2\) and is below \(H_1\) for large \(p\).
Thus \(2Y_{n_j}=2e_{n_j}+\mathbf1_{2\mid j}e_{N+pj/2}\in\mathbb Z\), omitting the second term for odd \(j\).
For negative \(j\) even the integral half-index is below \(N\).
At earlier positive \(n_j\) the class-one list has no first term and no higher harmonic yet.

The cutoff on \(n/N\) meets a bounded number of octaves and its integer support ends by \(H_2\).
The [exact band estimate](../../claims/Yin_C_G0917_v105.md#bands) applies to \(2X\).
The rotation average has multiplier \(p^{-1}\sum_{\omega^p=1}\omega^{n-2}=\mathbf1_{n\equiv2\bmod p}\).
The shift by \(-2N\) and passage from \(z^p\) to a circle variable preserve the integral norm.
On the left taper \(l=2L+j<3L/2\), so (5) costs \(O_Q(pL^2e^{-\lambda L/2})+o(1)\) in absolute sum.
Removing it and correcting the remainder on the plateau costs \(o(1)\).
The factor two cancels the quadratic denominator and leaves precisely \(p(2L+1+j)\) in (7).
Only the right end remains free.

### Laurent coefficients and one-sided testing

On \(e^{-\lambda}<|z|<e^\lambda\), an exterior summand of \(F\) expands as \(\sum_{k\ge1}a^{-k}z^{-k}\) and an interior summand as \(-\sum_{j\ge0}a^jz^j\).
The trace subtraction in \(b'_j\) therefore gives (7) for both signs of \(j\), including \(j=0\).
Differentiating absolutely convergent Laurent series on compact subannuli weights index \(j\) by \(j\).
The missing tail costs at most \(O_Q(p\sum_{k>L/2}(2L+1+k)e^{-\lambda k})=O_Q(pLe^{-\lambda L/2})\).
After restoration, coefficients through \(J_+\) agree on the **entire** lower half-line.
Multiplication by \(Q^2\) costs at most \(\|Q\|_\infty^2\) on the circle and preserves that agreement because all its exponents are nonnegative.

Indeed \(F=-d+\partial Q/Q\), so with \(D_Q=\partial Q-dQ\),
\[
 P_L=(2L+1)QD_Q+Q\partial D_Q-D_Q\partial Q\in\mathbb Z[z],
 \qquad \deg P_L\le2d.
\]
Thus \(Q^2B-pP_L\) has nothing below \(J_-\), and the restored extension after multiplication also vanishes there in Fourier coefficients.
It is a Laurent polynomial since the other end was finite.
For \(J_+>2d\), (8) keeps all of \(pP_L\).
The bounded \(L^1\) norm belongs to the extension \(W\), with no assumption that sharp truncation preserves this bound.

Write \(m_l=D_1^{l+1}\) for the block sizes, distinguishing them from the integers in (6).
Take \(C_1\ge1\) independent of \(p\) bounding \(\|W\|_1\), and fix \(D_1=\lceil64C_1^2\rceil\).
The signed averages have norms at most one in supremum and \(1/\sqrt{m_l}\) in \(L^2\).
Keeping the mean and doubling the negative spectrum of \(|P_l|\) gives real part \(|P_l|\) and squared norm at most \(2/m_l\) by Parseval.
Poisson means preserve nonnegative real part, and their exponentials with the minus sign preserve nonpositive spectrum by absolute convergence.
The unit Lipschitz bound on the right half-plane passes this to the limit in \(L^2\) and bounds \(\|T_l-1\|_2\) by \(\sum_{k>l}\sqrt{2/m_k}\).
For \(0\le t\le1\), \(t(1-e^{-1})\le1-e^{-t}\), giving the stated telescoping supremum bound.

Pairing \(W\) against the conjugated block average gives the mean of nonzero integer magnitudes.
The correction sees at most \(\sum_{k\le l}m_k\le2m_l\) nonzero entries, each at most \(C_1\), since its spectrum ends by the last index of this block.
This works for negative exponents and excludes the free upper coefficients.
Cauchy–Schwarz bounds the pairing error by
\[
  \sqrt{2m_l}C_1\sum_{k>l}\sqrt{2/m_k}
  \le \frac{2C_1}{\sqrt{D_1}-1}\le\frac{4C_1}{\sqrt{D_1}}\le\frac12 .
\]
Thus there are at most \(2C_1/(1-e^{-1})\) full blocks.
For \(r\) full blocks, \(\ell(G)\le C_1\sum_{l=0}^r m_l\), including the unfinished block and \(r=0\).

### Simultaneous evaluation and the window

At \(x_a=1/a\), only differentiation of \(1-az\) survives in the product for \(Q\).
Its Euler derivative there is \(-ax_a=-1\), hence
\[
  \partial Q(x_a)=-\prod_{a'\ne a}(1-a'/a),\qquad
  P_L(x_a)=-(\partial Q(x_a))^2=-\prod_{a'\ne a}(1-a'/a)^2 .
\]
The product includes every other root, also the interior ones.
It is an ordinary complex square with a minus sign, nonzero by separability and independent of \(L\).
The sign of the principal term in \(G(x_a)\) is therefore the one in (9).

Evaluation of the finite Laurent polynomial \(Q^2B\) at \(x_a\ne0\) gives zero.
Only \(J_+-2d+1\le j\le J_+\) in \(B\) affect its discarded terms.
Here (7) is bounded by the extension norm before multiplication, and the difference from \(b'_j\) is \(O_Q(pL e^{-\lambda L/4})=O_Q(Lp^{-9})\) by reciprocity and fixed \(d\).
The omitted coefficients number at most \(2d\) and are bounded, so the error is \(O_{C_0,Q}(|x_a|^{J_++1})\).
This reasoning never evaluates the original infinite Laurent expansion at a pole.

The uniform length bound and integrality leave finitely many ordered coefficient lists.
After fixing one, each of the finitely many positive exponent gaps can in turn be fixed or made to tend to infinity on a subsequence.
The groups with fixed internal gaps give monomials times fixed integral polynomials.
By irreducibility, vanishing of one such polynomial at any \(x_a\) implies divisibility by \(Q\) and vanishing at all of them.
Equation (9) excludes both empty support and loss of all groups.
At every \(x_a\) the same first surviving group \(z^{-d_p}A(z)\) dominates, since the ratios of later monomials tend to zero and \(A(x_a)\ne0\).
Thus \(|a|^{d_p}|A(x_a)|(1+o(1))=p|P_L(x_a)|+o(1)\).
Taking logs gives \(d_p\log|a|=\log p+O(1)\) simultaneously, whence \(d_p\to\infty\) and subtracting two identities forces equal moduli.
This proves uniform (3) by contradiction for distinct moduli, without a rate or a restriction to particular prime residue classes.

For common modulus \(R\), \(Q\) is monic integral, irreducible of degree \(d>1\) and noncyclotomic.
The [Dimitrov bound](../literature/Smy08/Yin_U001.md#smy08-house) gives \(R\ge2^{1/(4d)}\), hence \(m(Q)=(d/2)\log R\ge(\log2)/8\).
The strict window thus suffices for (3).
Existence of a polynomial in that window is left open.

### Scope of the examples

For the single real parameter take \(\lambda=\log a\).
The geometric bound up to and including \(l=L\) gives \(O_a(1)\) through \(N\).
For each fixed integer \(j\), eventually \(l=L+j\ge0\) and \(N+pj\le H_1\), so (5) gives \(a^j+o(1)\) there.
These are shifts by \(pj\).
The singleton powers already fail integrality at \(j=1\) since \(1<a<2\).
This observation supplies no general impossibility result for approximations by other integer lists.

For the comparison with [v110 (5)](../../claims/Yin_C_G0917_v110.md#angle), use \(b=p\), prime set \(\{p\}\) and \(A_0=1\).
Every negative occurrence maps to a positive one, and \((1+1/p)\log a<M_0\) eventually.
The powered depths have \(Nu=40\log p+O_a(1)\) uniformly, whereas the lower ones have \(Nv=o(1)\).
Thus \(S\) consists exactly of the powered occurrences and \(D_0u\to40\).
Removing the lower terms still gives bounded absolute sum of \(R_pr_S\) through \(N\), so its weighted analytic prefix is a bounded zero-constant interpolant for the projected data.
In turns, the angular gaps are at most \(1/p+o(1/p)\), and \(u\sim(\log a)/p\).
Any fixed aperture greater than \(1/(2\log a)\) covers the circle eventually.
At threshold \(2\log p\), the proposed projected version of (5) would give length \(O((\log\log(3p))^2/\log p)=o(1)\).
The original hypothesis prescribes the missing coefficients too.

The quadratic information is specific to (1).
As a check on the limitation at lines 308–310, adding \(-d_a^2z^2\) to each \(Z_a\) preserves the disk estimates and the short approximation but adds \(p a^{l-2L}\) on the second progression per polygon.
Indeed its new linear logarithmic term is \(d_a^2z^2/(p(1-az^p))\), and all mixed or higher changes have weighted cost \(O(L^3|d_a|^3/p)\) at \(\rho_a\).
The added progression costs \(o(1)\) through \(H_1\) yet changes order \(2N\) by \(ps+o(1)\).
Thus even the same short trace prescription cannot determine (5) for arbitrary perturbations.

For the original models the limitation concerning global integrality can also be checked directly.
If the lifts and their inverses formed an integral monic polynomial, symmetric polynomials would give integral coefficients after taking all \(p\)-th powers.
The corresponding product in constant-one form is
\[
 \prod_{a\in E}Z_a(z)\big(1+(d_a/a)z^{p-1}-z^p/a\big).
\]
In each pair the second factor is the reversed \(Z_a\) divided by \(-a\).
For \(s<p-1\) the coefficient at \(s\) is \((-1)^s\prod_{a\in E}d_a\), nonzero of modulus at most \(p^{-39s}<1\), also for the singleton with \(s=1\).
Neither construction settles the unrestricted integer problem.

### Dependency evidence and source completeness

I found no unresolved source requirement for these uses.
I checked probability Haar measure in the local Den09 v1, pp. 1–2.
I checked multiplicities and strict comparison in Sha23 of 14 May 2023, Theorem 7.43 and Corollary 7.44, pp. 81, 83–84, and the exact house bound in Dim19 v1, Theorem 1, p. 1.
I accept the disk and house results at those interfaces.
I checked the short disk homotopy argument and did not audit the underlying argument principle or Dimitrov's proof.
The [v37](../../claims/Yin_C_G0917_v37.md#transfer) and [v36](../../claims/Yin_C_G0917_v36.md#arithmetic) references identify those uses.
Their larger conclusions and the [v53 motivation](../../claims/Yin_C_G0917_v53.md#statement) supply no premise here.

I inspected [JKS24 v2, pp. 11–13](../../literature/pdf/JKS24.pdf#page=11), Notation 2.7 and Lemmas 2.8–2.11, for the construction in [C147 v210](../../claims/Yin_C_G0147_v210.md#occupancy).
The phase printed in Lemma 2.11(1) lacks the factor two of Notation 2.7.
The proof above checks the reversed spectrum directly in the probability-circle convention, as in [R1526](Yin_R_G1526_v1.md#finding).
No estimate for a fully prescribed polynomial is being applied to the free right end.

I checked the [v105 proof](../../claims/Yin_C_G0917_v105.md#indices) through its [conclusion](../../claims/Yin_C_G0917_v105.md#finish), including the use of [v90](../../claims/Yin_C_G0917_v90.md#smoothing).
In that proof's notation the wider band gives \(M=O_C(X^2\log(2L))\) with \(X=L^{1/20}\).
The log covering cost \(O_C(X^8\log^9(2L))=o(L)\) still leaves exponentially many shifts, while the final fixed band costs only \(O_C(\log(2L))\) against the lower bound of order \(X/\log L\).
For this unchanged implication I rely on the independent coverage of [R1689](Yin_R_G1689_v1.md#finding), including its finite-group source qualifications, and compared the [R1638](Yin_R_G1638_v1.md#finding) bindings for the imported estimates.
The 17,534 bytes in lines 1–238 of v105 have the SHA-256 recorded in R1689.
I did not repeat all underlying literature audits.
I also compared [R1732](Yin_R_G1732_v1.md#finding) for the dilation argument and [R1692](Yin_R_G1692_v1.md#finding) for the angular hypothesis.
The present proof needs neither a common interpolation measure nor a recovery theorem for the deleted coefficients.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v139 statement](../../claims/Yin_C_G0917_v139.md#statement) | All assumptions, (1)–(3), both horizons, lift choices, shifts, allowed integer lists, mass, series, strict window and uniformity. |
| [Finding](#finding) | [v139 roots](../../claims/Yin_C_G0917_v139.md#roots) | Both disk comparisons, depths, product, conjugation, lower powers and reflected terms through the longer interval. |
| [Finding](#finding) | [v139 expansion](../../claims/Yin_C_G0917_v139.md#expansion) | Logarithm, both progressions in (4)–(5), all remainders, constants, horizon margin, traces, octave and (2). |
| [Finding](#finding) | [v139 earlier data](../../claims/Yin_C_G0917_v139.md#earlier) | Prefix replacement, admissibility, all divisors, endpoints, cutoff, rotation, shift, taper and (6)–(7). |
| [Finding](#finding) | [v139 clearing](../../claims/Yin_C_G0917_v139.md#clearing) | Laurent signs, derivative, trace subtraction, full negative tail, polynomial identity, bounded extension and (8). |
| [Finding](#finding) | [v139 length](../../claims/Yin_C_G0917_v139.md#length) | One-sided damping for Laurent indices, pairing, constants, incomplete blocks, unrestricted upper end and absolute length. |
| [Finding](#finding) | [v139 evaluation](../../claims/Yin_C_G0917_v139.md#evaluation) | Product rule, all factors, truncation in (9), common surviving group, uniform contradiction, (3) and house threshold. |
| [Finding](#finding) | [v139 limits](../../claims/Yin_C_G0917_v139.md#limits) | Fixed shifts, singleton, projected derivative, angular coverage, perturbation dependence and limits on integrality. |
| [Finding](#finding) | [v136 definitions](../../claims/Yin_C_G0917_v136.md#statement) | Signed occurrences, depth and (1)–(2) as conventions only. |
| [Finding](#finding) | [v136 dilation](../../claims/Yin_C_G0917_v136.md#crossings) | Contraction and geometric inverse on any prefix only. |
| [Finding](#finding) | [v105 norm](../../claims/Yin_C_G0917_v105.md#measure) | Separate weighted positive data and probability normalization in (1). |
| [Finding](#finding) | [v105 theorem](../../claims/Yin_C_G0917_v105.md#statement) | Forward implication (2) for the signed difference and converse for its zero extension. |
| [Finding](#finding) | [v105 bands](../../claims/Yin_C_G0917_v105.md#bands) | Exact smooth positive band inside the available horizon, before prime projection. |
| [Finding](#finding) | [v105 converse](../../claims/Yin_C_G0917_v105.md#finish) | Column and weighted prefix estimates at every endpoint. |
| [Finding](#finding) | [C147 v210](../../claims/Yin_C_G0147_v210.md#occupancy) | One-sided factors after (12), with zero prescribed error and the new block sizes. |
| [Finding](#finding) | [JKS24](../../literature/pdf/JKS24.pdf#page=11) | V2 pp. 11–13, construction and phase convention only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm for a monic polynomial. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons counting multiplicities. |
| [Finding](#finding) | [House](../literature/Smy08/Yin_U001.md#smy08-house) | Dim19 v1, Theorem 1 at degree \(d\), applied only in the common-modulus case. |
| [Finding](#finding) | [v110 signs](../../claims/Yin_C_G0917_v110.md#statement) | Depth, inverse angles, weights and conjugation in the singleton comparison. |
| [Finding](#finding) | [v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Prime menu (1) and the image of each negative occurrence. |
| [Finding](#finding) | [v110 angles](../../claims/Yin_C_G0917_v110.md#angle) | Hypothesis and conclusion of (5) compared with projected data only. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the original objective only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer scope only. |
