---
author: Yin
---

# Exterior recovery and the entropy cost of stationary corrections

## Finding

At 2026-12-27T05:46 UTC I found no mathematical gap in the full argument of [C319 v2](../../claims/Yin_C_G0319_v2.md#statement).
Recovery holds for every fixed finite nonempty interval and every positive multiplicity.
The rate assertion assumes finite mutual information between the past and future of the corrected process at each input.
I identify one attribution follow-up below.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, original objective, allocation and startup facts.
I checked the entire working file `mathematics/claims/Yin_C_G0319_v2.md`, lines 1–289, 16,525 bytes, SHA-256 `45AD51AADDA86ADA3CC7450297C2764D820A2C0025BBEACD249DB20CC5F6005B`.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting their selected decisions, source evidence and prior findings and bindings.
I used no development dialogue, author defense or concurrent review of this candidate.
The Task references and the two earlier obstructions in the introduction give context only.

### Finite observations and the two endpoints

Each \(V_{i,j}\), including \(U_j=V_{0,j}\), is a finite linear combination of coordinates of \(Y\) with coefficients independent of \(j\).
These processes are jointly stationary and integrable, even when the polynomial coefficients in \(Q_i\) are complex.
The integer observations have only countably many atoms, so the exceptional atoms in each averaging operation have total probability zero.
For bounded \(T\), the difference \(\Pi_G T-\Pi_F T\) has mean zero on every positive atom of \(U_F\).
Its inner product with \(\Pi_F T\) vanishes by summing against the conjugate of that constant on each atom.
This proves the squared norm identity used for (6).

For each truncation the centered intervals exhaust the supremum of the squared norms by inclusion and monotonicity.
A deficit below \(\epsilon^2/4\) bounds the difference in \(L^2\), hence in \(L^1\), by \(\epsilon/2\) for every larger nested pair.
The two contractions together contribute at most twice the \(L^1\) truncation error, hence at most \(\epsilon/2\).
Translation of the full joint law and the finite maximum over \(i\) give one radius for (6).
This argument needs no representation of \(Y\) as a function of \(U\).

The two averaging operators at fixed \(m\) are the same at every index, so their difference preserves \(V_{i,j+1}-bV_{i,j}=V_{i-1,j}\) from \((X-b)Q_i=Q_{i-1}\).
For \(j\le\ell\) the forward propagation uses indices \(k,\ldots,j-1\), ending at most at \(\ell-1\).
For \(j\ge r+1\) the backward step is \(D_{i,t}=b^{-1}(D_{i,t+1}-D_{i-1,t})\), with the superscript \(m\) suppressed.
It uses only \(j,\ldots,k-1\) on the right.
In both directions each accumulated error has a coefficient of modulus one since \(|b|=1\).
For each fixed error tolerance one first chooses the radius and then the distant index \(k\) with its whole neighborhood outside \(J\).
For large \(m\) that neighborhood lies in \(F_m\).
Both observations include every exterior digit in the finite sum for all sufficiently large \(m\), so the terms \(D_{0,t}^{(m)}\) there vanish.
For higher orders the finite sum tends to zero by induction.
Taking the upper limit in \(m\) before decreasing the tolerance proves (7) at both required endpoints, including \(j=\ell\) although \(U_\ell\) itself is missing.

### The repeated root and the exterior limit

In shifting the sum by one index, \(X B_i^{(m)}\) includes an extra \(X^L D_{i,\ell}^{(m)}\) and omits \(D_{i,r+1}^{(m)}\).
Removing the first term and adding the second gives the signs in (8), also for \(L=1\).
On \(J\) the full observation returns \(U_j\), so \(T(B_0^{(m)})\) is precisely the true Taylor vector minus its estimate.
The multiple of \((X-b)^s\) contributes zero through derivative order \(s-1\).
Each remaining vector is a fixed linear combination of the two endpoint errors at each order, which proves (9) in \(L^1\) for fixed \(J,s\).

Monicity and irreducibility make \(P\) the minimal polynomial of \(b\), and characteristic zero makes that root simple in \(P\).
For a nonzero integral difference \(P^t H\) with the largest possible \(t\), monic division gives integral \(H\) and minimality gives \(H(b)\ne0\).
Its order at \(b\) is exactly \(t\).
The zero difference belongs to every required ideal.
Consequently the Taylor vector separates the integral residues modulo \(P^s\), even when the block has degree below \(s\).
The polynomial of conditional means can have nonintegral coefficients.

For a finite set of residues carrying mass at least \(1-\eta\) and having at least two elements, let \(\delta>0\) be its minimum vector separation.
For the nearest vector rule the error probability is at most \(\eta+2\mathbb E\|\widehat T_m-T(B_J(U))\|/\delta\).
A singleton costs only its omitted mass.
This avoids any separation assumption on the full countable image.
The successive thresholds can be chosen strictly increasing with the required error bound valid for the entire subsequent tail of each rule.
Using each rule up to the next threshold gives convergence in probability for all lengths.
Along the subsequence of thresholds the error bounds are summable, so the union bound gives eventual equality to the true residue almost surely.
For each possible value, the event that the threshold estimates eventually take that value is exterior measurable.
Taking the eventual value along this subsequence with a fixed default elsewhere gives the required version.

### Countable entropy and both cuts

The finite filter \(P^s(S)\) gives \(\mathbb E|U_0|<\infty\).
In (2) we also have \(\mathbb E|W_0|\le\mu/2\), so \(C_0=U_0-(A(S)W)_0\) is integrable.
For the exponential comparison law \(q_k\), the cross entropy is \(\mathbb E|D|+\log\sum_k e^{-|k|}\) for an integer digit \(D\).
Summing \(p_k\log(q_k/p_k)\le q_k-p_k\) first over finite sets bounds every partial entropy by this quantity plus one.
Passing to the support then gives the stated finite bound since its total \(q\)-mass is at most one.
The chain rule and concavity apply by summing nonnegative entropy terms, so every finite block and its residue have finite entropy.

For a finite coarsening \(R'\) with at most \(M\) values, applying the same coarsening to the estimate can only reduce the error probability.
Given the observed exterior digits and the error indicator, success determines \(R'\) and failure costs at most \(\log M\).
The indicator costs at most its binary entropy, so the resulting conditional entropy tends to zero at each fixed \(M\).
Data processing therefore gives the lower bound \(H(R')\) for the exterior information about \(R\).
On exhausting the support the retained entropy tends to \(H(R)\) and the merged mass contributes a term tending to zero.
Every finite exterior set lies in some \(F_m\), and each observation gives at most \(H(R)\).
This proves the equality in (1) without an error estimate for an infinite alphabet.

The residue is a function of the inner digits.
For a finite pair of exterior sets, adjoining the left set to the inner block in the second information term adds exactly the nonnegative information between the two exterior sets.
The resulting terms cross the cuts before \(\ell\) and after \(r\), respectively.
Stationarity bounds each by \(K\) before the supremum is taken.
All subtractions concern finite entropies even for \(K=\infty\).

### Filtering and the collision cost

The divisibility condition excludes \(A=0\).
For \(i\in[0,n-1]\) the coefficient \(A_kW_i\) occurs at \(i-k\in[-a,n-1]\) and contributes the power \(X^{n-1-i+k}\).
This gives exactly \(A B_I(W)\) in (10), including both boundary digits.
The remaining term uses a finite set of exterior \(W\) digits independent of \(W_I\).
Conditioning on that term preserves the inner law and translates its residue, giving the first inequality of (11).
Take \(t\) maximal with \(P^t\mid A\).
Then \(t<s\) and \(A_0=A/P^t\) is coprime to \(P\) over \(\mathbb Q\).
Equality of the multiplied residues therefore forces divisibility of the original difference by \(P^{s-t}\), with integral quotient by monic division.
Reduction modulo \(P\) is consequently determined even for \(t=s-1\).
This also covers constant nonzero filters.

Reversal preserves the law of the independent input block.
The two Poisson series of mean \(\mu/4\) give the one-site exponent \((\mu/2)(\cos(2\pi u)-1)\).
Two independent copies double that exponent in the squared modulus.
Integrating the difference character on the probability torus selects equality of the full integer remainder columns, with absolute summability since the pair probabilities sum to one.
Thus (9) of C933 v148 gives precisely \(e^{-n\mu}Z_n(\mu)\) for the residue collision.
The extra end records there concern a different joint collision probability bounded above by this one.
The calculation here works for all \(n\ge1\), including \(n=1\), independently of the length restriction for separation in v148.
For a residue with probabilities \(p_z\), convexity of \(-\log\) with weights \(p_z\) on their support bounds its entropy below by \(-\log\sum_z p_z^2\).

The filtered residue is the difference of the residues of \(U\) and \(C\).
Its entropy is bounded above by their joint entropy and hence by the sum of their entropies.
Combining this with (11), the collision bound, (1) and \(H(R_J(C))\le H(C_J)\) gives both inequalities in (3).
The correction can depend on all digits and additional randomness.

### Stationarity, coding and the two limits

The coding hypothesis used for (3) is the jointly stationary realization of \(Y,W,C\) in (2) with the prescribed independent input law and a single fixed polynomial filter.
There is no requirement of a finite coding window, a causal rule or independence of \(C\) and \(W\).
The recovery conclusion concerns the residue of \(U\) alone.
Stationarity supplies the two shifted cuts and the entropy identity \(H(C_J)=H_{n+a}\).
Finiteness of \(K\) is a separate hypothesis for the rate bound.

For \(N=qk+r\) with \(0\le r<k\), stationarity and subadditivity give \(H_N\le qH_k+rH_1\).
The upper limit of \(H_N/N\) is at most each \(H_k/k\), and the lower limit is at least their infimum.
Using \(\log Z_n(\mu)\le n p_P(\mu)\) in (3), the factor \(n/(n+a)\) tends to one and \(2K/(n+a)\) tends to zero at each fixed input with finite \(K\).
This proves (4).
Only after this limit does C933 v136 (1) give \(h(C)\ge(1-o(1))\mu\) along the stated shrinking sequences.
No uniform control of the exterior length, filter, multiplicity, first moment or finite \(K\) enters.
When \(K=\infty\) the upper bound in (1) gives no rate estimate.
The argument supplies no construction of the joint law and no decision on the unrestricted Lehmer problem.

### Input evidence and attribution

I checked the [pressure decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) and the [collision argument selected in v148](../../claims/Yin_C_G0933_v148.md#decision-local-pressure) against their respective findings and bindings.
The first 27,200 bytes of v136 match the digest in R2152 and R2153, and the first 11,582 bytes of v148 match the digest in R2246 and R2247.
Only whitespace separates each checked prefix from its assessment history.
I rechecked the collision identity directly.
For the small-measure consequence I rely on the reviewed pressure theorem at its unchanged scope.
I checked the statement, proof assembly and final order of limits in v136 without repeating the separate audits of its internal estimates.
The ascending coefficient columns, Haar probability and total natural logarithm agree.
In v90 the normalized integral is \(e^{-nt}Z_n(t)\).
Two words of zero residue concatenate to one of zero residue, so the negative logarithm of this normalized integral is subadditive.
The limit per site equals the infimum of the per-site values \(t-n^{-1}\log Z_n(t)\), which identifies the pressure with the supremum in the candidate.
The exterior multiplicity restriction of the separate asymptotic result in v90 plays no role here.

The local source records support the conventions used here.
Smy08, Section 1, counts roots with multiplicity and uses the total logarithm before any division by degree.
DGB16 records the subadditive limit argument, which the candidate gives directly for block entropies.
Tao11, preliminary Theorem 1.7.15, applies to the positive and negative parts of the real and imaginary components of each bounded character on the product of the digit law and probability Haar measure.
I used these records without reopening originals or reviewing external proofs.

I recognize the error-indicator estimate as a weak finite-alphabet form of Fano's inequality.
I found no checked attribution for this estimate in the permitted inputs.
The coordinating agent should verify a matching source for attribution.
The candidate's chain-rule calculation establishes the estimate in full.
This review covers the fixed intermediate argument and its stated interfaces only.
It makes no Claim or Task decision and provides no formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C319 v2 statement](../../claims/Yin_C_G0319_v2.md#statement) | I checked the stationary lift, repeated factor, coding assumptions, all parts of (1)–(4) and the shrinking-sequence conclusion. |
| [Finding](#finding) | [C319 v2 averages](../../claims/Yin_C_G0319_v2.md#averages) | I checked the complex recursion, truncation, projection identity and common radius in (6). |
| [Finding](#finding) | [C319 v2 endpoints](../../claims/Yin_C_G0319_v2.md#ends) | I checked both directions of propagation and induction at fixed indices before the tolerance limit. |
| [Finding](#finding) | [C319 v2 residue](../../claims/Yin_C_G0319_v2.md#residue) | I checked (8)–(9), integral divisibility through order \(s\), finite decoding and the almost sure exterior version. |
| [Finding](#finding) | [C319 v2 information](../../claims/Yin_C_G0319_v2.md#information) | I checked countable entropy, finite coarsening, the exterior supremum and both stationary cuts. |
| [Finding](#finding) | [C319 v2 correction](../../claims/Yin_C_G0319_v2.md#correction) | I checked filter orientation, boundary independence, partial cancellation, the collision probability and the entropy cost for dependent corrections. |
| [Finding](#finding) | [C319 v2 limits](../../claims/Yin_C_G0319_v2.md#limits) | I checked subadditivity, the block length shift, the finite information cost and the order of the two limits. |
| [Finding](#finding) | [C319 v2 origin](../../claims/Yin_C_G0319_v2.md#origin) | I distinguished the two comparisons from the inputs used in the proof. |
| [Finding](#finding) | [C316 v1](../../claims/Yin_C_G0316_v1.md#statement) | I checked only the comparison with deterministic decaying sequences. |
| [Finding](#finding) | [C319 v1](../../claims/Yin_C_G0319_v1.md#statement) | I checked only the comparison with the tightness obstruction for independent signs. |
| [Finding](#finding) | [C933 v136 statement](../../claims/Yin_C_G0933_v136.md#statement) | I matched the pressure definition and the first assertion of (1) for arbitrary shrinking monic inputs. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | I checked the fixed-input lengths and absence of a uniform degree restriction in the final estimate. |
| [Finding](#finding) | [C933 v148 statement](../../claims/Yin_C_G0933_v148.md#statement) | I matched the original character and separated the geometric length hypothesis from the probability identity. |
| [Finding](#finding) | [C933 v148 residues](../../claims/Yin_C_G0933_v148.md#separation) | I checked the definition of the residue modulo the original polynomial and the extra end record. |
| [Finding](#finding) | [C933 v148 averaging](../../claims/Yin_C_G0933_v148.md#averaging) | I rederived (9) for the unconditioned residue law and the reversed block at every positive length. |
| [Finding](#finding) | [C933 v90](../../claims/Yin_C_G0933_v90.md#elementary) | I checked the Poisson intensity and the conversion from the normalized integral to the length supremum. |
| [Finding](#finding) | [C933 v111](../../claims/Yin_C_G0933_v111.md#collision) | I checked orthogonality for two independent coefficient columns with the Poisson law used in v148. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total logarithmic measure convention in Section 1 of arXiv v2 for the monic input. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | I checked the subadditive limit convention only, with the Shannon entropy argument supplied locally. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I checked the scope of preliminary Theorem 1.7.15 on the two probability factors. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | I matched the v136 input and independent coverage of the normalized pressure and limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | I matched the v136 input and independent coverage of unrestricted exterior multiplicities and the final quantifiers. |
| [Finding](#finding) | [R2246](Yin_R_G2246_v1.md#finding) | I matched the v148 input and independent coverage of the one-site exponent and collision direction. |
| [Finding](#finding) | [R2247](Yin_R_G2247_v1.md#finding) | I matched the v148 input and independent coverage of the joint and marginal collision probabilities. |
