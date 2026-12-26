---
author: Yin
---

# Independent review of the finite-mask bound and the rate in C933 v100

## Finding

At 2026-12-26T03:57 UTC I found the full [C933 v100 statement](../../claims/Yin_C_G0933_v100.md#statement) and argument mathematically supported.
The estimates below allow \(C=33\) in (1) and (3).
I found one imprecise reference for replication at line 260, with no missing mathematical step.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context, with no part in proof development or repair.
I received the fixed candidate, digest, scope, Task objective and startup facts, without proposer dialogue or defenses.
I verified working-file SHA-256 `934A206990FC3B0C79D583E1D6D2A2C28DA9D0639F5A882C4FF4EE0FD25372AA` and checked all 13,866 bytes, lines 1–273, including the opening comparisons and final limitations.
I first read the mathematical text and the relevant passages of the cited inputs and formed my findings before consulting the selected decisions and prior project findings.
I then compared their scopes and bindings and checked the source evidence below.
This is a mathematical review of that intermediate proof, without formal verification, adoption or a Task verdict.

### The law, the determinant and the rate

Monic division identifies the additive quotient with \(\mathbb Z^d\), including when multiplication by \(X\) has a kernel.
A pair of fair bits contributes \(\lvert(1+e^{2\pi\mathrm i t})/2\rvert^2=\cos^2(\pi t)\).
Independence gives its \(k\)-th power before the single retention decision, hence the factor \(1-p_i+p_iw_k\).
Character integration selects exactly the zero vector for the two words with this common mask.
The collision probabilities are averaged before taking the logarithm.
Even at \(p_i=1\) every difference can be zero with positive probability.
If \(A\) is empty or all \(p_i=0\), then \(J=1\).

For common \(p\), concatenation uses only forward multiplication of a zero residue by \(X^n\).
Thus the negative logarithms are finite, nonnegative and subadditive.
For any block length \(m\), writing \(n=lm+r\) with \(0\le r<m\) bounds their limiting upper quotient by \(-m^{-1}\log J_m\), proving the infimum formula.
The empty retention event gives \(J_n\ge(1-p)^n\), with the upper rate bound understood as infinite for this term at \(p=1\).

I rederived v100 (4) from v66 (12)–(13) with \(W_n=G_n\).
For the remainder matrix \(F_n=[I\ D]\), the columns of \(\left(\begin{smallmatrix}-D\\I\end{smallmatrix}\right)\) and the coefficient columns of the first \(n-d\) shifts of \(P\) are integral bases of the same kernel.
Their Gram determinants agree and equal \(\det(I+D^{\mathsf T}D)=\det G_n\).
The next determinant ratio is the squared minimum coefficient norm of \(PQ\) for real monic \(Q\) of degree \(n-d\).
Multiplication of \(Q\) by \(X\) proves nonincrease.
Reflecting each exterior factor to \(1-\bar\beta X\) preserves the circle norm and gives leading coefficient of modulus \(e^\mu\), so \(s_n\ge\mu\).

The Taylor map \(L\) of all orders \(h<m_\beta\) at each distinct root is invertible by divisibility in degrees below \(d\).
Its row of order \(h\) on \(F_n\) has squared norm at most \(n^{2h+1}\max(1,|\beta|)^{2n}\), with just the unit entry at \(i=h\) for a zero root.
Orthogonalizing the rows bounds \(|\det L|^2\det G_n\) by \(n^{\sum_\beta m_\beta^2}e^{2n\mu}\).
Together with the lower bound this gives (4), since the decreasing nonnegative excesses \(s_i-\mu\) have vanishing averages.
No separation or simplicity of roots enters.

On the ellipsoid in v100 the Euclidean radius is at most \(1/4\) and \(\sum_{i<n}(v_i^{\mathsf T}x)^2\le1/16\).
The projection is injective and \(\log\cos(\pi t)\ge-\pi^2t^2\) there by the second derivative bound.
The product is at least \(e^{-k\pi^2/8}\) on volume \(4^{-d}\operatorname{vol}(B_d)/\sqrt{\det G_n}\), where \(B_d\) is the Euclidean unit ball.
Only after fixing \(P,k,p\) do we take the length limit to obtain \(\psi_k\le\mu\).
For \(0<p\le\mu\), \(-\log(1-p)\le p/(1-p)\le p(1+2\mu)\).
For \(p\ge\mu\) the upper bound \(\mu\) suffices.
These bounds and (1) give (3), including arbitrarily small positive \(p\), and justify the opening comparison with \(\min(\mu,-\log(1-p))\).
At \(p=0\) the rate is zero and the relative quotient is excluded.

### The two matrix updates

The Gaussian has covariance \((2kH)^{-1}\), by the change of variables \(\sqrt{k}H^{1/2}(x-c)\).
The centered cosine bound gives \(w_k(t)\le e^{-\pi^2 k\operatorname{dist}(t,\mathbb Z)^2}\), including the half-integers.
The nearest summand of the proposed Gaussian sum suffices.
For \(H'=H+vv^{\mathsf T}\), one has \(\det H'/\det H=1+R\) and \((H')^{-1}v=H^{-1}v/(1+R)\).
Writing \(z=j-v^{\mathsf T}c\), completing the square shifts the center by \(z(H')^{-1}v\) and leaves \(z^2(1-v^{\mathsf T}(H')^{-1}v)=z^2/(1+R)\).
For \(\lambda=k/(1+R)>0\) the count of translated lattice points in each superlevel interval of \(e^{-\lambda t^2}\) is at most the interval length plus one.
Integrating the counts gives a bound of \(1+\sqrt{\pi/\lambda}\), so (5) holds with \(C_1=\sqrt\pi\) for every \(R\ge0\), uniformly in the center.
The small leverage condition of v66's later tail bound is unused.

Take \(k\ge8\), so \(T=\tfrac12\log k\ge1\).
The full Gram matrix advances at every index, whereas the branch matrix \(H\) advances only on a measurement.
The determinant identity gives \(q_i=e^{2s_i}-1\downarrow q\ge2\mu>0\).
Choose \(i_0(P)\ge d\) so \(q_i-q\le\mu^2\) thereafter.
Then \(q_i/q\le1+\mu/2\) and \(q_i/2\le\mu+(e^{1/5}+1/2)\mu^2\le\mu+2\mu^2\).

Cauchy–Schwarz gives \(G_i\ge vv^{\mathsf T}/q_i\).
Inverting after adding \(H\) gives \(h\le R/(1+y)\), and comparison with \(\epsilon G_i\) gives \(h\le q_i/\epsilon\).
Thus \(\epsilon h\le q_i y/(1+y)\), giving both bounds in (7).
At each scale the omission determinant ratio is \(1+\epsilon h\).
The measurement ratio relative to that omission is exactly
\[
 \frac{1+(1+\epsilon)h}{1+\epsilon h}
       =1+\frac{h}{1+\epsilon h}\le1+h .
\]
This accounts for both increments without requiring \(H\) to commute with \(G_i\).

For the first summand in (5), dividing \(1+h\) by \(1+R\) gives at most \((1+y/(1+R))/(1+y)\).
Since \(y/(1+R)\le e^{-t}\), its numerator costs at most \(1/T\) in the averaged logarithm.
For the second summand \(h\le2e^T\) gives the bound \(\sqrt{3\pi}\,e^{-T/2}\) after using \(k=e^{2T}\).
This proves (8) even with very large \(R\).
The function \(\ell=\log(1+y)\) satisfies \(\ell(0)-\ell(T)=Ta\), \(\ell(T)\ge0\) and \(-1\le\ell'\le0\).
Its integral dominates the triangle of base and height \(Ta\le T\), proving \(b\ge Ta^2/2\).

For \(u=Ta^2/4\le1\) one has \(a-1+e^{-u}\le a-Ta^2/8\le2/T\).
For \(u>1\) and \(a\le1/2\) the expression is negative, and for \(a>1/2\) it is at most \(e^{-T/16}\).
Using \(e^{1/(2T)}-1\le1/T\) in (8) now gives
\[
 B\le 1-a+\frac{1+2\sqrt{3\pi}/e+16/e}{T}\le1-a+10/T .
\]

### Uniformity in the mask and removal of the initial cost

Put \(\delta=\mu+1/T\).
For each incoming branch the logarithm of its total outgoing weighted coefficient relative to the old weight at \(p_i=\mu\) is at most
\[
 (\mu+2\mu^2)a+\mu(B-1)\le2\mu^2+10\mu/T\le10\mu\delta .
\]
This proves (11) before summing histories.
When \(10\delta<1\), division by \(e^{s_i}\) gives at most \(e^{-x}\) with \(x=\mu(1-10\delta)\).
An omission gives at most one after that division.
For \(p_i\le\mu\) the exact mixture with critical weight \(p_i/\mu\) therefore gives at most
\[
 1-(p_i/\mu)(1-e^{-x})\le e^{-p_i(1-11\delta)}
\]
because \(1-e^{-x}\ge x-x^2/2\ge\mu(1-11\delta)\).
For \(p_i>\mu\) decreasing \(p_i\) to \(\mu\) can only increase the integrand pointwise.
Gaps have \(p_i=0\).
These estimates require no common probability in (1).

At \(i_0\) a fixed multiple of \(g_{I_d,0}\) dominates the unit cube indicator.
At each finite time the sum of coefficients times \(V_i(H)\) obeys the preceding bound by positivity.
The branch set is countable and the densities are Borel, so Tonelli applies with counting measure and Lebesgue measure on \(\mathbb R^d\), both \(\sigma\)-finite.
Every terminal density integrates to one and its weight is at least
\[
 q^{d/2}e^{-dT/4}\sqrt{\det G_{i_0}}\,
       \exp\left(\sum_{i=i_0}^{n-1}s_i\right)
\]
because \(\langle\log\epsilon\rangle=\log q-T/2\).
This cancels all accumulated determinant factors, including omissions.
At most \(i_0\mu\) of the sum of minima was dropped, so (12) has a single finite constant for fixed \(P,k\) independent of length, spacing and probabilities.

For nonempty \(A\), use \(l\) copies spaced by an integer larger than \(\max A\), with independent draws and copied probabilities.
The event of zero in each copy in its original coordinates has probability \(J(A)^l\) and forces zero after shifting and adding, even for singular multiplication by \(X\).
The sum of minima scales by \(l\), whereas the logarithm of the constant in (12) is divided by \(l\).
Sending \(l\) to infinity first removes all dependence on the cutoff, dimension and root configuration from the error.
For \(k\ge8\), \(1/T\le3/\log(2k)\), giving the asserted choice \(C=33\).
When \(10\delta\ge1\) or \(1\le k<8\), the same choice makes (1) follow from \(J\le1\).
The rate statement permits arbitrary relative speeds of \(\mu\to0^+\) and \(k\to\infty\) after the length limit.

At fixed \(k\), mode \(j\) in the finite Fourier expansion of \(w_k\) acquires the factor \(e^{-\pi^2j^2R/k}\) under \(g_{H,0}\).
The surviving mass \(4^{-k}\binom{2k}{k}>0\) rules out dropping the second term of (5) uniformly in \(R\).
For \(k=1\) the cosine double-angle formula gives exactly the coefficient \(p/2\).
The argument supplies neither a single-bit transition at unrestricted exterior multiplicity nor a uniform positive Mahler gap.

### Source and comparison checks

I used the recorded Den09 preprint convention for total natural logarithmic measure with multiplicity, excluding the disputed height normalization.
I accept Tao11, preliminary edition, Theorem 1.7.15, printed pp. 200–201, at statement scope for the nonnegative sums here.
The repeated integration order in Theorem 1.7.21 is irrelevant.
I used the cited U evidence without a fresh inspection of the original proofs.

The v90 transition assumes bounded exterior multiplicity, while its character and ellipsoid arguments used here do not.
The v68 comparison is the one-sided estimate for an arbitrary finite ambient set with common retention probability.
Line 260 of v100 points to the [integral estimates in v68](../../claims/Yin_C_G0933_v68.md#integrals), which give the limiting bound (11).
The precise locator for replication is the [disjoint-copy argument in v68](../../claims/Yin_C_G0933_v68.md#random).
Lines 256–261 prove the required zero-residue variant directly.
I found no unresolved source premise.

I compared the selected v66, v68 and v90 decisions with the relevant parts of R2008, R2010 and R2039.
The historical pre-assessment digest matches the corresponding present prefix for v90, while the same-length prefixes for v66 and v68 differ from their historical digests.
My checks of the current mathematical passages stand independently of those historical findings.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v100 opening](../../claims/Yin_C_G0933_v100.md#sparse-observations-with-many-digits-and-no-bound-on-the-number-of-exterior-roots) | Common retention, leading term, relative speeds, earlier scopes and fixed-digit limitation. |
| [Finding](#finding) | [v100 statement](../../claims/Yin_C_G0933_v100.md#statement) | Entire domain, quotient, bit and mask laws, (1)–(3), endpoints and uniformity. |
| [Finding](#finding) | [v100 upper bounds](../../claims/Yin_C_G0933_v100.md#upper) | Subadditivity, empty mask, (4), ellipsoid, length limit and relative upper error. |
| [Finding](#finding) | [v100 Gaussian step](../../claims/Yin_C_G0933_v100.md#gaussian) | Normalization, precision, centers, superlevel count, (5) for arbitrary leverage and omission. |
| [Finding](#finding) | [v100 determinant averages](../../claims/Yin_C_G0933_v100.md#potential) | Cutoff, (6)–(10), both updates, scale average, triangle bound and uniform constants. |
| [Finding](#finding) | [v100 iteration](../../claims/Yin_C_G0933_v100.md#iteration) | (11)–(12), all probabilities, gaps, countable mixtures, terminal cancellation, replication and small k. |
| [Finding](#finding) | [v100 boundary](../../claims/Yin_C_G0933_v100.md#boundary) | Gaussian Fourier limit, positive constant mode, single-bit coefficient and limits of the method. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question and normalization for scope comparison only. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | Recorded arXiv:0905.0604v1, Section 1, pp. 1–2 and scope of the height caveat. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure, monic root sum and circle zeros. |
| [Finding](#finding) | [Tao11 Tonelli](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for nonnegative product-measurable functions on two sigma-finite spaces. |
| [Finding](#finding) | [v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Monicity, degree, total measure range and root multiplicities. |
| [Finding](#finding) | [v66 Gaussian identity](../../claims/Yin_C_G0933_v66.md#proof) | Density and (8) with scale k, independently of the subsequent tail restriction. |
| [Finding](#finding) | [v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Full columns, determinant quotient, minimum norm, monotonicity and reflection in (12). |
| [Finding](#finding) | [v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | All root jets, (13), logarithmic excess and the limit in (12). |
| [Finding](#finding) | [v68 thinning](../../claims/Yin_C_G0933_v68.md#statement) | Theorem 1, arbitrary ambient sets, common retention and one-sided same-mask collision comparison. |
| [Finding](#finding) | [v68 limiting integral](../../claims/Yin_C_G0933_v68.md#integrals) | Fixed-input limit in (9)–(11) and extent of the citation at line 260. |
| [Finding](#finding) | [v68 replication](../../claims/Yin_C_G0933_v68.md#random) | Disjoint translates, independent copies, forward multiplication and removal of the limit. |
| [Finding](#finding) | [v90 transition](../../claims/Yin_C_G0933_v90.md#statement) | Theorem 1 and its fixed exterior multiplicity hypothesis for comparison only. |
| [Finding](#finding) | [v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Character integration, concatenation and the full Gram ellipsoid without a root-count restriction. |
| [Finding](#finding) | [v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of (8), (12)–(13) and R2008. |
| [Finding](#finding) | [v68 selection](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selected thinning, limit and replication passages and R2010. |
| [Finding](#finding) | [v90 selection](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selected transition, elementary estimates and R2039. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Earlier independent coverage of Gaussian normalization, Gram ratios and Taylor bound. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Earlier independent coverage of retention, limiting integrals and forward replication. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Earlier independent scope for exterior multiplicity, character integration and volume. |
