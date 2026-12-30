---
author: Yin
---

# Independent review of the upper bound for ordered quadratic returns

## Finding

At 2026-12-30T12:49 UTC I completed an isolated independent review for Sheng Yin of the entire working [C1001 v3](../../claims/Yin_C_G1001_v3.md#statement) with SHA-256 `A48E942A0F889D29632A3B7109DEB59AFF3B60772ED3E24EBA1216A49A4BAB0C`.
I was a fresh-context Codex reviewer with no role in developing the proof.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld.
I then checked the relevant decisions, retained arguments following older histories, source evidence and prior findings at the interfaces below.
I received no prior verdict on v3 or author defense.

I found no mathematical gap in (1), (A), (2), (D), the cyclotomic example or the conditional implication from (9).
The estimate holds simultaneously for the stated moduli under the stated growth condition on the length.
The implication from shrinking strict minimality to (9) remains open.
This finding covers the intermediate claim only.

### The return law and the two Fourier normalizations

In C281 v1 let \(H_\beta=n\max(1,|\beta|)^{n-1}\).
Centering the binary sums puts each embedding in radius \(H_\beta/2\).
A shared half-open cell of width one on a real axis and \(1/\sqrt2\) on each complex axis would give a difference of modulus below one in every embedding.
The integer norm excludes a nonzero such difference.
The real count is at most \(H_\beta+2\le4H_\beta\), and the complex count is at most \((\sqrt2 H_\beta+2)^2\le(4H_\beta)^2\) for the two embeddings of that place.
The affine passage to signs preserves the number of endpoints.
Cauchy–Schwarz on the endpoint masses gives \(\Pr(\mathcal E)\ge(4n)^{-d}e^{-(n-1)\mu}\) for every length used here.

On a return, monic division gives the integral quotient with the asserted support, including the zero quotient when \(n=d\).
In the notation of v1, the diagonal vanishes in \(W(\alpha^{-1})U(\alpha)\), so the two cross terms of the ordered difference give \(2(B-\iota B)\).
The basis beginning with \(-1\) is triangular with unit diagonal entries up to sign.
Using \(\iota b_h=-p_h-b_{d-h}\) gives coefficients \(2(c_h+c_{d-h})\) for \(1\le h<g\) and \(4c_g\) at the middle.
Their vanishing also kills the scalar by reciprocity.
Dividing the paired coordinates by two and the middle coordinate by four gives \(Y(x)-Y(y)=VU_J\), including the single coordinate for \(g=1\).

Modulo two, the coefficients of \(P(X)Q(X)Q(X^{-1})\) are symmetric about \(g\), and only \(p_g Q(1)\) survives at the middle.
Subtracting these coefficients from \(Q(1)\) in the formula for \(c_h\) gives even paired sums and middle parity \((1-p_g)Q(1)\).
For even \(p_g\), the two bit quotients evaluated at one have matching parity with probability \(r^2+(1-r)^2\ge1/2\) on an endpoint fiber with parity mass \(r\).
For odd \(p_g\) the middle is already even.
This proves the claimed lower bound on \(\rho_1\).

The return event depends only on \(W\), leaving the common signs independent and fair given \(W\).
On \(D\), the vector \(VU_J/2\) is integral for every sign choice, so the exponential is independent of the lift and summing it produces the factor \(m^g\).
Off \(D\) the congruence is impossible.
Equality of the endpoint and the residue of \(Y\) modulo \(2\mathbb Z^g\) picks out exactly \(\mathcal E\cap D\), even though individual \(Y\) values can be fractional.
Independence before conditioning therefore gives the squared moduli in (3) with the single denominator \(\Pr(\mathcal E)\).
This proves nonnegativity after averaging over returns.
Doubling embeds \(G_m\) into \(G_{2m}\) with unchanged phases.
In v2 the two lifts separated by \(me_g\) differ by the middle parity sign, so their average inserts the full indicator and their sum gives twice the v3 coefficient.
This includes \(m=1\) and requires no large-degree hypothesis.

### The two digit averages and the signed estimate

Formal division by \(P\) gives \(q_i=W_i\) plus an integral combination of earlier digits.
Among the active offsets the smallest possible one is \(b\), occurring once even at \(b=g\).
Formula (4) consequently holds also when the coefficient at \(b\) vanishes modulo \(m\).
Before conditioning on a return, the two multipliers of the hole indicator are known before \(W_j\).
After replacing that indicator by \(1/2\), the remaining random term at \(j\ge b\) uses only digits through \(j-b\).
Averaging its last digit gives the cosine multiplier \((1+\cos(2\pi a))/2=\cos^2(\pi a)\) and the signed sine multiplier \(\sin(2\pi a)/2\), both multiplying \(\cos(2\pi B_j)\).
The earlier indices give \(b/(2n)\) in the first average.
The two filtrations justify separate martingale estimates for the four errors.

For each sum the conditional exponential bound \(e^{2t^2}\) per difference gives \(2e^{-n\eta^2/8}\) at \(t=\pm\eta/4\).
The same bound covers the hole count.
There are at most \(g(64n)^{g+1}\) triples of modulus, position and frequency, including zero frequencies.
Since \(64n\le(4n)^2\) for \(n\ge4\), the total prefactor \(8g(64n)^{g+1}+2\) is eventually at most \((4n)^{4d}\).
With the return cost and \(\eta^2=256(\mu+d\log(4n)/n)\), the resulting exceptional probability is at most
\[
 (4n)^{-27d}e^{-(31n+1)\mu}\le(4n)^{-10d}.
\]
Thus a single event suffices for (B), including all multiples used subsequently.

For \(u=t-t'\) the distance inequality gives \(S(u)\le4s\).
For \(1\le k\le K\) the loss in \(C_{ku}\) from the hole density is at most \(8\pi^2/200^2<0.002\).
Once \(\eta,g/n\le0.001\), (B) gives \(\cos^2(\pi ka)H_{b,ku}\ge0.975\).
Both factors then exceed \(0.95\), and \(\cos^2(\pi/8)<0.95\) forces \(\|ka\|<1/8\).
Successively adding \(|a|<1/8\) to a value below \(1/8\) keeps the next value below \(1/4\), where distance equals magnitude.
Hence \(K|a|<1/8\), excluding a tie at the centered boundary.
The sine chord bound gives a signed main term at least \(0.95K|a|\) before the \(2\eta\) error, which suffices for (5).
For \(a=0\) the claimed inequality holds directly.

### Averaging over extensions and counting

Fix a prefix and two possible next digits.
The two independent extensions are uniform on their respective sets, which may have different cardinalities.
The sign in (5) depends only on these digits.
The product of the two hole indicators equals the same indicator, so the averaged sine is the imaginary part of the stated weighted product of the two conditional means.
Subtracting the second mean from the first adds only a real term because the weights \(W_{j-b}\) are real.
Cauchy–Schwarz for the normalized sum and the pointwise bound one on the second mean give (6).

The law of a child given its prefix weights it by its number of extensions.
A minimizing digit does at least as well in mean square as an independent draw from that law.
For two such draws the expected squared distance of their means is twice the conditional variance about the parent mean.
Squaring (6) thus gives the factors \(8\cdot2=16\) and \(32\) in the prediction estimate.
The increments are orthogonal in mean square by conditioning on each preceding prefix.
Their total squared norm in expectation is \(|J|/n-\|M_0\|_2^2\le1\).
The floor in \(K\) costs at most a factor four in \(K^{-2}\) relative to \(s/(c_0^2 n)\).
Since \(4(16+32g\eta^2)\le128(1+g\eta^2)\), this proves (C).

Successive recovery modulo \(m\) makes the integer error map injective for each fixed choice of predictions.
Jensen's inequality for the decreasing convex exponential gives (7) for small \(s\).
Above \(c_0^2 n\), the hypothesis gives \(g\log(64n)=o(n)\), so \(|T_s|e^{-s}\le1\) eventually.
Even the middle sum of (7) is at least one if the predictions are continued there, since following a possible minimizing digit at every step yields an extension with zero error.
The integral comparison gives \(\Theta(B)\le1+2(1+e^{-1})\sqrt B\).
The sine chord inequality at distance at most \(1/2\) gives the absolute cosine bound for every length.
Integrating the finite count against \(2e^{-2s}\) therefore costs at most \(2\Theta(B)^g\), including the mass at zero.
The exceptional contribution to \(F(m)\) is at most \((64n)^g(4n)^{-10d}\le1\).

Dividing by \(m^g\) and using \(g\eta^2=128(d\mu+d^2\log(4n)/n)\) gives (1) with an absolute constant, since \(3^{1/g}\le3\).
Exact equality implies every congruence.
At \(n=d^2\) the term inside the square root is \(\mu/d+(1+\log(4d^2))/d^2\), giving (A).
At the stated large dyadic moduli its base is \(o(d^{-1/2})\).
The earlier cutoff gives a dyadic divisor of order \(\sqrt d\) and hence the indicated \(O(d^{-1/2})\) comparison for positive shrinking measure.
For \(n\ge d^2\log(4d)\), monotonicity of \(\log(4n)/n\) gives \(d^2\log(4n)/n=O(1)\).
Taking \(m=64n\) proves the longer length estimate with its own return law.

### The integral matrix and the cyclotomic example

Odd determinant makes \(A^\top\) invertible modulo \(m\) and modulo two for the indicated powers of two.
The three digits are distinct modulo \(m\ge4\), and each nonzero cube vector has a nonzero image modulo two.
The nonzero images therefore supply distinct summands of the increment.
The remaining coefficients are nonnegative by (3).
Telescoping with partial products bounded in modulus by one gives the quadratic loss even when some cosines are negative.
The uniform cube has second moment matrix \(2I/3\), giving the coefficient \(\pi^2/(3m^2)\).
Discarding the indicator in the subtracted expectation weakens the lower bound, and removing zero costs exactly \(\rho_1\).
This verifies (D) for every fixed matrix independent of the words.

In the example \(P=X^d+1\), the degree \(d\ge2\) is a power of two and \(n=d^2\).
Repeated squaring gives \(P(X+1)\equiv X^d\bmod2\), so two positive-degree monic factors would both have even constant terms and their product could not have constant term two.
Each alternating sum from the inverse series uses at most \(d\) digits below \(j\) in the entry under consideration.
The paired offsets differ modulo \(d\), so their supports are disjoint, and the central entry uses only one sum.
In v1 (10), the tilted digit product of C419 has absolute factors \(\cos^2 x+\sinh^2(tu_i/2)\).
The quadratic term of the upper bound is \(\sum_i u_i^2 p(\{i\})/4\) for the current list, giving a factor \(1/2\) for the second moment.
Omitting \(j\) and then forcing its zero costs another \(1/2\), giving exactly \(p(\{i,j\})/(4p(\varnothing))\le1\) after conditioning on the return.
Thus each entry with its hole indicator costs at most \(2d\) in second moment.
Summing gives \(2dng=n^2\), so for \(m\ge32n\) the loss inside the parentheses in (D) for \(A=I\) is at most \(\pi^2/3072<0.01\).
Using \(1/2\le\rho_1\le1\) gives the displayed \(0.49\cdot3^g-1\) bound.
The example has zero measure and \(\alpha^d=-1\).

### The earlier bounds, strict records and the sufficient test

I reproduced the hash in R2876 from the v1 text before its assessment history using LF and one final newline.
The selected v1 decision includes the moment, packing, small-modulus and dyadic arguments.
For the packing bound, (11) gives weighted mean square at most \(1/4\) for the integral anti-invariant difference.
The integer norm separates distinct values by \(1/L\) in that norm.
Packing the half-mass ball of radius \(1/\sqrt2\) in dimension \(g\) costs at most \((1+\sqrt2 L)^g\), and the zero difference is a largest atom by Cauchy–Schwarz on each endpoint fiber.
For v1 (4), the two digit exposures give at least \(n/32\) nonzero readings at holes except on an exponentially small conditional event.
Sampling \(128g\) columns costs at most \(2^ge^{-2g}\) in rank failure per prime, and simultaneous full rank detects every nonzero element by passing to one of prime order.
The logarithmic count \(1024g\,2^\ell\) in a residue interval is absorbed by \(2^\ell n/(32m^2)\) at the v1 cutoff.
These estimates apply at \(m_0\) eventually because \(d^{1/3}=o(\sqrt{n/g})\) at \(n=d^2\).
They give \(F(m_0)\le1+o(1)\), while doubling gives \(F(m_0)\ge\rho_1\).
With \(L\le n\) and \(m_*\ge32n\), telescoping yields the claimed lower bound \(g\log8-\log2-o(1)\).

I accepted the total natural logarithm from Den09, arXiv v1, §1, pages 1–2, including the leading coefficient and all multiplicities.
The normalized height issue in the source record has no bearing on this formula.
In C933 v35, the coefficient bounds \(2\binom ji\) at multiplicative measure at most two give attainment at every bounded degree.
Failure of the unrestricted gap forces infinitely many strict decreases to zero.
Below \(\log2\) a minimizer has unit leading coefficient up to sign, a zero root is removable and the nonzero constant coefficient has modulus one.
Additivity rules out a proper factorization by the lower-degree minimum.
After sign normalization the irreducible minimizer meets Smy71's strict threshold \(e^\mu<\theta_0\) eventually and has no root zero or one.
I accepted the published theorem on page 169 at this scope from the recorded inspection of pages 169–175.
The constant-function qualification there concerns an unused endpoint.
Reciprocity and exclusion of both fixed points of inversion give even degree.
I used the local source records without re-auditing the external originals.

For \(K=\mathbb Q(\alpha)\) and \(L'=\mathbb Q(\alpha^k)\), extensions of each embedding of \(L'\) have equal modulus on \(\alpha\).
The relative norm \(\gamma\) is a unit with \(m(P)=[L':\mathbb Q(\gamma)]m(\gamma)\).
A proper subfield would supply a lower-degree positive competitor even in the equality case.
Thus the squares of the conjugates are distinct, and the minimal polynomial of \(\alpha^2\) retains the degree, reciprocity and all power degrees while doubling the measure.
The original \(P\) beats it at the same degree.

If \(F(m_*)\le2^gF(m_0)\), using \(F(m_*)-F(m_*/2)\le F(m_*)\) in (D) gives
\[
 \rho_1-\frac{\pi^2}{3m_*^2}\mathbb E_{\mathcal E}\|AV\|_F^2
 \le (2/3)^g F(m_0)+3^{-g}\rho_1=o(1)
\]
uniformly in \(A\).
This justifies taking the infimum.
The cyclotomic ratio for the identity is at most \(1/1024\), below the required asymptotic threshold.
Even deleting \(g\eta^2\) from (C) leaves \(B\) of order \(n\) at \(m_*\), hence a base of order \(n^{-1/2}\) in the counting bound.
The proposed bound needs \(2F(m_0)^{1/g}/m_*\), of order \(n^{-1}\).

For (9), the gaps of successive positive squares are at least three, giving \(\Theta(1)\le1+2e^{-1}/(1-e^{-3})<2\).
The minimizing predictions exist for every \(s>0\) without (B).
On the stated common good set within \(D\), Jensen with denominator one gives \(|T_s|\le e^{2s+\varepsilon g}\Theta(1)^g\) through \(G\).
Integration through \(G\) costs \(2G(e^\varepsilon\Theta(1))^g\), the tail costs \(m_*^g e^{-2G}=m_*^{-g}\), and the single exceptional set costs at most one after scaling.
For fixed admissible \(\varepsilon\) this total is \(o(2^g)\) since \(G=O(g\log g)\).
It is eventually at most \(2^{g-1}\le2^gF(m_0)\) on the proposed subsequence of each shrinking strict record sequence.
This verifies sufficiency with the stated quantifiers and supplies no derivation of (9) from minimality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question at large moduli](../../claims/Yin_C_G1001_v3.md#origin) | I checked how the stated question relates to the earlier open upper bound. |
| [Finding](#finding) | [C1001 v3](../../claims/Yin_C_G1001_v3.md#statement) | I checked the finite and asymptotic hypotheses, definitions, constants and quantifiers in (1), (A), (2) and (D). |
| [Finding](#finding) | [Fourier coefficients](../../claims/Yin_C_G1001_v3.md#parity) | I checked the coordinate scaling, parity filter, squared moduli, doubling and the comparison with v2. |
| [Finding](#finding) | [Digit averages](../../claims/Yin_C_G1001_v3.md#digits) | I checked the offset in (4), both filtrations, the union cost and return conditioning in (B). |
| [Finding](#finding) | [Signed detection](../../claims/Yin_C_G1001_v3.md#phase) | I checked the multiples, centered representatives, absence of wraparound and the sign in (5). |
| [Finding](#finding) | [Conditional means](../../claims/Yin_C_G1001_v3.md#means) | I checked the two extension laws, the conditional variance, injectivity and the constant in (C). |
| [Finding](#finding) | [Frequency count](../../claims/Yin_C_G1001_v3.md#count) | I checked (7) and (8), the exceptional mass, the earlier cutoff and both length regimes. |
| [Finding](#finding) | [Integral change of coordinates](../../claims/Yin_C_G1001_v3.md#cube) | I checked injectivity, odd images, the cube average and removal of the zero term in (D). |
| [Finding](#finding) | [Cyclotomic computation](../../claims/Yin_C_G1001_v3.md#example) | I checked irreducibility, the disjoint offsets, the conditional moment and the numerical lower bound. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G1001_v3.md#limits) | I checked preservation under squaring, loss of minimality, the dyadic scales and the necessary uniform lower bound. |
| [Finding](#finding) | [Prediction test](../../claims/Yin_C_G1001_v3.md#test) | I checked the common exceptional set, the integral, the exponential margin and the conditional status of (9). |
| [Finding](#finding) | [C1001 v1](../../claims/Yin_C_G1001_v1.md#statement) | I matched the word laws, exact equations and the domains of (1) through (4) and (6). |
| [Finding](#finding) | [Endpoint probability](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the support estimate for all lengths and the cross terms in (7). |
| [Finding](#finding) | [Integral coordinates](../../claims/Yin_C_G1001_v1.md#basis) | I checked the triangular basis and the paired and central coefficients in (8). |
| [Finding](#finding) | [First congruence](../../claims/Yin_C_G1001_v1.md#parity) | I checked (9) and the probability of parity agreement on each fiber. |
| [Finding](#finding) | [Deleted digit](../../claims/Yin_C_G1001_v1.md#moment) | I checked (10) with the actual hole indicator and the moment used for packing in (11). |
| [Finding](#finding) | [Integral differences](../../claims/Yin_C_G1001_v1.md#packing) | I checked the separation and zero atom used in the lower bound (3). |
| [Finding](#finding) | [Quotient series](../../claims/Yin_C_G1001_v1.md#holes) | I checked the formal extension, the first digit and the two exposures for (14). |
| [Finding](#finding) | [Small residues](../../claims/Yin_C_G1001_v1.md#frequencies) | I checked the rank and counting costs in (15) used at the earlier cutoff. |
| [Finding](#finding) | [Earlier congruence estimate](../../claims/Yin_C_G1001_v1.md#uniform) | I checked the finite cosine bound (16) and the small-modulus range of (4). |
| [Finding](#finding) | [Dyadic sum](../../claims/Yin_C_G1001_v1.md#lifts) | I checked telescoping and the lower bound at the two selected scales. |
| [Finding](#finding) | [Proposed upper bound](../../claims/Yin_C_G1001_v1.md#limits) | I matched the logarithmic target and its subsequence quantifier. |
| [Finding](#finding) | [Selected v1 decision](../../claims/Yin_C_G1001_v1.md#decision-ordered-correlations) | I checked the adoption of the earlier inputs and the scope left open. |
| [Finding](#finding) | [C1001 v2](../../claims/Yin_C_G1001_v2.md#statement) | I compared only the mixed modulus and the normalization of (1). |
| [Finding](#finding) | [Middle coordinate](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the two character lifts and their parity signs. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the cell count for the binary endpoints before the affine change. |
| [Finding](#finding) | [C419 v1](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | I checked the integer character product and single deletion terms at the zero endpoint. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the reduction over all integer competitors, including equality in the norm descent. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the degrees and total logarithmic multiplicities of the relative norm. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded formula from arXiv v1, section 1, pages 1–2. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and exact reciprocity recorded for printed page 169. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope and the unused endpoint qualification. |
| [Finding](#finding) | [R2876](Yin_R_G2876_v1.md#finding) | I checked the prior v1 input, relationship and coverage of the return estimates used here. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I compared the prior check of the two lifts at the middle coordinate. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the prior check of the strict-record reduction. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I compared the self-reviewed norm multiplicities with the direct embedding calculation. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and normalization solely for context. |
