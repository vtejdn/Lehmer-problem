---
author: Yin
---

# Independent review of negative determinant moments and real displacement volumes in C933 v201

## Finding

At 2026-12-28T11:46 UTC I found no mathematical gap in [C933 v201](../../claims/Yin_C_G0933_v201.md#statement), including (1)–(5), both divergence endpoints and the application.
For every \(a>0\) the negative determinant moment is finite exactly when \(c>2a\).
For \(c>0\) the unweighted real integral is finite exactly when \(c>1\).
The bound is uniform in the expanding map and the observing functional under the spanning hypothesis, with the displayed dependence on dimension.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in isolation and took no part in developing or repairing the argument.
I received the assigned candidate, review scope and startup facts and checked the complete pre-assessment file of 9,819 bytes with SHA-256 B28012B3F00A9A9E974885D905D46A0796FE44B016766C99870DF1EC4B54877A.
I formed and reported my first findings from the candidate and the mathematics in v199 before consulting its decision, the earlier review or the source record.
I received no proof discussion, draft or author defense.
This review concerns the intermediate Claim and makes no assessment selection or Task completion decision.

### Coordinates and comparison of costs

For each fixed input, Jordan form bounds \(\|A^j\|\) by a constant times \(\rho^j\) for any \(\rho\) strictly between the spectral radius of \(A\) and one.
This gives local uniform convergence, and the common kernel is zero by spanning.
Thus \(Q^2\) is a positive definite quadratic form and the other two norms follow by the triangle inequality for the supremum and sum.
In \(Q\)-orthonormal coordinates shifting the sum by one index removes \(k vv^*\) from the identity.
Since \(\det(A^*A)=1-k\), the rank-one determinant formula gives \(|v|=1\).
Consequently \(a_j\le Q_j\le Q_0\), including directions where consecutive norms agree.

For \(Q_j\ge1\) the squared ratio \(a_j^2/Q_j^2\) is at most \(a_j\) when \(a_j\le1\) and at most one otherwise.
The convex chord of the logarithmic loss has slope \(\mu\), and the first subsequent norm below one is positive for nonzero input by invertibility.
Telescoping therefore gives (2) for every starting index, with the case \(Q_j<1\) immediate.
Writing \(s_j=F_j-F_{j+1}\), we have \(\mu a_j\le s_j e^{F_j}\) even at saturation by (2).
The chord bound on \(1-e^{-s_j}\) gives \(s_j e^{F_j}\le\mu(e^{F_j}-e^{F_{j+1}})/(1-e^{-\mu})\).
Since \(F_j\to0\), summation proves (3), and concavity on \([0,1]\) gives its small-\(\mu\) constant.

### Negative moments

The full sum of the outer products is \(I/k\), so the sampled sum converges and the deterministic tails in \(X_n\) vanish.
For \(c>2a\), \(0<\delta<1\) and invertibility makes \(H\) and \(X_n\) positive definite for every finite realization.
The difference between consecutive deterministic tails is \(\delta k b_n b_n^*\).
Inverting the lower bound on \(H\) reverses the order, and the factors \(A^n\) cancel in the quadratic form at \(b_n\).
The inverse of \(A^*A\) has eigenvalue \(e^{2\mu}\) on \(v\), giving the asserted \(L\) without a normality assumption.

Conditioning on the first \(n\) indicators leaves \(B_n\) independent, so dividing the two rank-one determinant comparisons by \((\det H)^{-a}\) gives (5).
For \(d=\delta k\) the derivative ratio in the proof is increasing because \((1+x)/(1+dx)\) has positive derivative.
Its average with positive weights over \([0,z]\) therefore increases with \(z\), making \(L\) the strongest constraint on \(q\).
At \(L\) one has \(1+dL=e^{2\mu}\) and \((1+L)^{-a}\le\delta^a e^{-2a\mu}\).
Concavity gives \(q\delta^a\le1-e^{-(c-2a)\mu}\), exactly the required remaining bound.
The inequality at zero is equality.
Iteration and Fatou's lemma for the nonnegative extended inverse powers yield \(\delta^{-ar}=(1-2a/c)^{-r}\), including control of a possible singular limit.

On the event that the first success is at \(n\), the entire sampled form is bounded by the unsampled tail starting at \(n\).
That tail has determinant \(k^{-r}e^{-2\mu n}\).
The disjoint events therefore contribute at least \(q k^{ar}\sum_{n\ge0}e^{(2a-c)\mu n}\), which diverges also at equality.

### The integral

For \(0\le x\le1\), \(1-e^{-x^2}\le x^2\le x\), and above one the bound by one suffices.
Combined with the chord at \(\min(1,x)\), this gives the comparison with the Bernoulli average in the stated direction.
Independence gives the finite products and bounded convergence passes to the limit at each \(u\).
The integrands are measurable limits of continuous functions of \(u\) with measurable coefficients.
Tonelli applies by nonnegativity, and (4) at \(a=1/2\) rules out singular matrices almost surely for \(c>1\).
The Lebesgue density in orthonormal coordinates cancels between the Gaussian integral and \(V_Q\), leaving the factor \(\Gamma(1+r/2)\).

For \(0\le\gamma<c-1\), (2) absorbs the moment into the exponential at \(c-\gamma>1\).
The tail factor follows from \(Q^\gamma\ge R^\gamma\) on \(Q>R\) for \(R\ge1\), and \(M\le Q\) gives both the smaller tail set and \(V_M\ge V_Q\).
For divergence the sets \(A^{-n}D=A^{-n}B\setminus A^{1-n}B\) are disjoint differences of nested sets even when some directions have zero loss in one step.
The integral on \(D\) is strictly positive by its positive volume and finiteness of \(F\).
The Jacobian \(e^{n\mu}\) offsets the extra cost \(e^{-cn\mu}\) for \(0<c\le1\).

### Application and source scope

The transpose of multiplication by \(X\) has characteristic polynomial \(P\), so \(\log|\det U|=\sum_{|\alpha|>1}\log|\alpha|=m(P)\) with multiplicities and conjugate pairs counted in the real dimension.
Reading its first coordinate for \(d\) successive steps starting at \(U^{-d}u\) gives all coordinates of that state.
The readings are precisely \(hA^ju\) for \(0\le j<d\) in reverse order, proving spanning even with repeated roots.

For \(0<b\le1/2\) the extra forbidden length at displacement \(z\) is \(\min(b,\|z\|_{\mathbb T})\).
Dividing by \(1-b\) and using the Poisson mean \(t(1-b)/b\) gives v199 (6) by independence.
At time \(-j-1\) the unsigned real displacement is \(b a_j\), which equals the distance on the circle when \(bM(u)\le1/2\), including equality.
At \(t=c\mu\) decreasing intersection of finite feasibility events gives \(e^{-cF(u)}\).
Tonelli thus bounds the expected feasible volume in the scaled real coordinates on that region.
No inference about wrapped contributions or the posterior law follows.

For the unweighted tail over \(W>R\), (3) gives \(e^F>1+(1-e^{-\mu})R/\mu\).
Taking out \(e^{-\gamma F}\) and integrating at \(c-\gamma\) proves the stated factor relative to \(V_Q\).
In the diagonal example the eigenvalues are distinct, both readings are nonzero on the respective axes and the rows span.
Along the second axis the sums for a unit coordinate are \(W=\mu/(e^\varepsilon-1)\) and \(Q^2=k/(e^{2\varepsilon}-1)\), giving growth of \(W/Q\) of order \(\varepsilon^{-1/2}\).
This example addresses norm comparison and supplies no estimate normalized by the \(W\)-ball volume.

I matched the first 24,639 bytes of v199 to the digest in its selected independent review R2492 and confirmed the bindings for the experiment, strict past and translations.
I checked the single-mode comparison by splitting the geometric sum at \(\lfloor\log |u|/\mu\rfloor\) for \(|u|\ge1\), which gives the same threshold.
I used the causal section of v199 only to identify the observation interval and did not re-audit the information or pressure estimates.
I found the comparison with Park and Sahai accurate in arXiv:1308.6107v1, pp. 1 and 13.
Equations (40)–(41) specify the cycle matrices and the minimum number of erased times needed for rank loss.
Theorem 7 uses this count relative to the cycle period under noise and controllability hypotheses.
I checked those statements directly without auditing their proof or using a filtering result as a premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Real displacements](../../claims/Yin_C_G0933_v201.md#statement) | All hypotheses, norms, convergence, (1), volume choices, tails, uniformity and divergence range. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0933_v201.md#coordinates) | Quadratic normalization, contraction, chord estimates, (2)–(3) and small-\(\mu\) constant. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0933_v201.md#determinant) | Full (4) for all positive orders and intensities, (5), endpoint reduction, limit and first success. |
| [Finding](#finding) | [Integral](../../claims/Yin_C_G0933_v201.md#integral) | Product bound, measurability, Gaussian factor, moment shift and disjoint shells through the critical endpoint. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0933_v201.md#scope) | Real expanding subspace, displacement scale, strict past, expected volume, linear tail, example and source comparison. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity of the cited assignment only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic Mahler measure and multiplicities for the monic specialization. |
| [Finding](#finding) | [Experiment](../../claims/Yin_C_G0933_v199.md#statement) | Companion action, basis, phase, width, count mean and mark law. |
| [Finding](#finding) | [Strict past](../../claims/Yin_C_G0933_v199.md#causal) | Observation interval ending at time minus one only. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0933_v199.md#translation) | Direct check of (6), decreasing intersection and single expanding mode comparison. |
| [Finding](#finding) | [Experiment decision](../../claims/Yin_C_G0933_v199.md#decision-random-exclusions) | Selection of the experiment, strict past, translation calculation and R2492. |
| [Finding](#finding) | [Experiment review](Yin_R_G2492_v1.md#finding) | Exact candidate digest and independent coverage of the model, past interval and translation calculation. |
| [Finding](#finding) | [Park and Sahai edition](../literature/PS13/readme.md#edition) | Cited edition, passages and comparison scope. |
| [Finding](#finding) | [Title page](../../literature/pdf/PS13--arxiv-v1.pdf#page=1) | Authors, title, version and abstract. |
| [Finding](#finding) | [Intermittent observability](../../literature/pdf/PS13--arxiv-v1.pdf#page=13) | Cycle matrices, rank loss and Theorem 7 at statement level only. |
