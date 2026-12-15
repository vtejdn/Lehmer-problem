---
author: Yin
---

# Independent review of angular discrepancy at finitely many powers in C917 v216

<a id="finding"></a>
## Finding on the complete argument

At 2026-12-15T16:49 UTC I found the full statement, proof and scope qualifications of [C917 v216](../../claims/Yin_C_G0917_v216.md#statement) supported.
For every fixed integer \(B\ge2\) and every finite \(K\), there is an irreducible Salem polynomial \(P\) with \(\inf_{\gamma\in\mathcal C}E_1(\nu_P+\gamma)>K\), with \(\|D_{P_{[q]}}\|_\infty\le3q\) for all \(2\le q\le B\) and with strict interlacing at the square.
This disproves the proposed uniform implication without a measure restriction.
The shrinking examples have rational coefficients and fail integrality.
The upper estimate on genuine shrinking inputs and both alternatives of the unrestricted Lehmer problem remain open.

I reviewed for Yin in a separate agent context outside proof development and repair, with no collaborator dialogue, author defense or prior verdict on the submission.
I verified the working file's SHA-256 before inspection as `A1E7EB1721332E6F60D82FECA574BAD3F0570BDD77059100CFB7D9233CC78774`.
This finding covers that text before any decision append.
I read the assignment, local rules, Task and [allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation), then the exact claim, necessary mathematical passages and source records.
I formed my first findings before consulting prior assessments and review conclusions, then compared their bindings and checked the cited source passages.
The earlier objection concerning the end cut in v211 affects none of these inputs.
No current erratum was present at the final input check.

### Signed corrections and the choice of angles

Oddness gives mean zero, and the one-sided limits at \(0,\pi\) give the full endpoint jumps even for signed mass.
The \(q\) branches in (2) add the preimage jumps with multiplicities, have combined slope \(-M/(2\pi)\) and integrate to \(q\) times the original mean.
This fixes the additive constant, including at a collision across the period boundary.
Every frequency in \(J\) is odd and congruent to one modulo each tested \(q\), giving reflection symmetry and \(U_qF=0\).

With probability Haar measure the sine expansion gives \(2\pi i\widehat F(n)=x_n\) for \(n>0\).
The jumps supply the signed grid contribution \(r b_r/n\) for \(r\mid n\).
Primitive orbits of arbitrary order decompose by subtraction into integer combinations of complete grids.
Larger grids contribute nothing directly through frequency \(N\), but all their possible lower-order coefficients are allowed.
The zero coefficient vanishes, and orthogonal projection after multiplication by \(1-e^{i\theta}\) gives (4) with exactly the stated normalization.

The \(n\)-th difference has coefficient one on \(b_n\) and depends otherwise only on \(x_n\) and earlier coordinates.
Nonnegativity permits backward summation and integration over the entire countable lattice.
For each fixed earlier shift the translated unit intervals give the factor \(a\) on \(J\), and counting integers in each Gaussian superlevel interval gives at most \(1+a\) elsewhere.
Since \(\#J=\lceil N/Q\rceil\) and \(a\to0\), a single \(t=t(B)\) makes the expectation less than \(e^{-N}\).
One choice of \(x\) then forces every squared difference sum above \(N/t\), uniformly over all signs, conductors and multiplicities.

The bound \(2s\|F'\|_\infty\le N(N+1)/(2k)\le1\) permits each unit step with error at most one.
On the two halves the centered neutral counts equal \(R_l/2\) plus opposite errors of magnitude \(|l/2-kv/\pi|\le1/2\), including the extreme bins.
Rounding and variation cost at most one together, and the two real roots contribute \(1-\theta/\pi\) on the positive semicircle.
Thus (6) holds throughout the prescribed box in essential supremum.
It gives \(3q\) after summing the branches and costs at most \(12\pi\) in \(W\) before squaring.
Once \(\sqrt{N/t}\ge24\pi\), the corrected energy is at least \(N/(4t)\) for every correction.
Since \(N/\sqrt d\to1/(2\sqrt2)\), the constants \(c_B,k_B\) can be chosen independently of the seed.

### Genuine Salem polynomials

Both signs give the same folded square angle \(2u_j\).
The open intervals and decreasing cosine give \(a_j>w_j>a_{j+1}\) for \(1\le j<k\), with \(w_0>2>a_1\) and \(a_k>w_k>-2\).
The trace recurrence gives the distinct torsion nodes and the monic integral \(A_k\).
The symmetric Laurent expansion gives monic integral \(S_2\) of degree \(k+1\).

In C345 v52, sending one neutral representative to \(\sigma\) also sends its inverse to \(\sigma^{-1}\), exhausting both off-circle images.
Absolute values therefore isolate each exponent of any torsion relation.
This excludes every collision of powered conjugates, and transitivity gives a full orbit of degree \(d\) at every exponent \(hq\), even for \(q>B\).
Nonconstant character averages vanish by the geometric sum.
Uniform trigonometric approximation and folding give the product uniform law for the labelled angles.
For each fixed seed the box has probability \((s/(2\pi))^k>0\) and null boundary.
It supplies arbitrarily large common \(h\) for the whole finite test without requiring a uniform bound on the waiting time.
The total logarithmic measure \(h\log\sigma\) is unbounded at each such seed.

I checked the degree argument of C222 v1 directly.
The cubic \(z^3-z-1\) has no rational root, discriminant \(-23\), real root \(\theta>1\) and nonreal roots of modulus \(\theta^{-1/2}<1\).
Thus the nonreciprocal Pisot construction applies with the plus sign for all sufficiently large exponents.
The opposite signs at \(\theta\) and \(4/3\) place the Salem roots in this bounded interval.
Two different exponents cannot give the same root there, and for each fixed degree bound the coefficient bounds allow only finitely many monic integer minimal polynomials.
Hence degrees tend to infinity.

For C345 v38 the defect is \((k+1)-k-1=0\).
When \(M(P_{[2]})\le2\), interlacing bounds the sum of the positive residues by the trace variance, at most \(25/4\).
Monic division gives integral moments, so the periodic trace sequence is integer valued with Fourier algebra norm at most \(25/2\).
The finite coset bound and the clearing identity give a nonzero bounded-term integer polynomial of constant term one and exactly the same measure, since every clearing factor has measure one.
The fixed-support gap applies, and above two the logarithm already exceeds \(\log 2\).
Thus \(2m(P)=m(P_{[2]})\ge\eta(0)>0\).
This use of the full integral polynomials requires no inference of integrality from the angular observations.

### Rational comparison and source scope

For each fixed \(B\) and every sufficiently large \(k\), each chosen interval maps under \(2\cos\theta\) onto an open interval in \((-2,2)\) containing a rational trace.
These choices preserve both inequalities and strict alternation, with no irreducibility assertion.
Only \(r\) contributes to \(\eta=\log r\sim1/\log d\), so the comparison scale is asymptotic to \(\log d/(\log\log d)^3=o(\sqrt d)\).
The reduced denominator \(\lceil\log d\rceil>1\) of \(r\) must divide the leading coefficient after clearing denominators.
The resulting total logarithmic measure is at least \(\log 2+\eta\).

I found the source identifications sufficient at the scopes below.
Dub23 before Lemma 5 gives joint independence, whereas Lemma 5 alone gives individual irrationality.
That passage and Smy15 Lemma 2 provide attribution for steps proved in C345 v52.
I accept the construction as stated in Smy15 and the two external gap inputs in C345 v38 at statement and applicability depth.
I did not audit Salem's original proof or the proofs of the finite coset and fixed-support theorems.
This is a mathematical review of v216, with no Claim adoption or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v216.md#statement) | Both bounds in (1), constants, all seeds, full power orbits, simultaneous interlacing and degree and measure quantifiers. |
| [Finding](#finding) | [Power action](../../claims/Yin_C_G0917_v216.md#proof) | Endpoint jumps, slope, zero mean, all preimages and the Fourier action in (2). |
| [Finding](#finding) | [Signed corrections](../../claims/Yin_C_G0917_v216.md#corrections) | Integral grids, first differences, projection and one uniform choice against the entire lattice in (3)–(4). |
| [Finding](#finding) | [Folded angles](../../claims/Yin_C_G0917_v216.md#angles) | Rounding, both counts, essential error, branch sum and the uniform energy bound in (5)–(6). |
| [Finding](#finding) | [Square and realization](../../claims/Yin_C_G0917_v216.md#square) | Trace polynomials, strict order, simultaneous visits, irreducibility and unbounded degrees. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v216.md#limits) | Exact failed implication, absolute gap for the square, rational choices, asymptotics and clearing denominators. |
| [Finding](#finding) | [Angular conventions](../../claims/Yin_C_G0917_v213.md#statement) | Definitions of signed discrepancy and energy at order one only. |
| [Finding](#finding) | [Full power polynomial](../../claims/Yin_C_G0911_v1.md#digits) | Multiplicity convention only, extended explicitly in v216. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0912_v7.md#finite) | Comparison of signed coordinates only, with the grid identity checked in v216. |
| [Finding](#finding) | [Salem power statement](../../claims/Yin_C_G0345_v52.md#statement) | Degree and convention for full interlacing. |
| [Finding](#finding) | [Powered phases](../../claims/Yin_C_G0345_v52.md#powers) | Torsion independence, all positive powers, joint distribution and folding. |
| [Finding](#finding) | [Power decision](../../claims/Yin_C_G0345_v52.md#decision-power-interlacing-density-reviewed) | Selection of that phase argument and its review. |
| [Finding](#finding) | [Cubic seed statement](../../claims/Yin_C_G0222_v1.md#statement) | Unbounded Salem degrees at the unspecified large-exponent threshold. |
| [Finding](#finding) | [Cubic argument](../../claims/Yin_C_G0222_v1.md#argument) | Only the construction and degree escape in the retained argument. |
| [Finding](#finding) | [Salem factors](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Pisot hypothesis, plus sign, root interval, distinctness and bounded-degree finiteness. |
| [Finding](#finding) | [Seed decision](../../claims/Yin_C_G0222_v1.md#decision-complete-retained-proof-adoption) | Selection of the cubic construction and its self-review. |
| [Finding](#finding) | [Interlacing gap](../../claims/Yin_C_G0345_v38.md#statement) | Monic integral square trace, simple torsion nodes, defect zero and positive total measure. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0345_v38.md#poles) | Variance bound and integrality of moments with no unused roots. |
| [Finding](#finding) | [Sparse representative](../../claims/Yin_C_G0345_v38.md#sparse) | Finite Fourier norm, cosets, clearing factors and exact measure at defect zero. |
| [Finding](#finding) | [Gap decision](../../claims/Yin_C_G0345_v38.md#decision-torsion-interlacing-reviewed) | Selection of the gap proof and its two external inputs. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Full root list and leading coefficient in the integral and rational cases. |
| [Finding](#finding) | [Product formula](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (2), including complex coefficients. |
| [Finding](#finding) | [Salem edition](../literature/Smy15/readme.md) | Identification of the 25-page author rendering. |
| [Finding](#finding) | [Salem definition](../../literature/pdf/Smy15.pdf#page=1) | Section 1, degree and full conjugate signature. |
| [Finding](#finding) | [Power attribution](../literature/Smy15/Yin_U001.md#smy15-u001) | Lemma 2 only. |
| [Finding](#finding) | [Positive powers](../../literature/pdf/Smy15.pdf#page=2) | Lemma 2, unchanged degree and Salem property. |
| [Finding](#finding) | [Construction scope](../literature/Smy15/Yin_U002.md#smy15-u002) | Sufficiently large exponent, nonreciprocal seed and cyclotomic factors. |
| [Finding](#finding) | [Construction statement](../../literature/pdf/Smy15.pdf#page=6) | Section 3.1, plus sign and reciprocal exception. |
| [Finding](#finding) | [Joint independence](../literature/Dub23/Yin_U001.md#dub23-u001) | One argument per inverse pair together with \(\pi\). |
| [Finding](#finding) | [Independence passage](../../literature/pdf/Dub23.pdf#page=2) | Printed p. 863, paragraph preceding Lemma 5. |
| [Finding](#finding) | [Finite cosets](../literature/San20/Yin_U001.md#san20-u001) | Normalized finite transform and signed coset count independent of period. |
| [Finding](#finding) | [Sanders](../../literature/pdf/San20--arxiv-v5.pdf#page=1) | Version 5, pp. 1–2, normalization and Theorem 1.1. |
| [Finding](#finding) | [Sparse gap](../literature/DS17/Yin_U001.md#ds17-u001) | Univariate nonzero integer case of isolation of zero. |
| [Finding](#finding) | [Dobrowolski and Smyth](../../literature/pdf/DS17.pdf#page=2) | Equation (3), bounded monomial class and Theorem 2. |
| [Finding](#finding) | [Phase review](Yin_R_G0562_v52.md#power-interlacing-density) | Independent coverage of the Salem orbit and product Haar argument. |
| [Finding](#finding) | [Seed review](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-review of the cubic and degree escape, independently checked here. |
| [Finding](#finding) | [Gap review](Yin_R_G0562_v38.md#torsion-interlacing) | Independent coverage of residues, clearing, source hypotheses and the total gap. |
| [Finding](#finding) | [Angular review](Yin_R_G1921_v1.md#finding) | Signed normalization only, excluding the path estimates. |
| [Finding](#finding) | [Power notation review](Yin_R_G1126_v1.md#finding) | Full root lists only. |
| [Finding](#finding) | [Coordinate review](Yin_R_G1179_v1.md#finding) | Signed binomial representation only. |
| [Finding](#finding) | [Approximation comparison](../../claims/Yin_C_G0147_v11.md#sampling) | Cross-check of product trigonometric approximation for fixed dimension only. |
| [Finding](#finding) | [Approximation review](Yin_R_G1263_v1.md#finding) | Independent check of the product kernel estimate only. |
| [Finding](#finding) | [Observation boundary](../../claims/Yin_C_G0910_v16.md#statement) | Comparison with deficient-rank rational observations, without using a theorem about angular data. |
| [Finding](#finding) | [Rank review](Yin_R_G1668_v1.md#finding) | Scope of the independent rank comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Context on 2026-12-15 UTC for testing the full integer polynomial and retaining the shrinking-measure restriction. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active scope for the unrestricted question. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Normalization and distinction between a failed sufficient mechanism and completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer inputs and both total-measure alternatives. |
