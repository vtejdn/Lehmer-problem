---
author: Yin
---

# Independent review of the finite bounds for complete power products

<a id="finding"></a>
## The first crossing gives both bounds uniformly in the corrections

At 2026-12-29T09:25 UTC I found the full argument of [C967 v4](../../claims/Yin_C_G0967_v4.md#statement), including (1)–(12) and the comparisons, sound at the stated scope.
The reviewed working file has SHA-256 `DE1A3CE062AEA5505E2164E482175D2391AA952556587AD27118D3A361662ED1`.
I was the separate Codex reviewer for Yin, outside proof development and repair.
I received the candidate and checking instructions in isolation and reported my initial mathematical findings before consulting the selected decisions and review records of the dependencies.
An author check adjoining the degree estimate in C147 v5 concerned that older argument alone.
I received no prior verdict or development discussion on C967 v4.
The sole change from my first input, SHA-256 `3A1140C2C689474D5A8F927308ABA3534874D4AA01C3F5CBED783A0CCB316C80`, clarifies the comparison with C917 v104 below.
Reversing that wording change reproduced the first digest.

### Arithmetic and the two projections

For every \(j\ge1\) and \(R_1\mid R\), \(R_1\mid b\) and \(h/l\) is integral for \(l\mid h\).
The full powers have integer coefficients by symmetry, constant one and leading coefficient of modulus one by the unit hypothesis.
Each has measure \(k\mu\) at exponent \(k\), including all repetitions.
Summing with and without the Möbius signs gives the two products in the data.
The positive signed measure forces an exterior factor to survive cancellation, and the cyclotomic factors and both projections contribute no exterior bases.

Successive removal of binomials gives integral exponents for both constant-one series.
In the trace \(t_{jn/l}=\sum_{i\mid jn/l}i f_i\), write \(a=jn/i\).
The Möbius sum over \(l\mid(a,R)\) leaves precisely the divisors \(a\mid n\) coprime to \(R\).
Division by \(b\) introduces \(h=j/b\), and the dilations at \(l\mid h\) exclude the primes missing from \(R_1\).
In the correction, division by \(b\) leaves \(\mu_{\rm M}(l)/l\) at the dilation \(l\), giving exactly \(J_*g\).
This verifies (4) without any asymptotic prime condition, also for \(R_1=1\) and \(j=1\).
The inverse identity follows from the divisor sum of the Möbius function on integers coprime to \(R_1\).

Without a crossing, \(r=J_*K_*r\) has at most harmonic growth, so the exponential of \(-b\sum r_n z^n\) would extend \(H\) throughout the disk with no zero or pole.
The surviving exterior base rules this out.
For reflection the normalized factors have boundary moduli \(\max(1,|\alpha|)\).
For directions, multiplying the squared one-factor identity in C909 v7 gives \(|P_o|\le |P|\) for each complete polynomial separately because its bases have product of moduli one.
Every unit-circle factor cancels in \(P_o/P_f\).
The two cross products there thus give the claimed ratio and bounds, including collisions.
The squared coefficient excesses are at most \(e^{2M}-1\) for each factor and \(e^{4M}-1\) for their product.

### Strict prefix and the mixed estimate

In the logarithmic derivative formula the index \(m=N/a\) contributes \(b\mu_{\rm M}(a)r_m/a\) and the convolution contributes \(bw_i\mathcal B_{ik}r_k\) at \(i+k=m\).
The absolute matrix only loses entries under the coprimality restriction.
I checked the weighted row and column estimates of C909 v7, including the spacing \(N|a-a'|/(aa')\ge k^2/N\) in each column.
Below that spacing there is at most one entry per column, giving summable norms \(O(\sqrt{K/N})\) on dyadic blocks beginning at \(K\).
The column bound \(\sqrt{k/N}\) and the quadratic bound give the summable dual exponent \(1/p-1/2>0\), including \(p=1\).
Only the quadratic estimate is needed for the transpose in the bound for \(|k-i|\).
The linear weights have squared sum at most \(\zeta(2)\).
Absorbing \(O(\sqrt M+M)\) against \(b/2\) is uniform for \(b\ge1\), and (5) uses only \(k<N\).
This also excludes \(N=1\) in the small window.

