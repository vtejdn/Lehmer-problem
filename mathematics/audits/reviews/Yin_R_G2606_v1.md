---
author: Yin
---

# Separate row heights and continuation with one rational model

<a id="finding"></a>
## Independent review of the complete argument

At 2026-12-29T07:16 UTC I found both bounds in [G0917 v64](../../claims/Yin_C_G0917_v64.md#statement) and all auxiliary estimates valid with absolute constants under their stated hypotheses.
Yin is the record author.
I worked as a separate Codex reviewer with no role in developing or repairing the proof.
I read the mathematical text and the necessary arguments in v20, v22, v25 and v27 and reported my first findings before consulting source records, assessments of those inputs or earlier reviews of them.
I received no development discussion, defense or earlier verdict on v64.
The reviewed text ends before the assessment history and has 16,005 UTF-8 bytes with LF endings and a single final LF, with SHA-256 `C002D5FE964ACD1D22CDC02DBCA9A9E4DB23FC3812EAC5311B411EF135F4264B`.

### Separation at the determinant order

For any two integral triples as in (2), the three minors in order are \(D,D,-D\).
The rows at zero are nonzero and proportional, and the sum relation allows at most one zero coordinate in each.
After division by a common nonvanishing column, the other corresponding germs agree through order \(j-1\).
Thus the order split in v25 (19) applies to these triples without any assumption about powers or Euler support.

In the high case both rows have the same column of order at least \(j/2\), including equality.
For a high entry that is not identically zero, divide it by an entry nonzero at zero.
The three row entries account for the preimages of zero, infinity and a third value chosen according to the sign of the sum relation.
This gives zero determinant cost in v20 (12).
If the high entry vanishes identically, the other two have equal moduli and one scalar mean suffices.
In the low case removing \(z^{r_l+r_m}\) from each cross pair leaves equal nonzero integer constants and difference order \(j-r_l-r_m>j/2\).
All three normalized means are nonnegative.

I checked the coefficient in the variable-radius argument.
Harmonic division of the two rows on a disk and integration of their Green potentials on its inner quarter give a point of combined loss \(O(1+n_0(64E))\) in the notation of v20.
Indeed the logarithmic kernel has integral \(O(\operatorname{rad}(E)^2)\) per unit mass there.
Choosing distinct large coordinates at that point and applying Jensen at twice the disk radius controls one area without counting \(D\), leaving two determinant counts.
The central identity and disk averaging in v20 (13)–(16) compare the area weight at \(s\) to the zero weight at \(s/2\) with factor tending to one as the disk parameter tends to zero.
Only row zeros need the enlargement by 64.
The power substitution preserves \(js\) and both weighted counts.
At depths \(t>16/j\), disks meeting denominator zeros charge row zeros, and the remaining large losses have angular fraction at most \(\min(1,16W(s)/(jt))\), where \(W\) sums the normalized means.
Integration against \(dt/t\) costs \(O(1+\log(2+W(s)))\).
On good disks Harnack bounds the loss by \(3jt/16\), leaving an error at most \(2e^{-jt/4}\) and hence integrable area by Cauchy's estimate.
Thus the constants for the exceptional disks do not multiply the determinant count.

Jensen on each normalized difference bounds that common distinct count at \(s/2\) by the corresponding mean plus \(\log 2+1/2\), since \(js\le1\) and the initial determinant coefficient has modulus at least one.
Averaging supplies the divisor three.
The resulting coefficient tends to \(2/3\), so one can make it less than \(3/4\) before absorbing \(W(s)/8\).
The remainder tends to zero for each fixed tuple by finiteness of \(W(0)\).
The uniform cost follows from geometric summation with the additional linear term in the iteration index.
Restoring each monomial decreases its mean.

One of the three maxima \(K_{lm}\) is at least \(H_aH_b/2\), because the second row has two coordinates of modulus at least \(H_b/2\).
Each other maximum is at least \(|D|/2\).
Taking logarithmic means therefore bounds the sum of the two row heights by the three cross means plus \(\log 8-2m_s(D)\).
Isolated common zeros have integrable logarithms.
At \(s=1/\max(H,j)\) the last measure is at least \(-1\), and monotonicity gives (2) also for \(H<j\).
Each row height is nonnegative by its nonzero integral constant vector.
The constant comparison row in (3) costs at most \(K\), and if the determinant vanishes the coordinate with the larger constant modulus controls the whole pair by proportionality.
For (1) the common monomial removal makes both rows nonzero at zero and the six costs sum to \(M+2m(U)+2m(V)+\sum_i\mathcal M(W_i)\le M+2S\).

### The single row and the two radii

Constant quotients, including \(C=0\), satisfy (5) by the proportional case.
For all other rows the substitution of \(z^{64}\) preserves both means at the rescaled depths and all costs.
The logarithmic derivative gains the factor 64, the agreement order is at least \(64(N+1)\), and scaling the degree bound and \(B_*\) together preserves their ratio.
The transformed indices stay distinct and in range.

The log Euclidean norm differs from the log maximum by at most \(\tfrac12\log 2\).
Its central value belongs to \([0,K+\tfrac12\log 2]\).
Factoring common zeros adds the minimum orders as atoms to the spherical area in the normalized Laplacian.
There is no atom at zero and the weighted sum of the other atoms is bounded by \(K\).
In the cylinder the weight is \((v-s)_+\) with one copy per period.
For \(v\ge2/B_*\), \(v\le2(v-1/B_*)\) bounds the tail by twice the Euclidean mean increment at the initial radius, proving (6).

In (7) the map \(-f\) has the same spherical derivative as \(f\).
Its preimages of \(0,\infty,1\) after cancellation force zeros of \(A,B,C\).
The map extends meromorphically past the lifted closed disks, has finite fibers there and has finite spherical boundary length.
In the convention of v20, Ahlfors gives \(S(r)\le n+c\,\ell(r)\) for normalized area, distinct interior preimages and spherical length with multiplicity.
Since \(\ell(r)^2\le8\pi^2rS'(r)\), integration from four to six disk radii bounds the inner area by \(q_P+O(1)\).
Both disks lie within \(8E_P\).
When \(q_P=0\), harmonic normalization of \((1,f)\) on \(3E_P\) gives a bounded Green mass and hence a point in \(E_P\) with one normalized entry bounded below.
Harnack for its negative log modulus on \(2E_P\) and Cauchy's estimate for the resulting quotient give \(\sup_P f^\#\ll1/a\).
The enlarged disks have depths comparable to \(a\) and bounded overlap, so the global zero cost is \(O(K)\).

For (8), \(\int\big|\log|f|\big|\,d\nu=2h-m_s(A)-m_s(B)\le2h+1\) on the scaled boundary since \(\kappa s\le1\).
Removing monomials shifts the real logarithm by a constant and contributes at most \(a\kappa\le2\) to \(a|F|\).
The remaining interior zeros give \(-\log|\mathcal B(0)|\le K\) by their Jensen weights.
Reflection cancels the poles of \(F\) after multiplication by \(\mathcal B\), including shared roots, and circle factors have integrable logarithms by their linear-factor expansion.
For \(r=e^{s-a/4}\) we have \(1-r\gg a\).
The differentiated disk factors cost \(O(1/a)\), while the absolute angular mean of the differentiated analytic Poisson kernel is \(2/(1-r^2)\).
This bounds \(\langle a|\mathcal B F|\rangle\) by \(O(1+h)\).
Jensen for \(\mathcal B\) and concavity give (8) even with isolated zeros on the averaging circle.

### Slabs and summation

Write \(b=n_{j+1}\) in one interval.
The omitted terms of (4) have order at least \(b\), and clearing each included denominator once gives \(D_j\le d+\sum_{n\in I,\ n\le n_j}n\).
The constant term of \(F\) is allowed to be nonzero.
The slabs with \(a<8s\) have \(s/2\le a<8s\), and \(1<ab<L\) costs \(O(\log L)\) dyadic scales per interval.
For \(aD_j\ge1\) the unit cost is covered by the minimum in the final sum.

On the other slabs I checked the normalization in v27 (9)–(12) with the new \(\mathcal B\).
All three entries are analytic past the comparison circle, and the log maximum defining the common majorant is integrable even at poles of \(F\).
Dividing by its analytic exponential makes all entries bounded by one and preserves the order of the difference.
Reversal of both model polynomials to degree \(D_j\) bounds the decrease of their log maximum mean by \((v-a/4)D_j\).
This gives mean loss \(O(L+aD_j)\) using (8).
Model zeros cost \(O(aD_j)\), and a loss above \(ab/100\) throughout a rectangle charges \(O(L/(ab))\) in summed perimeters on the slab by its area comparable to \(a^2\).
Otherwise a maximizing normalized comparison entry at a witness is zero-free on \(4E_P\) after the zero discards.
Its negative log modulus increases by a factor at most \((5/3)^2\) on the rectangle.
The resulting loss at most \(ab/36\) leaves more than \(ab/2\) of the Schwarz decay, giving the stated relative error.

For a nonzero model the logarithmic derivative in \(w\) splits by sign and side of the circle into four sums of Cauchy kernels and a constant.
For a group of \(k\) kernels the positive real part gives a square-root mean at most \(\sqrt{2k}\) by taking the real part of the analytic square root.
Fatou covers equal radii.
The sub-mean bound on disks of radius \(a/32\) at witnesses where the derivative exceeds \(1/a\) in modulus charges \(O(\sqrt{aD_j})\) in perimeters.
On the rest its modulus is at most \(a^{-1/2}\) times its square root, giving the same integral bound for the divergence up to an absolute factor.

With \(q=|f|/(1+|f|^2)\), differentiation gives \(\nabla\Phi=q(-\Re F,\Im F)\).
Writing \(E=q|F-G_j|\) and \(\delta=e^{-ab/2}\) gives \(f^\#\le V_j\cdot\nabla\Phi+2E\) and \(E\le2\delta(1/a+f^\#+E)\) for nonzero models.
Since \(ab\ge64\) these imply the claimed projection bound.
A nonzero constant model has zero variation, and for the zero model the error alone bounds \(f^\#\).
The derivative bound (7) permits unweighted integration by parts.
The full scales for a fixed model before individual discards are consecutive because all restrictions on \(a\) are interval conditions.
Splitting common sides at subdivision points cancels the flux even at the periodic seam.
The end circles cost at most \(4\pi\) in length and every other exposed side is charged to a discarded perimeter.
Both \(\delta\) and \(L/(ab)\) have bounded dyadic sums per interval.

Each scale occurs at most once.
The base degree contributes only \(O(1+\log^+(d/B_*))\) by counting \(ad\ge1\) and summing geometrically below that threshold, also for \(d=0\).
Each included index contributes a bounded sum of \(\sqrt{an}\) over \(a\le1/n\).
For \(p=1+t\), \(L\ll p(1+(K+h)/p)\) and \(\log(1+x)\le\epsilon x+O_\epsilon(1)\) absorb the last height term uniformly.
This proves (5) for the integral row with arbitrary complex model coefficients in (4) and all integers \(1\le B_*\le N\) with \(\kappa\le B_*\).

The formal Euler recursion uses the negative residual coefficient at each order and is valid over the integers for \(X/Y\) since \(Y(0)=1\).
As \(f_1/f_2=X/Y\), logarithmic differentiation gives the negative sign in the displayed difference, with precision unchanged.
For \(N\ge J\), either chosen row therefore supplies the other model with the stated signed coefficients, and both rows have \(\kappa=k<J\).
For \(N<J\) monotonicity alone transfers the initial estimate.
In both cases the product of the row maxima controls both cross-products and removal of \(UV\) costs at most \(ks\le1\).
This includes \(T=0\), \(J=1\) and \(N=1\).
The first bound is unconditional under the row hypotheses.
The second removes the degree cost for \(d\le J\) and supplies no construction of a low-degree model or of inexpensive multipliers.

### Source evidence and limits

I found the source identifications and applicability sufficient at the scopes used.
I used Den09 v1, §1 for total logarithmic measure and Hay59, Part I, §1.2, (1.2) for the centered formula with circle zeros, through the source records below.
I accept Ahlfors, [§21, (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25), at the statement, metric and finite disk scope recorded in R1514 and R1547.
I compared the relevant arguments and bindings in R1514, R2518, R1544 and R1547 against the mathematical passages used here.
I used the recorded source inspections without reopening the original papers or auditing their full proofs.
The review covers the current mathematical arguments at the specified anchors, without relying on equality to historical file hashes.
I made no formal verification, priority determination or completion assessment of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two-row estimates](../../claims/Yin_C_G0917_v64.md#statement) | All hypotheses, normalization, quantifiers and both conclusions of (1). |
| [Finding](#finding) | [Individual heights](../../claims/Yin_C_G0917_v64.md#separate) | All integral triples in (2), degeneracies, constants, extraction and (3). |
| [Finding](#finding) | [Single row](../../claims/Yin_C_G0917_v64.md#continuation) | Full (4)–(6), scaling, central values, common zeros and both endpoints. |
| [Finding](#finding) | [Comparison on slabs](../../claims/Yin_C_G0917_v64.md#slabs) | All of (7)–(8), exceptional sets, model errors, variation and flux. |
| [Finding](#finding) | [Summation and application](../../claims/Yin_C_G0917_v64.md#sum) | Both degree costs, absorption, Euler transfer, small endpoints and limits. |
| [Finding](#finding) | [Triple comparison](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen convention and the three cross pairs in (4)–(5) over the integers. |
| [Finding](#finding) | [Three values](../../claims/Yin_C_G0917_v20.md#ahlfors) | Area normalization, atoms and the disk bound (6)–(7) for both triples. |
| [Finding](#finding) | [Local selection](../../claims/Yin_C_G0917_v20.md#local) | Green potentials and two determinant counts in (8)–(9). |
| [Finding](#finding) | [Radial inequality](../../claims/Yin_C_G0917_v20.md#radial) | Both alternatives of (10)–(12), including the determinant coefficient. |
| [Finding](#finding) | [Centered identity](../../claims/Yin_C_G0917_v20.md#center) | Cylinder, weights, power substitution and common atoms in (13)–(14). |
| [Finding](#finding) | [Disk averages](../../claims/Yin_C_G0917_v20.md#averaging) | Area and count weights and limiting coefficient in (15)–(16). |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Outer division, decay and exceptional integrals in (17). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | Threshold, identically zero entries, Jensen divisor in (18) and contraction. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion and uniqueness at every finite truncation. |
| [Finding](#finding) | [Two sums](../../claims/Yin_C_G0917_v25.md#targets) | Variable-radius upper bound (19), both order cases and the earlier spacing cost. |
| [Finding](#finding) | [Rectangles](../../claims/Yin_C_G0917_v27.md#area) | Geometry, overlap, preimage counts and derivative bound (6)–(7). |
| [Finding](#finding) | [Reflected factors](../../claims/Yin_C_G0917_v27.md#logarithm) | Scaled disk and logarithmic mean in (8) with monomials treated separately. |
| [Finding](#finding) | [Outer comparison](../../claims/Yin_C_G0917_v27.md#normalized) | Majorant, Schwarz decay, reversal and discards in (9)–(12). |
| [Finding](#finding) | [Direction](../../claims/Yin_C_G0917_v27.md#direction) | Kernel estimate, variation, absorption and boundary cancellation in (13)–(14). |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_G0917_v27.md#sum) | Dyadic charging by individual occupied orders in (15). |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure and monomial invariance. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered identity with initial monomials removed and circle zeros allowed. |
| [Finding](#finding) | [Disk Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive normalized kernel and harmonic reproduction for disk comparisons. |
| [Finding](#finding) | [R1514](Yin_R_G1514_v1.md#finding) | Ahlfors metric, disk assumptions and v20 radial comparison only. |
| [Finding](#finding) | [R2518](Yin_R_G2518_v1.md#finding) | Comparison of the integral Euler recursion in v22. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | Comparison of the upper bound in v25 (19) at all allowed depths. |
| [Finding](#finding) | [R1547](Yin_R_G1547_v1.md#finding) | Ahlfors statement, normalization, disk use and the v27 comparisons in (6)–(15). |
| [Finding](#finding) | [Lehmer scope](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the unrestricted question only. |
