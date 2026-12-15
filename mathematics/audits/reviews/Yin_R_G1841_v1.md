---
author: Yin
---

# Independent review of cancellation on one gap between cyclotomic roots

<a id="finding"></a>
## The single-gap estimates hold uniformly

At 2026-12-15T09:45 UTC I found the full [statement of G0345 v936](../../claims/Yin_C_G0345_v936.md#statement) supported, including (1)–(3), both endpoint assertions, the optimization in (15) and the stated limits.
For each sufficiently large integer \(n\) and each integer \(k\ge3\), one pair of integer products realizes all these conclusions simultaneously, with an absolute threshold and absolute constants.
I found no unresolved mathematical dependency.
The proposed sublinear bound cannot hold simultaneously on all gaps of all aligned products.
The examples have total logarithmic Mahler measure \(\asymp\sqrt n\).

Yin is the human record author.
I was the separate Codex reviewer, outside proof development and repair, with no collaborator dialogue, development notes, proposer defense or prior verdict on this candidate.
I received the fixed path and digest, the Task and allocation context, the requested checks and the source locator for Tre19.
Before inspection I verified SHA-256 `27031F892BC7FCA0B183FB4524FBC1449CEE998F116A08AC066CA79458A0196F` for the 24,148-byte working file, lines 1–425 before any decision append.
I read the governing rules and Task materials, then the candidate and the necessary mathematical inputs, including the argument for the boundary estimate in v901.
I formed my first findings before consulting the earlier assessment decisions and project review conclusions.
I then compared the applicable findings and bindings and checked the source passages below.
I found no applicable objection in the maintenance list or the local erratum.
The rank-one issue in G0926 v38 lies outside this argument and its dependencies.
This mathematical review makes no Claim or Task decision.

### Integer construction and surviving poles

Reflection in the \(2n\)-point sum counts \(0,n\) once each and every interior index twice, preserving the alternating sign even for odd \(n\).
The shift by \(n\) takes each mode of a polynomial of degree less than \(n\) into \(\{1,\ldots,2n-1\}\).
This proves (4) for every \(\rho\) in question before rounding.
In particular the constant and linear moments vanish and the positive and negative weights each have total absolute mass \(n\).

Each earlier \(q_i\le2R\) has at most \(2n^3\) forbidden large divisors by complementary division.
Each removes at most one integer since \(R/n^3>n^6\).
Collisions with old sums exclude \(O(n^3)\) more, including doubled new values, and collisions among new sums require a repeated value.
For large \(n\) fewer than \(n^6\) integers are excluded from an interval containing at least \(n^6\) integers.
The coefficient \(w_0=1\) then enforces the exact moment \(-1\), moving \(q_0\) from \(Ra_0\) by at most \(1+2n^7\).
The ratio of the maximum rounding error to the minimum unrounded spacing is \(O(n^9/(R\rho))=o(1)\) uniformly since \(R\rho\ge16^{2n}8^{2n-1}\).
This also preserves \(q_0>R\) and the two-sided distances in (7) down to \(j=1\).

The two raw exponent sums are \(2n\), and every multiplicity in either product and in the gcd is even.
Cyclotomic factorization therefore gives monic integral reductions with constant term one and reciprocal root multisets.
The degree difference is exactly two, so reversal in degree \(D\) fixes \(X-zY\).
Removing the gcd preserves the signed coordinates \(2w_j\) at the distinct \(q_j\).

In (9) a point in exactly \(b\) of the last \(n\) grids contributes \(b-b(b-1)\), at most zero for \(b\ge2\).
The pair loss is at most \(R/n\), and discarding the entire first grid costs only \(q_0=O(R)\).
Hence \(nR\ll N\le2D\ll nR\) without placing (5) on \(q_0\).
Each nonzero signed multiplicity gives a simple pole of \(G\) with residue equal to the root times that multiplicity.
At \(x=0\) the signed multiplicity vanishes by (4).
All first fractions of either sign survive since \(q_0<2q_n\) precludes divisibility between distinct indices.
The next possible positive numerator gives at least \(2/q_0>1/q_0+s/8\).
Thus the gap, the complete list within the stated backward distances on both sides, and \(v_j\asymp\rho s(j/n)^2\) follow.
Since \(R=2^{2n(4+k)}\) and \(R<q_0<2R\), the dyadic scale of \(g=2/q_0\) is \(s=1/R\).

### Cancellation and the two upper bounds

The scalar from the sine factorization cancels and the phase is \(e((1+\sum_j w_jq_j)x)=1\).
Even powers and the common sign of the sines on each side give the real logarithm in (11), with the removable value at zero.
On \(|y|\le1/2,\ |a-1|\le1/2\), the continued quotient is nonzero since \(a\ne0\) and \(|ya|\le3/4\).
Compactness bounds its reciprocal and its derivatives, including at \(y=0\).
The branch real at \(1\) is uniformly bounded by integrating the logarithmic derivative, and differentiation in \(y\) has the same uniform analytic domain in \(a\).
The two Taylor tails on the exact nodes cost \(O(n(2\rho)^n)\) after weighting.
Moving to the rounded nodes inside the smaller disk costs \(O(n^7/R)\) in both sums.
The inequalities \(2\rho\le\rho^{2/3}\), \(R^{-1}\le\rho^{2n}\) and \(L\ge\log8\) absorb all polynomial factors into an absolute exponential loss.
The derivative of the logarithm in turns is \(2\pi iG\), with factor \(2R\) on the right of (11) after differentiation.
Thus \(R/D=O(1/n)\) suffices for (2), and integrating over half the gap gives both lower bounds.
Neither rational function vanishes identically since \(F(0)=G(0)=1\) at the disk center.

For (13), Jensen at radius four counts at most \(A/\log(4/3)\) zeros through radius three, with multiplicities and zero radial weight at radius four.
A zero-free boundary radius \(5/2<r<3\) exists since the zeros are isolated on the compact disk.
After division by the displayed factors, the boundary modulus is unchanged and the center modulus can only increase.
The Poisson kernel on \(|z|\le2\) is at most \((r+2)/(r-2)\le9\) relative to probability arclength.
Thus \(\log^-|V|\le\log(M/|V|)\le9A\), using \(M\ge1\).
For a removed zero, \(|r^2-\bar a z|\le r(r+2)\) on the segment, so the negative logarithm costs at most \(2\log5+\int_{-1}^1-\log|u|\,du\) even when the real part lies on the segment.
This gives (13) also in the cases of no zeros or constant modulus.

At \(t=1\), \(1-\beta_j\asymp\rho(j/n)^2\) for \(j>0\) and \(1-\beta_j<1/2\).
The factorial in (14) loses only \(\exp(O(n))\), since \(\sum_{j=1}^n\log(n/j)\le n\).
Only the \(j=0\) term survives in \(W_G(1)=-q_0 B_*/D\), of modulus \(\gg B_*/n\).
In \(W_F(1)\) the delayed term vanishes and the \(2n\) factors of two cancel exactly.
The remaining sine powers give modulus at least \(B_*^4\).
On the complex disk \(|\Im t|\le4\) and \(\beta_j\le1\) bound the sine and cosine moduli by \(e^{4\pi}\) and \(|Z(t)^{q_j}|\) by \(e^{8\pi}\).
Together with \(\sum |w_j|q_j/D=O(1)\), these give \(M=\exp(Cn)\) for both entire functions.
On the real gap their moduli are bounded above by the respective original moduli, including the normalization by \(D\) for \(G\) and the removable point at \(t=0\).
Consequently (13) bounds both original negative logarithms in the correct direction with \(dx/g=dt/2\) and \(A=O(nL)\).

### The width comparison

The factor in v934 (27) divided by \(g\) is comparable to \(\sqrt{s/d}\) in both orientations.
Equation (15) isolates the constant and extra pole terms of (26), without making a claim of sharpness for every term in that estimate.
At \(d=s/8\) summing \(L+O(1)+2\log(n/j)\) gives \(O(nL)\).
For \(h=d/(\rho s)\le1\) the constant plus the count through \(\lfloor n\sqrt{h/(2C_3)}\rfloor\) controls \(n\sqrt h\) even if the count is zero.
Multiplication by \(\sqrt{s/d}\) gives a lower bound \(\gg n/\sqrt\rho\gg nL\).
For \(h\ge1\) a fixed positive fraction of the indices have logarithm at least \(\log(4h)\).
Since \(L=\log(s/d)+\log h\), the multiplier absorbs the first summand while the logarithms cover the second.
Changing the fixed constant two upward changes the sum by at most a fixed factor.
At \(\rho=1/8,\ d=1/(8N)\), the ratios \(d/v_j\asymp n/j^2\) give \(\gg\sqrt n\) terms bounded below by \(\log4\).
The bound \(2\sum_{j\le J}\log(J/j)\le2J\) for \(J\asymp\sqrt n\) gives the reverse estimate.
Multiplication by \(\sqrt{8T}\) yields order \(T\).

### Whole-circle cost and the obstruction

The radial log series converges in \(L^2\) by square summability and identifies \(b\) off zero by its pointwise limit.
For \(a\ge1\) the common positive frequency \(aqr/\gcd(q,r)\) uses indices \(ar/\gcd(q,r)\) and \(aq/\gcd(q,r)\).
Both signs give the factor \(1/2\) in (16).
The diagonal and the pairs involving \(q_0\) contribute \(O(n)\) in absolute value, and the other off-diagonal terms together contribute \(O(n^{-4})\).
This gives \(H\ll\sqrt n\).

The modulated difference of Fejér kernels costs at most three in \(L^1\).
Its plateau contains all \(q_j\), and every higher positive harmonic lies above \(3R/2\) because \(2q_n\ge5R/3\).
Negative frequencies are excluded.
The surviving coefficients are exactly \(-w_j\).
After omitting \(q_0\), each coefficient of the square has at most two ordered contributions, giving \(\|A\|_4^4\le2\|A\|_2^4\).
Interpolation gives \(\|A\|_1\ge\|A\|_2/\sqrt2\), and restoring the omitted term loses at most one.
This proves the reverse bound for \(H\).

I checked the boundary part of v901 directly.
With \(\ell=\sigma=1\), the first term of \(Y/X-1\) is \(-2w_n z^{q_n}\) even after reduction.
Thus the scale in v901 is \(q_n\), whereas the pole count here is \(N\asymp nR\).
In v901 (3) the maximum under the logarithm is \(|G|\max(1,|U|)/|F|\) in the present notation.
Its log integral is at most \(\log D+O(1)\) by (10) applied to \(P,X,Y\).
Indeed the two root sums there have nonnegative real part and their normalizations after adding one have mean log modulus at most \(\log2\).
For \(X,Y\) all roots are on the circle, so the positive log bound for \(G/D\) holds also at smaller radii.
The inner factors in (4) have product of boundary modulus \(\exp(m_t(G))\) here.
The Fejér weights \(1-j/q_n\) involve only strictly positive Fourier indices of the real logarithm after shifting, so subtraction of \(\log D\) is valid.
For \(t^{q_n}\ge e^{-1}\), (4) therefore gives
\[
 e^\delta\ll (D/q_n)(1+\delta),\qquad \delta=\log D-m_t(G),
\]
when \(\delta\) is positive, since the centered absolute integral is \(\delta+O(1)\).
With \(\lambda=\log(D/q_n)=\log n+O(1)\), taking logs and using \(\log(1+\delta)\le\delta/2+O(1)\) first gives \(\delta\le2\lambda+O(1)\).
Reinsertion yields \(\delta\le\lambda+\log(2+\lambda)+O(1)\), also immediate for \(\delta\le0\).
The rational root formula gives continuity as \(t\uparrow1\) for each pair, avoiding the finitely many exceptional radii.
The constants are independent of the pair.
This proves the required lower bound on \(m(P)\) from (3) of v901, and the triangle inequality gives \(m(P)\le H+\log2\).

At \(k=3\) the proposed \(C T^\gamma(1+\log(2+H))^A\) is \(o(n)\) for each fixed \(C>0\), \(\gamma<1\) and \(A\ge0\), whereas both gap averages are \(\gg n\).
Growing \(k\) makes their ratios to \(T\) unbounded.
The actual contribution of the gap is \(O(gTL)=O(nL/R)\), uniformly tending to zero since \(nL\le(\log R)/2\) and \(R\ge128^{2n}\).
The construction retains all multiplicities and recovers \(P=XF\) exactly without invoking the irreducibility hypothesis in the observation comparison.
It leaves open estimates summed over gaps, bounds under small total measure, and the behavior of an individual nontorsion factor.
Neither alternative of the unrestricted Task follows.

### Source completeness

I checked the local originals at the passages bound below and accept the established inputs at statement and applicability depth.
Tre19, extended edition, (2.2), Theorem 5.2 and (5.14) give the cosine nodes and alternating weights with both endpoints halved.
An affine change of nodes multiplies all barycentric weights by the same factor.
This is attribution for (4), which the finite sum proves independently.
Bel17, Lemma 1 and Theorem 7 apply to all the positive integral \(q_j\).
For Hay59 I used the zero-free Poisson integral on printed p. 2 and the centered corollary (1.2) on p. 4, including boundary zeros, avoiding the defective opening display.
Den09 supplies the Haar integral and integrability.
The explicit root product with multiplicities is in Smy08, p. 322, and the normalized-height assertion of Den09 is unused.
Twice the display before (10) in Smy08 with \(K=m-1\) gives the stated Fejér kernel since the phase-centered sum is real.
Tao09, §2, Corollary 22 applies to the two real \(L^2\) dilates on the probability circle.
I found no missing substantive source input or circular reliance.
This review does not certify the full source proofs or any formalization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v936 statement](../../claims/Yin_C_G0345_v936.md#statement) | All hypotheses and conclusions, simultaneous existence, (1)–(3), both endpoints and uniformity for arbitrary dyadic choices. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0345_v936.md#provenance) | Single-gap question, comparison with v934 and actual dependence on v901. |
| [Finding](#finding) | [Nodes and rounding](../../claims/Yin_C_G0345_v936.md#nodes) | Both parities, (4)–(7), forbidden choices, the exact correction and uniform spacing. |
| [Finding](#finding) | [Integer products](../../claims/Yin_C_G0345_v936.md#construction) | Signs, even multiplicities, gcd, reciprocal degree and signed binomial coordinates in (8). |
| [Finding](#finding) | [Survival](../../claims/Yin_C_G0345_v936.md#survival) | Overlap losses, pole orders, (9)–(10), dyadic scale and complete local lists on both sides. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0345_v936.md#cancellation) | Phase, extension through zero, both Taylor remainders in (11)–(12), derivative normalization, (2) and both lower bounds. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_G0345_v936.md#disk) | Full segment estimate (13), boundary zeros, zero count, disk factors and Poisson bound. |
| [Finding](#finding) | [Upper bounds](../../claims/Yin_C_G0345_v936.md#upper) | Sine product (14), both cleared functions, nonzero endpoint values, disk growth, comparison direction and gap normalization. |
| [Finding](#finding) | [Widths](../../claims/Yin_C_G0345_v936.md#width) | Both sides of (15), empty pole sums, independent widths, changes of fixed constant and the special width at \(k=3\). |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0345_v936.md#measure) | Fourier limit, (16)–(17), pair sums, interpolation, first index, v901 substitution and total measure in (1). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v936.md#limits) | Quantifiers of the failed upper bound, unbounded ratios, full polynomial recovery, vanishing contribution and remaining scope. |
| [Finding](#finding) | [G0345 v932](../../claims/Yin_C_G0345_v932.md#statement) | Reduced aligned inputs, degree and probability convention only. |
| [Finding](#finding) | [G0345 v934](../../claims/Yin_C_G0345_v934.md#statement) | Normalizations of the quotient, derivative, degree and logarithmic norm. |
| [Finding](#finding) | [Surviving orders](../../claims/Yin_C_G0345_v934.md#orders) | Complete primitive orbits and distinct point count after reduction. |
| [Finding](#finding) | [Gap conventions](../../claims/Yin_C_G0345_v934.md#gaps) | Lengths in turns, half-open dyadic ranges and \(T=Ns\) only. |
| [Finding](#finding) | [Pole convention](../../claims/Yin_C_G0345_v934.md#derivative) | Normalized negative logarithm and simple poles in (19). |
| [Finding](#finding) | [Slit parameters](../../claims/Yin_C_G0345_v934.md#slit) | Comparison geometry, forward length and permissible backward lengths. |
| [Finding](#finding) | [Slit density](../../claims/Yin_C_G0345_v934.md#harmonic-measure) | Scale in (24) underlying the multiplier in (27). |
| [Finding](#finding) | [Slit cost](../../claims/Yin_C_G0345_v934.md#poles) | Both orientations, strict interior pole set and constant and pole terms of (26)–(27) for comparison only. |
| [Finding](#finding) | [G0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Coordinate uniqueness, radial logarithm in \(L^2\), mean, signs and Fourier normalization before (2). |
| [Finding](#finding) | [G0917 v177](../../claims/Yin_C_G0917_v177.md#band) | Fejér kernel normalization only. |
| [Finding](#finding) | [G0345 v901](../../claims/Yin_C_G0345_v901.md#statement) | Exact hypotheses of (2), reduced degree, first index, probability measure and absolute constants. |
| [Finding](#finding) | [Cancellation identity](../../claims/Yin_C_G0345_v901.md#identity) | Equation (3) at radius one and integrability of rational logarithms. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0345_v901.md#centering) | First coefficient, arbitrary center, (4)–(6) at scale \(D\) and radius limit. |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G0345_v901.md#boundary) | Root decomposition and (10), interior bound for the quotient derivative and both sides of (2). |
| [Finding](#finding) | [G0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Inner factors and Fejér weights adapted in v901, without applying the equal-degree pair conclusion here. |
| [Finding](#finding) | [G0910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Domain of the rank comparison only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine observations compared with recovery from exact \(X,F\). |
| [Finding](#finding) | [G0174 v1](../../claims/Yin_C_G0174_v1.md#narrow-contact-source-interface) | Retained Tao09 locator for circle Parseval only. |
| [Finding](#finding) | [Tre19 excerpt](../../literature/contents/Tre19--first6.md) | Extended edition and printed page correspondence for the selected chapters. |
| [Finding](#finding) | [Tre19, p. 8](../../literature/pdf/Tre19--first6.pdf#page=15) | Cosine nodes (2.2), including their order. |
| [Finding](#finding) | [Tre19, p. 36](../../literature/pdf/Tre19--first6.pdf#page=43) | Theorem 5.2 and affine invariance, for attribution. |
| [Finding](#finding) | [Tre19, p. 37](../../literature/pdf/Tre19--first6.pdf#page=44) | Equation (5.14) and the half weights at both endpoints. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Monic integral cyclotomic factorization for positive indices. |
| [Finding](#finding) | [Bel17, p. 3](../../literature/pdf/Bel17--author-2017.pdf#page=3) | Primitive-root definition and first identity of Lemma 1. |
| [Finding](#finding) | [Bel17, p. 6](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Theorem 7 on integer coefficients. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic display defects, correct signs and integrability of boundary zeros. |
| [Finding](#finding) | [Hay59 edition](../literature/Hay59/readme.md#edition) | TIFR electronic text and page mapping. |
| [Finding](#finding) | [Hay59, p. 1](../../literature/pdf/Hay59--tifr17.pdf#page=5) | Part I, §1.2, defective opening display. |
| [Finding](#finding) | [Hay59, p. 2](../../literature/pdf/Hay59--tifr17.pdf#page=6) | Poisson integral for the real log modulus of a zero-free function. |
| [Finding](#finding) | [Hay59, p. 3](../../literature/pdf/Hay59--tifr17.pdf#page=7) | Treatment of zeros on the boundary. |
| [Finding](#finding) | [Hay59, p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) | Corollary (1.2) with nonzero center, signs and zero weight for boundary zeros. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and integrable singularities. |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | Section 1, pp. 1–2, Haar probability and the nonzero Laurent polynomial convention. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Real phase-centered sum in the Fejér identity. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unnormalized root product and Jensen integral only. |
| [Finding](#finding) | [Smy08 v2, p. 322](../../literature/pdf/Smy08.pdf#page=1) | Equations (1)–(2) and the one-root identity with the leading coefficient retained in the product. |
| [Finding](#finding) | [Smy08 v2, p. 325](../../literature/pdf/Smy08.pdf#page=4) | Section 4.1, twice the display before (10) at angle \(2\pi x\). |
| [Finding](#finding) | [Tao09](../../literature/pdf/Tao09/fourier-transform-20090406.html#planch) | Section 2, Theorem 21 and Corollary 22, probability Haar norm and inner product on the circle. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Prior independent coverage of v901 (2), its identity, centering and boundary argument only. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Reflection, log coefficients and Fejér weights in G0917 v5. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | Signed coordinate inversion and Fourier convention in G0147 v130. |
| [Finding](#finding) | [R1787](Yin_R_G1787_v1.md#finding) | Normalization in G0917 v177 and the Smy08 conversion. |
| [Finding](#finding) | [R1831](Yin_R_G1831_v1.md#finding) | Aligned-product conventions, precise root formula locator, factorization and finite kernel. |
| [Finding](#finding) | [R1836](Yin_R_G1836_v1.md#finding) | Orders, gap conventions, simple poles and multiplier in the v934 comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Hypotheses and scope of the G0910 v16 observation comparison. |
| [Finding](#finding) | [R0910](Yin_R_G0910_v1.md#two-factor-fixed-width-wiener-ceiling-whole-independent-finding) | Earlier use of the retained Tao09 probability convention only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and scope of participation. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure and distinction between a failed sufficient condition and Task resolution. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers and both alternatives for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15T09:36 and 07:25 UTC, scope of the local cancellation test and arithmetic observation requirement. |
| [Finding](#finding) | [S19](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | 2026-12-15T09:35 UTC, construction context and scope of the comparison with the whole difference. |