The strict inequality before \(N\) forces \(|e_n|\le2|(K_*c)_n|\), even if the crossing itself is a tie.
Assigning whole entries preserves integrality and gives the factor four for both parts of any decomposition.
Absolute Gram entries on a support of size \(s\) are bounded by \(\zeta(2)\gcd(u,v)^2/(uv)\) by summing common divisors for rows and common multiples for columns.
The unnormalized gcd bound gives \(O(L(s))\) for each map, independently of the largest index.
For \(s>0\), \(\sqrt{s}\ll L(s)X\) implies \(s^{1/4}\ll X\), hence \(L(s)\ll L(X)\).
Empty support costs zero.
For the other part the kernel from block \(l\) to block \(m\ge l\) has norm \(O_{p,q}(2^{-(m-l)(1/p-1/q)})\) at reciprocal exponent \(1+1/q-1/p\).
The divisor convolution estimate includes \(p=1\), where the kernel exponent equals \(q\).
Two applications with \(p<q<q'<2\) and triangular restriction prove (2) via (5).
For (3) take \(p=1\) in the purely quadratic case and use monotonicity of \(L\) below \(M^{-1/2}\).
Setting \(x=0\) gives the other bound separately for each \(1\le p<2\).

### The directional energy

The distinct conjugates have nonzero integral discriminant.
The pairwise comparison in L462 v70 holds at every \(0<t<1\), giving the stated diagonal and smoothing costs at \(t=e^{-1/B_0}\).
The positive and negative logarithms of the moduli each have total absolute value \(m<1\) by the unit hypothesis, so \(\sum_i u_i=2m\) and \(u_i\le m\).

For \(x\in I\) and a counted point the Poisson numerator is at least \(1-e^{-2s}\) and the denominator is at most \((2+2\pi)^2s^2\).
Consequently \((n_I-Cd_0s)_+\le Cs(\rho_s(x)-d_0)_+\).
Integration divides the squared bound by the interval length, leaving the factor \(s\) in (7).
The two signs of the Fourier frequencies give the factor two.
Each scale contributes \(se^{-2sn}\le 2t^n\int_{s/2}^s e^{-nx}\,dx\), and these intervals are disjoint.

For each ordered pair the largest listed scale is admissible.
Choose the smallest admissible scale \(s\).
If \(u_i+u_k<s/2\), either the distance exceeds \(s/2\) or \(1/B_0>s/2\).
The latter includes coincident directions at the last scale.
In the complementary case the crude logarithmic bound suffices since \((u_i+u_k)/s\ge1/2\).
A point and its partner then lie in a union of at most three adjacent cells, interpreted periodically without duplicating cells.
For \(m_I\le6Cd_0s\), summing \(m_Iq_I\) costs \(O(d_0\sum_i u_i)\).
Above that threshold \(m_Iq_I\le4(m_I-3Cd_0s)_+^2\).
Each squared excess on a union is bounded by three times the sum of its cell excess squares, with overlap at most three.
This gives \(O(d_0\log(2B_0)+E_t(w))\) before the logarithm in (8), proving (6) even for diagonal pairs and repeated directions.

### Length, rounding and the shorter uncorrected test

The \(k\)-th powers form one orbit with common multiplicity \(q\le k\).
The corresponding minimal polynomial has degree \(d/q\) and measure \(k\mu/q\le M<1\).
Repeating each entry multiplies the energy by \(q^2\), so the cost is proportional to \(qd\).
Adding the \(D\) norm bounds and dividing by \(b\) before squaring gives the factor \(D^2/b^2\) in (9).

With the corrections removed, the support below \(N\) lies in \([1,H_0]\) by the divisor bound on \(K_*c^{(0)}\).
Cauchy–Schwarz at \(n=am\) charges \(m|c^{(0)}_m|^2/a\) per squarefree divisor before the divisor count.
Summing gives the harmonic factor in (10).
The periodic numerator over coprime residues recovers exactly the terms \(ne_nz^{an}\) for all admissible \(a\), including every \(a\ge1\) when \(R_1=1\).
Each nonzero index costs at most \(R_1n\) degrees on either side.
The other logarithmic derivative costs at most \(Dd\) degrees and retains an interior pole, so the cleared difference is nonzero and its order at zero is at least \(N\).
This gives (10), also for empty support.
The original unit has \(d\ge2\) and \(\mu\gg\log^{-3}(2d)\).
Thus \(R_1,D,\lambda\le j\ll\log^3(2d)\), and applying the divisor estimate at a sufficiently small exponent absorbs all remaining logarithms in (1).

Conjugation makes the rounded entries real, and the same divisor bound makes the correction finite.
For \(R_1=R\), splitting each squarefree divisor between the primes of \(j\) and their complement gives exactly the sample at \(jn\) for either projection.
On \(n<N\) the unique nearest integer is \(e_n^{(0)}\), so \(J_*\theta=-r\) there.
One convolution bound from \(p\) to \(q<2\) and the matrix bounds give both assertions of (11).

On the successive doubled intervals the tail estimate sums because \(\sum_{l\ge0}2^{-l}(1+l)^\kappa<\infty\).
At \(H_1\) the ratio of this tail to the squared lower bound for \(c^{(0)}\) is \(O((1+\log C)^\kappa/C)\).
Thus (12) holds whether \(H_1\) precedes or exceeds \(N-1\).
For a prime power with both degrees preserved and full normalization, \(D=2,\lambda=1,b=j\) and \(M\le3j\mu/2\).
The ceiling is harmless since \(d/j\to\infty\).
This tail argument charges only the uncorrected powers.

### Boundary consequences and comparisons

Radial approximation gives the reflected Fourier formula even at unit-circle bases by square summability of \(1/n\).
For the direction primitive the coefficient of its distributional derivative at \(-n\) is \(nv_n\), giving the factor \(-1/(2\pi i)\) for the primitive.
The two Parseval constants follow with probability measure.
When both Möbius sums vanish the degree cancels, including the factor \(l\) from substitution in each correction.
Differences of a consistent one-sided representative then count half-open arcs.
For \(j=2a\) dyadic the linked correction has exponents \(2a,-a\), while \(R_1=1\) gives \(b=a\).
The quotient of the full lower bound by \(2a\) diverges as \(a\mu\to0\) in the linked case.

For any complex polynomial presentation common nonzero roots cancel and monomials have no effect on either centered quantity.
Root angles reverse parameter angles, preserving the discrepancy bound.
The sector argument and the centered logarithmic second moment each bound the corresponding norm by a constant times the larger support size.
For the latter, integrating \(2tA_*e^{-t/(k-1)}\) costs \(2A_*(k-1)^2\) for \(k\ge2\), and a single term has zero centered logarithm.

C909 v7 alone uses the complete degree \(Dd\) and has no multiplier \(b\).
For C917 v104, \(A_H(x)^{1/2}\le\|x\|_2\), while splitting each cutoff into halves bounds \(A_H\) by twice the maximal octave mass.
The revised comparison correctly describes localization at a reciprocal-depth power with an arbitrarily small exponent loss.
The present \(p<2\) estimates do not assert that localization for \(p=2\).
C917 v111 allows \(j\to\infty\) in a fixed positive window below \((\log 2)/8\) with the uncorrected interpolation cutoff \(\lceil cd/j\rceil\).
The exact valuation assertion of v112 uses degree preservation for every power, and v129 and v130 have additional depth hypotheses.
These comparisons impose no further hypotheses on (1)–(12).

### Sources and limits

I checked the cited mathematical passages and then compared the corresponding adopted review scopes.
For C909 v7 I used [R1483](Yin_R_G1483_v1.md#finding) also for the classical attributions of the factorization, Schur test, convolution and Fourier identities.
For the finite gcd estimate I used LR17b, arXiv:1408.2334v1, Theorem 5 on p. 5, with the mean-zero sawtooth and inner product \(\gcd(u,v)^2/(12uv)\).
The proof uses the full sum within the maximum, avoiding the separate normalization in its display (4).
For the degree bound I checked the estimate cited through L462 v70 and C147 v5 and independently matched Voutier's Corollary 2, arXiv:1211.3110v1, p. 4, giving \(\mu>2/\log^3(3d)\).
This needs no inference of independence from the historical review of C147 v5.
For the support implication BS13, Theorem 2.1, p. 556, applies with purely imaginary frequencies on a full period.
I accept these external inputs at the recorded statement and applicability scopes.
I found no missing mathematical premise or unresolved source issue for this use.

I checked the mathematical antecedents of the origin paragraph and the scope of the [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract).
I did not audit the development history, reprove the comparison theorems, inspect original external proofs anew or perform formal verification.
This finding concerns the intermediate Claim alone.
It gives no control of odd orders in the difference and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0967_v4.md#origin) | Mathematical antecedents and the absence of a rotation hypothesis. |
| [Finding](#finding) | [Data](../../claims/Yin_C_G0967_v4.md#data) | Full multiplicities, signs, measures, corrections, projections and inverse kernels. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0967_v4.md#statement) | All quantifiers of (1)–(3), both dyadic examples and the restriction on corrections. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0967_v4.md#arithmetic) | Integral identity (4), existence, analytic factors, masked matrix and absorption in (5). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0967_v4.md#transfer) | Integral split, restricted Gram estimates and convolution for \(1\le p<2\). |
| [Finding](#finding) | [Directional energy](../../claims/Yin_C_G0967_v4.md#energy) | All of (6)–(8), smoothing, scale assignment, overlap and coincident directions. |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0967_v4.md#prefix) | Multiplicity, weighted support, pole comparison, degree costs in (9)–(10) and (1). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0967_v4.md#rounding) | Finiteness, ties, sampling, exact prefix cancellation and (11). |
| [Finding](#finding) | [Uncorrected cutoff](../../claims/Yin_C_G0967_v4.md#uncorrected) | Tail, choice of constant in (12), degree preservation and the condition for a shorter horizon. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0967_v4.md#comparison) | Fourier conventions, primitives, supports, scales, corrections and comparisons after clarification. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Original gap question and measure convention for context only. |
| [Finding](#finding) | [C909 v7 setting](../../claims/Yin_C_G0909_v7.md#support) | Complete pair and general complex presentations. |
| [Finding](#finding) | [C909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Both projections, original norms and prefix, reflected Fourier normalization. |
| [Finding](#finding) | [C909 v7 analytic factors](../../claims/Yin_C_G0909_v7.md#analytic) | Closed disk cancellation, ratio and Parseval excess for each projection. |
| [Finding](#finding) | [C909 v7 matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Both absolute estimates in (6) at every index, including the block bound at one. |
| [Finding](#finding) | [C909 v7 crossing](../../claims/Yin_C_G0909_v7.md#crossing) | Logarithmic derivative (7), retained divisors and both bilinear terms. |
| [Finding](#finding) | [C909 v7 integer estimates](../../claims/Yin_C_G0909_v7.md#integers) | Restricted Gram norms and block estimates (9)–(10) under deletion of divisors. |
| [Finding](#finding) | [C909 v7 cutoff](../../claims/Yin_C_G0909_v7.md#cutoff) | Rational comparison by order of vanishing after clearing denominators. |
| [Finding](#finding) | [C917 v22 binomials](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion and uniqueness at constant term one. |
| [Finding](#finding) | [C917 v111 corrections](../../claims/Yin_C_G0917_v111.md#data) | Full products, signs, exponents, normalization and degree. |
| [Finding](#finding) | [C917 v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Formal divisor calculation in (7) for arbitrary fixed prime sets. |
| [Finding](#finding) | [C917 v182 degree](../../claims/Yin_C_G0917_v182.md#degree) | Weighted Cauchy–Schwarz calculation in (6) alone. |
| [Finding](#finding) | [L462 v70 energy](../../ledger/Yin_L_G0462_v70.md#energy) | Pairwise discriminant comparison at general smoothing and the lower bound for units. |
| [Finding](#finding) | [C147 v5 measure](../../claims/Yin_C_G0147_v5.md#argument) | Large-degree total measure input in (4), independent of the later inversion. |
| [Finding](#finding) | [C147 v7 divisors](../../claims/Yin_C_G0147_v7.md#sampling) | Divisor growth bound at any fixed positive exponent. |
| [Finding](#finding) | [C917 v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | Real reflected list, sample at multiples, tie convention and finite correction. |
| [Finding](#finding) | [C904 v223 support](../../claims/Yin_C_G0904_v223.md#support) | Signed sector discrepancy and periodic primitive for complex presentations. |
| [Finding](#finding) | [C879 v1 sectors](../../claims/Yin_C_G0879_v1.md#angular-count) | Ray argument with multiplicities and half-open arcs. |
| [Finding](#finding) | [C147 v204 logarithms](../../claims/Yin_C_G0147_v204.md#blocks) | Measurable sublevel sets and centered second moment through (4) only. |
| [Finding](#finding) | [C917 v104 scale](../../claims/Yin_C_G0917_v104.md#scale) | Definition of the squared norm, depth, threshold and exponent loss. |
| [Finding](#finding) | [C917 v104 localization](../../claims/Yin_C_G0917_v104.md#application) | Weighted energy bounded by the maximal mass on an octave up to a factor two. |
| [Finding](#finding) | [C917 v104 dyadic comparison](../../claims/Yin_C_G0917_v104.md#dyadic) | Equation (7), reflected full powers and shrinking depth. |
| [Finding](#finding) | [C917 v111 prime powers](../../claims/Yin_C_G0917_v111.md#statement) | Comparison with the fixed window, determinant, corrections and uncorrected interpolation length. |
| [Finding](#finding) | [C917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Growing or fixed primes with the indicated normalizations. |
| [Finding](#finding) | [C917 v112 data](../../claims/Yin_C_G0917_v112.md#data) | Power products with complete multiplicities. |
| [Finding](#finding) | [C917 v112 classes](../../claims/Yin_C_G0917_v112.md#classes) | Cofactor restriction and exact valuations. |
| [Finding](#finding) | [C917 v112 comparison](../../claims/Yin_C_G0917_v112.md#statement) | Degree and window conditions on the exact valuation conclusion. |
| [Finding](#finding) | [C917 v129 depths](../../claims/Yin_C_G0917_v129.md#data) | Depth and power restrictions in (1). |
| [Finding](#finding) | [C917 v129 valuation](../../claims/Yin_C_G0917_v129.md#valuation-norm) | Separate congruences and derivative norms on valuation classes. |
| [Finding](#finding) | [C917 v129 comparison](../../claims/Yin_C_G0917_v129.md#statement) | Selected class and the order of quantifiers in (3). |
| [Finding](#finding) | [C917 v130 depths](../../claims/Yin_C_G0917_v130.md#data) | Depth, integrality and power assumptions in (1). |
| [Finding](#finding) | [C917 v130 comparison](../../claims/Yin_C_G0917_v130.md#statement) | Occurrence deletions and degree costs under the stated assumptions. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability measure and total root formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with zeros on the circle. |
| [Finding](#finding) | [LR17b](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5, distinct dilations and the unnormalized Euclidean gcd matrix. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original nontorsion unit of degree at least two. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Unit disk Poisson kernel and mass convention. |
| [Finding](#finding) | [AF14](../literature/AF14/readme.md#positive-roots) | Necessary direction of Proposition 1 on each rotated real part. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, pure imaginary frequencies and measurable subsets. |
| [Finding](#finding) | [R1483](Yin_R_G1483_v1.md#finding) | Prior C909 v7 checks of the cited analytic estimates and classical source identifications. |
