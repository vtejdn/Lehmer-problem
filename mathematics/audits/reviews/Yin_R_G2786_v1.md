---
author: Yin
---

# Independent review of simultaneous counts and maximal atoms

<a id="finding"></a>
## Fixed numbers of additions and the critical length

At 2026-12-29T23:30 UTC I found the full statement and proof of [C987 v17](../../claims/Yin_C_G0987_v17.md#statement) valid at SHA-256 `0013DAD6F3A91E055429ACB3ECB2E80F6F991E117DDAF64F8ED136D3F0CABB10`.
I worked as an isolated Codex reviewer for Sheng Yin and took no part in developing or repairing the argument.
I formed and reported my initial findings from the fixed candidate before consulting dependency texts, decisions or prior findings.
I received no development discussion or author defense.
This review covers an intermediate Claim and makes no Task completion judgment.

### A single number of copies for all directions

Under (3), summing squares of the multiplicities of the translates and removing the diagonal gives mean off-diagonal overlap at least
\[
        \frac{|S|}{t}\left(\frac{t+1}{\sqrt t}-1\right)
                   \ge \frac{|S|}{2\sqrt t}.
\]
The two orientations have the same overlap, so a positive difference \(m\le t\) works even for a zero column.
If \(T=S\cap(S-mv_j)\), the weighted component contributes \((1_T(x)+1_T(x-mv_j))/(2|S|)\) at \(x\).
This is supported in \(S\) and never exceeds the uniform mass there.

For \(L=t!\) and \(h=L/m\) the event in a group has probability \((|T|/|S|)^h2^{1-h}\ge(4\sqrt t)^{-L}\).
It treats the two common bit values symmetrically and imposes no condition on their base points or the unused copies.
Conditioning on the group indicators preserves independence across groups.
The successful bits thus have common step \(Lv_j\) and are independent of the residual sum under this conditioning.
The representations can change with \(j\) because the unconditional law of the sum of the copies is fixed.

For independent finite summands the entropy increment equals the mutual information of the new summand with the observed sum, by translation invariance of conditional entropy.
Adding independent noise cannot increase this information by the chain rule.
For \(b+1\) independent fair bits with the same step the last increment is consequently at most the average, bounded by \(\log(b+2)/(b+1)\) from the support.
Revealing the indicators can only increase the available information, and their independence from the new bit gives the expectation of this bound.
With \(g\) groups and \(p=(4\sqrt t)^{-L}\), the success count has mean at least \(gp\) and variance at most \(g\).
The probability of fewer than \(gp/2\) successes is at most \(4/(gp^2)\).
Since \(\log(b+2)/(b+1)\) is bounded and tends to zero as \(b\to\infty\), one \(D_0=gL\) depending only on \(t,\eta\) suffices in (4).

### Uniformity of the exceptional set

The ordered return expansion converges absolutely by the exponential majorant and retains nonnegative weights after character integration.
For a fixed label set \(F\), the difference of two fair bits has Fourier factor \((1+\cos(2\pi v_j^{\mathsf T}x))/2\).
Poisson averaging at mean \(2\mu|F|\) gives mean collision probability \(e^{-\mu|F|}Z_F\le e^{-\mu|F|}Z\).
Conditioning on length \(\lfloor2\mu|F|\rfloor\) loses \(O(\log(2+a))\) in the logarithm by factorial comparison, including the empty list when the Poisson mean is below one.
For each \(F\) some list thus achieves the bound with a uniform error, allowing repetitions.
The integer dilation is injective, and Jensen's inequality for the mass at a sampled point gives the Shannon lower bound.
Adding independent bits to \(V\) costs at most \(2\eta a\) in total by (4), proving (5).

Keeping just the individually balanced terms gives the product lower bound on \(Z\), also for coincident or zero columns.
For \(\mu\ge1\) Jensen's inequality gives a positive absolute lower bound on \(\log Z/a\), contradicting the pressure hypothesis eventually.
Hence \(\mu<1\) eventually.

Removing absent labels preserves the count and can only shrink the sumset.
Adjoining a label outside \(F(S)\) multiplies the cardinality by more than \(\sqrt t\), since the coefficient set in \(t\Sigma(B)\) is exactly \(\{0,\ldots,t\}\) at each marked label.
Zero padding gives \(D_0S\subseteq q\Sigma(A)\) for every \(q\ge tD_0\).
In the small sumset case at most \(4a/\log t\) marks suffice.
With \(\eta=\epsilon/8\), taking \(4/\log t<\epsilon/8\) leaves room for the uniform \(o(a)\) in (5) within the allowance \(\epsilon a/2\) for \(G_B\).

Differentiating the tilted integral once per distinct mark costs at most \((\mu e^u)^{|B|}\), including marks in the tilted set.
The product of marked counts dominates the indicator of their presence.
Centering the tilt costs at most \((e^u-1-u)a\), giving the stated probability bound for fixed \(B\).
After choosing \(u\), increase \(t\) so that \(x(1+u-\log x)<u\epsilon/16\) on \(0<x\le4/\log t\).
The \(O(1+a)\) possible sizes including zero then cost in total at most \(e^{u\epsilon a/8}\) after summing the marked factors.
The length tail with \(u=\log 2\) and no marks is at most \(e^{-(2\log 2-1)a}\).
Only \(B\) indexes the bad count events, so the same positive exponential rate after a small decrease works simultaneously for every \(A,q\) in (1).
The choices of \(D_0,q_0\) follow the final choice of \(t\) and are independent of the input sequence.

For the adaptive case of v15, one occurrence per distinct label allowing a pair gives a translate of the image of the binary sumset under the nonsingular matrix difference.
Changing signs only changes the translate.
Taking \(q\) sums therefore bounds each pair count by \(C+\epsilon a\) simultaneously.
The antipodal coupling separates the draws even for atoms of mass one half, and independent draws restricted to distinct pairs give the second estimate via \(\sum_{u\in S_i}\pi_u^2\le mp_i\).
The two averages give \(2\bar p-1\le x\) and \(\bar p(\bar p-m)\le x\), followed by the geometric mean bound for every \(k>0\).
At \(x\le\kappa^2/4\) the mean is at most \((1-\kappa)/2\).
Above that cutoff \(x-\log(1+x)\) has a fixed positive lower bound, and \(k\ge\sigma a\) allows the loss \(\epsilon a/k\) to be absorbed as in v15.
This explains why the two fixed margins suffice to choose a constant number of additions in its (3).

### Atom probabilities and the rate

For each coordinate the sum of the positive differences of two successive translates of \(p_i\) is \(\delta_i\), since their total masses agree.
Summing the pointwise maximum bound therefore costs at most \(1+q\delta_i\).
Every element of \(D(q\Sigma(A))\) can be realized using a single designated occurrence per label.
Each fixed translation is injective on the original fiber, and distinct shifts give disjoint images with the enlarged product weights dominating the original ones.
Injectivity of \(D\) gives the full factor \(|q\Sigma(A)|\), and \(N_A\ge |J|\) proves (2), including empty \(J\).
All laws and choices are conditional on the word, with independence of the summands for that word.
An interval loses at most one endpoint for either sign, and a zero step loses none.
Convexity gives the mixture bound.
At \(q=q_0\) the log loss is at most \(q_0\sum_i\delta_i=o(a)\) under the stated condition, which follows from uniform divergence of the lengths since \(|J|\le2a\).
For a nonzero step even a large support need not have low translation cost, as a law with an atom of mass \(3/4\) has cost at least \(1/2\).

For the shrinking records, the fixed-polynomial length supremum gives \(\log Z\le n p_P(\mu)=o(a)\) before any choice of a growing length along the sequence.
In v5 (2) at \(b=1\) one may take the auxiliary law uniform on \(0,1\) with \(H_*=0\), \(B_*=1\), since \(f^0=1\).
This imposes no restriction on the growing \(Q\) in v17.
The even coefficient uses nonnegativity off the ellipsoid and the finite Gram bound with \(|\operatorname{disc}P|\ge1\).
At \(k\sim a\) its logarithmic rate vanishes, and dividing by \(Z\) leaves \(\mathbb P_\mu(K=k)=\exp(o(a))\).
Thus for each fixed tolerance the exceptional probability still tends to zero conditionally.

Dropping the common injective \(D\) preserves the output multiplicities for each word.
The outputs are algebraic integers with the stated embedding radii.
Half-open real intervals of width one and complex squares of side \(1/\sqrt2\) separate them because a nonzero difference has absolute norm at least one.
Counting each complex place twice gives the log bound \((n-1)\mu+O(d\log(2kQ))\).
Here \(k\le2n\) eventually and both logarithmic errors are \(o(a)\).
The support bound gives one atom of mass at least \(e^{-a-o(a)}\), while (2) at arbitrarily small fixed tolerances gives the other side of the conditional limit uniformly in \(D\).
The argument leaves open a prescribed target and laws on powers lacking the translation estimate.

### Sources and limits

I found the recorded sources adequate and the required input results adopted as proved.
I matched the mathematical texts before assessment to the digests and relevant independent bindings in [R2748](Yin_R_G2748_v1.md#finding), [R2753](Yin_R_G2753_v1.md#finding), [R2766](Yin_R_G2766_v1.md#finding) and [R2784](Yin_R_G2784_v1.md#finding).
I checked the grid and entropy arguments directly and confirmed the self-reviewed scope of [C281](Yin_R_G0535_v1.md#current-effective-height-one-finding) and [C282](Yin_R_G0535_v1.md#current-thinning-poisson-finding).
I also matched the relevant record, pressure and volume inputs to [R1890](Yin_R_G1890_v1.md#finding), [R2152](Yin_R_G2152_v1.md#finding), [R2153](Yin_R_G2153_v1.md#finding) and [R2720](Yin_R_G2720_v1.md#finding).
I used those results at the indicated interfaces without repeating their full proofs.
I consulted the recorded inspections of Smyth's threshold and Voutier's optional length example as record background without reopening the original literature or auditing its proofs.
I did not assess the strategy, development history, Task authority or unrelated conclusions of the inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0987_v17.md#origin) | Earlier growth requirement, replacement of bounded representations and distinction between support size and translation cost. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0987_v17.md#statement) | Every indicated sequence and fixed tolerance, simultaneous sets and integers, adaptive consequences, all wordwise choices in (2), intervals, mixtures and total cost. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0987_v17.md#overlap) | Every integer \(t\ge16\), finite nonempty set and eligible label, ordered pairs, component mass and zero directions. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0987_v17.md#entropy) | Conditional independence, common factorial step, revealing indicators and uniform \(D_0(t,\eta)\) for every positive tolerance. |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0987_v17.md#test) | Empty and repeated lists, dilation, Shannon lower bound and all inequalities of (5). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0987_v17.md#selection) | Absent labels, greedy growth, pressure, order of constants, marked union, length tail and adaptive transfer. |
| [Finding](#finding) | [Atoms](../../claims/Yin_C_G0987_v17.md#atoms) | Total variation envelope, simultaneous translations, arbitrary subsets of occurrences, signs and asymptotic loss. |
| [Finding](#finding) | [Rate](../../claims/Yin_C_G0987_v17.md#sharpness) | All shrinking records in range, every even \(k\sim a\), growing \(Q\) with \(d\log Q=o(a)\), uniformity in \(D\) and prescribed-target limitation. |
| [Finding](#finding) | [Earlier count](../../claims/Yin_C_G0987_v15.md#statement) | Pressure and word conventions, former growth hypothesis, adaptive case of (2) and (3) and both margins. |
| [Finding](#finding) | [Binary test](../../claims/Yin_C_G0987_v15.md#binary) | Uniform Poisson comparison and conditioning in (4). |
| [Finding](#finding) | [Earlier representations](../../claims/Yin_C_G0987_v15.md#small) | Bounded coefficients and former use of the growth ratio for comparison. |
| [Finding](#finding) | [Marked estimate](../../claims/Yin_C_G0987_v15.md#marked) | Equation (7) for arbitrary fixed sets, intersecting marks and length tail. |
| [Finding](#finding) | [Pair averaging](../../claims/Yin_C_G0987_v15.md#pairs) | Adaptive branch of (8), both pair laws, mean inequalities and strict gain. |
| [Finding](#finding) | [Ordered expansion](../../claims/Yin_C_G0987_v1.md#statement) | Positive series (1), normalization, repetitions and empty list. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0987_v1.md#counts) | One return, exponential tilt and factorial derivatives at positive fields. |
| [Finding](#finding) | [Record specialization](../../claims/Yin_C_G0987_v1.md#records) | Power columns, critical pressure, length hypothesis and ellipsoid. |
| [Finding](#finding) | [Antipodal construction](../../claims/Yin_C_G0987_v3.md#basis) | Distinct pair with identical marginals, including the half-mass endpoint. |
| [Finding](#finding) | [Exact lengths](../../claims/Yin_C_G0987_v5.md#statement) | Auxiliary law in (1), \(b=1\) in (2), every even length with ratio tending to one. |
| [Finding](#finding) | [Coefficient upper bound](../../claims/Yin_C_G0987_v5.md#basis) | Scalar coefficient and pressure normalization. |
| [Finding](#finding) | [Coefficient lower bound](../../claims/Yin_C_G0987_v5.md#even) | Even powers, volume and logarithmic errors at index one. |
| [Finding](#finding) | [Entropy conventions](../../claims/Yin_C_G0282_v1.md#argument) | Natural logarithms and finite laws. |
| [Finding](#finding) | [Independent sums](../../claims/Yin_C_G0282_v1.md#entropy-set-function-thinning) | Conditional translation and data processing for independent noise. |
| [Finding](#finding) | [Grid hypotheses](../../claims/Yin_C_G0281_v1.md#argument) | Nonzero algebraic integer and minimal polynomial. |
| [Finding](#finding) | [Norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Cell separation and real and complex counts at the enlarged radii. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Record convention and eventual monic irreducible units. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v136.md#statement) | First assertion of (1), total measure and finite-length supremum. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of fixed-input length limits. |
| [Finding](#finding) | [Volume convention](../../claims/Yin_C_G0986_v2.md#statement) | Log volume and Gram determinant. |
| [Finding](#finding) | [Finite volume](../../claims/Yin_C_G0986_v2.md#growth) | Upper estimate in (1) at lengths at least the degree. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the record background. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Total logarithmic measure in the optional length example only. |
