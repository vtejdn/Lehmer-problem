---
author: Yin
---

# Independent review of the Fourier and coordinate bounds in C933 v156

## Finding

At 2026-12-27T04:55 UTC I found no mathematical gap in the full [C933 v156 candidate](../../claims/Yin_C_G0933_v156.md#statement), including (1)–(6), the two examples and the conditional application.
I reviewed all 273 lines of the working file `mathematics/claims/Yin_C_G0933_v156.md`, comprising 13,064 bytes with SHA-256 `9D1BF06ADBE64B6DC03124BB8D28C67A66AD7094FDB9E7C35BD0728F0D26BED7`.
I acted for Sheng Yin in a fresh isolated context and took no part in developing the proof.
I formed my findings from the candidate and the cited mathematical passages before consulting the input decisions, relevant review findings and source inspection record.
I used no development discussions, author defenses or proposed extensions.
This is an intermediate proof review and leaves the unrestricted Mahler measure question open.

### The spectral threshold and the observation

A common denominator \(q\) puts the subgroup inside \((q^{-1}\mathbb Z/\mathbb Z)^n\), and \(S^n=1\) puts each negative shift in the orbit.
The identity \(|v_j|=2|\sin(\pi u_j)|\) gives both energy comparisons, including a tie at distance \(1/2\).
With the indicated transform, the total squared Fourier mass is \(n\|v\|_2^2\le nB\).
Each frequency outside \(\mathcal L_K\) costs strictly more than \(B^2/K\), so there are at most \(Kn/B\) such frequencies and \(0\le\eta\le1\).
Summing the threshold over \(\mathcal L_K\) gives \(K\eta\le B\).
The case \(\eta=0\) satisfies (2) directly and lies outside (1).

Under \(K\eta\ge1\) we have \(0<p\le1/512\) and \(pB=\eta/512\).
In row \(i\) the \(j\)-th bit contributes the factor \(1+\xi_j v_{i-j}\), so independence gives exactly the common mean \(D\).
Expansion gives \(|1+pv_j|^2=1-p(1-p)|v_j|^2\), with each subtracted quantity in \([0,1]\).
The product bound \(1-pB\) for \(|D|^2\) gives a nonzero normalization and \(\mathbb E|Y_i|^2\le pB/(1-pB)\le2pB\).

### Coupling and information

Projection in frequency gives \(\sum_i\overline{w_i}v_i=\|w\|_2^2=\eta B\) even for a complex phase vector.
Writing \(j=i-t\) in the score transform produces \(\overline{\widehat w(a)}\widehat Y(a)/(\eta B)\).
Its multiplier has squared modulus at most \(1/(K\eta^2)\).
Parseval and cyclic invariance of the independent bit law give (4) by dividing the expected squared norm by \(n\).
The coordinates of \(Y\) may be dependent.

Keeping \(D\) and the other bits fixed gives \(Y_i^1-Y_i^0=v_{i-j}(1+Y_i^0)\).
The deterministic part of the score change is exactly one by the projection identity.
Conditioning on zero costs at most \((1-p)^{-1}\le2\) for each nonnegative second moment.
Cauchy–Schwarz therefore bounds the mean square of the remaining change by \((\eta B)^{-1}\sum_i |v_{i-j}|^2\,4pB\le4pB/\eta\).
The zero-bit score has second moment at most \(4pB/(K\eta^2)\).
Twice the sum bounds \(\mathbb E|R_j^1-1|^2\) by \(16pB/\eta=1/32\).
A miss requires distance at least \(1/2\) from one, while the unconditional event uses distance at least \(1/2\) from zero.
Markov's inequality at those two centers gives \(a_j\ge7/8\) and \(0<pa_j\le q_j\le1/(64K\eta)<1\).

The event is determined by \(X\), so conditioning on \(X\) leaves at most the conditional entropy given the event indicator.
Factoring the joint law gives the weighted sum of the two binary divergences, each nonnegative by convexity with minimum at equality.
In the term for \(\xi_j=1\), dropping \(-(1-a_j)\log(1-q_j)\ge0\) and using \(h(a_j)\le\log2\) gives the stated lower bound, including \(a_j=1\) by continuity.
For \(z=K\eta\ge1\), the difference between \((7/8)\log(64z)-\log2\) and \(\tfrac12\log(2z)\) is \((3/8)\log z+(15/4)\log2\).
Independence gives exact additivity of the input entropy, and the conditional chain rule bounds the joint conditional entropy above by the sum of the individual conditional entropies.
Since \(X\) is deterministic given the bits, \(\log|H_x|\ge H(X)\ge\sum_j\bigl(H(\xi_j)-H(\xi_j\mid X)\bigr)\).
Substituting \(p\) gives (1) with denominator \(1024\), including at \(z=1\).

For (2), either \(\eta\le K^{-1/2}\) or \(\log(2K\eta)>\tfrac12\log K\) and (1) gives the factor \(2048\).
In the example with \(B=\|v\|_2^2\to\infty\), the hypothesis gives \(\eta\ge c\) for \(K=B^\gamma\), so the logarithm grows at least as a positive multiple of \(\log B\).
Conversely, a sufficiently large fixed \(K\) makes the maximum in (2) smaller than any prescribed positive missing fraction.
This relative interpretation uses the example's normalization of \(B\).
For a general upper bound \(B\), (2) controls omitted mass on the scale \(nB\).

### The separate test at a prime length

There are \(8^{k-1}<n\) boxes, including one box for \(k=1\).
A collision gives a nonzero difference \(b\) and signed representatives of all the dilated offsets strictly between \(-n/8\) and \(n/8\).
Primality makes \(b\) invertible, so the affine permutation taking the minimum to zero conjugates the shift to a generator and preserves the subgroup order.
The difference \(L\) between the largest and smallest representatives is less than \(n/4\), giving \(m=n-L>3n/4\).
For \(0\le j<l<m\), the index \(n+j-l\) belongs to \([L+1,n-1]\), and these indices are distinct as \(l\) varies for fixed \(j\).

For a fixed subset, revealing the earlier bits permits their exact subtraction.
The later centered terms have real variance \(\tfrac14\sum_{l>j,\,l\in I}u_{j-l}^2\) by independence.
The two signals have circle distance at least \(t/(2\pi)\), so a wrong choice, including a tie, requires real noise of magnitude at least \(t/(4\pi)\).
Chebyshev's inequality and \(16u_i^2\le|v_i|^2\) give the factor \(\pi^2/(4t^2)\).
Given \(X\) and the earlier bits, the estimate is fixed and the error indicator determines the bit.
The conditional entropy is thus at most \(h(r_j(I))\), giving the displayed fixed-subset bound by the chain rule.

When \(T=0\) all \(m\) bits decode exactly, so the rate exceeds \((3/4)\log2\).
Otherwise, conditional on inclusion of \(j\), every later position is sampled with probability \(\rho\).
The mean error is at most \(\pi^2\rho T/(4t^2)\le\pi^2/256<1/16\).
Concavity bounds the mean entropy by the entropy of this mean, where monotonicity up to \(1/2\) suffices even if individual errors exceed \(1/2\).
Averaging contributes a further factor \(\rho\) for inclusion of each \(j\), giving (6) with \(c_0=3(\log2-h(1/16))/256\).

### Controls and conditional consequences

In the subgroup example the \(m\) disjoint cosets give independent order-two generators and the geometric sum is supported on the \(m\) multiples of \(h\) with modulus \(2h\).
This gives \(B=4h\) and \(B\log|H_x|/n=4\log2\).
For the interval the geometric sum is bounded by \(2/|\sin(\pi a/n)|\le n/s(a)\) off zero.
There are at most two frequencies at each positive distance, so the tail beyond \(r\) is at most \(2n^2/r\le nB/(2A)\), also when the tail is empty.
Rounding \(r\) leaves \(2r+1=O_A(n/B)\) since \(h<n\).
At \(t=2\) the interval has \(k=h\) and \(T=0\), so the scaled order is at least \(3h\log2\), unbounded when \(h\) grows through admissible pairs.
Thus the concentration conclusion alone cannot imply bounded scaled order.

For \(M=P(S)\), absence of roots of unity makes the integral matrix invertible over the reals.
The map \([y]\mapsto[My]\) identifies \(M^{-1}\mathbb Z^n/\mathbb Z^n\) with \(\mathbb Z^n/M\mathbb Z^n\), with inverse induced by \(M^{-1}\).
The kernel is rational and contains \(H_x\) for every kernel point by commutation with shifts.
The index is \(|\det M|\), and multiplying over the shift eigenvalues gives \(\prod_\alpha|\alpha^n-1|\) by monicity.
Bounding each factor by \(2\max(1,|\alpha|)^n\) permits zero and repeated roots and gives \(\log|H_x|\le d\log2+n\mu\).
This use of v113 requires only the index and product calculation.

Taking \(B=C_1/\mu\) with \(C_1\) large enough makes the order hypothesis in (2) uniform.
Choosing a fixed \(K\) that makes the maximum in (2) at most \(\epsilon/C_1\) gives the stated absolute error with \(O_\epsilon(n\mu)\) frequencies.
For \(K=B^\gamma\) with fixed \(0<\gamma<1\), \(K^{-1/2}=o(1/\log B)\) and \(Kn/B=O(n\mu^{1-\gamma})\), yielding the second bound.
At prime lengths with \(\mu\log n\to\infty\), every fixed \(t>0\) with \(J\ne\varnothing\) has \((k-1)\log8=O_t(1/\mu)=o(\log n)\).
If \(\log|H_x|\le C_2 n\mu\) with \(C_2>0\), (6) forces \(T\ge t^2(c_0/(C_2\mu)-1)\gg_t1/\mu\) along those indices.
Thus levels uniformly bounded away from zero that include a persistent large coordinate cannot leave only \(o(1/\mu)\) energy elsewhere.
The argument gives no such uniform conclusion for a threshold tending to zero.

### Source use and limits

The Li26 unit identifies the Shannon convention on page 1 of arXiv:2609.01529v2.
The finite entropy identities in v76 follow by factoring probabilities and mixing conditional laws, and the argument uses no entropy comparison theorem for fair sums on the rare bits.
I found the local source evidence sufficient for this use and did not re-audit the external paper.
I checked the cited decisions and the prior findings below only for the interfaces indicated.
The rank estimate in v152 supplies context, and the exclusion in v151 concerns nonconstant kernel points for monic irreducible integral \(P\) with \(|P(0)|=1\), \(0<\mu\to0\) and primes \(n\ge d\log^{22+\epsilon}(3d)\) for fixed \(\epsilon>0\).
The proofs of (1)–(6) are independent of both estimates.
The necessary conditions supply no construction or contradiction for arbitrary integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v156 scope](../../claims/Yin_C_G0933_v156.md#origin) | I checked the comparison with the rank bound and the role of the two tests. |
| [Finding](#finding) | [v156 statement](../../claims/Yin_C_G0933_v156.md#statement) | I checked the full domain, Fourier normalization, threshold, (1), (2) and the energy fractions. |
| [Finding](#finding) | [v156 observation](../../claims/Yin_C_G0933_v156.md#observation) | I verified the common mean and the variance in (3). |
| [Finding](#finding) | [v156 filter](../../claims/Yin_C_G0933_v156.md#filter) | I checked the multiplier, cyclic symmetry, coupled conditioning and the estimates (4)–(5). |
| [Finding](#finding) | [v156 information](../../claims/Yin_C_G0933_v156.md#information) | I checked the divergence estimate and the joint entropy bound proving (1). |
| [Finding](#finding) | [v156 localization](../../claims/Yin_C_G0933_v156.md#localization) | I checked the dilation, later indices, conditional decoding, subset averaging and zero tail in (6). |
| [Finding](#finding) | [v156 controls](../../claims/Yin_C_G0933_v156.md#controls) | I verified both spectra and the different group order bounds. |
| [Finding](#finding) | [v156 application](../../claims/Yin_C_G0933_v156.md#application) | I checked the kernel bound, both frequency counts and errors, and the fixed threshold asymptotic. |
| [Finding](#finding) | [v113 conventions](../../claims/Yin_C_G0933_v113.md#statement) | I matched the torus, shift direction and generated subgroup. |
| [Finding](#finding) | [v113 order](../../claims/Yin_C_G0933_v113.md#order) | I verified the index and first product in (6) for monic polynomials without roots of unity. |
| [Finding](#finding) | [v76 finite laws](../../claims/Yin_C_G0933_v76.md#masked) | I checked (15) with unit weights, the chain rule and conditional entropy reduction. |
| [Finding](#finding) | [Li26 conventions](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | I checked the finite Shannon formula with natural logarithms. |
| [Finding](#finding) | [Li26 source record](../literature/Li26/Yin_U001.md#li26-u001) | I checked the edition and the recorded inspection of the definitions on page 1. |
| [Finding](#finding) | [v152 decoding](../../claims/Yin_C_G0933_v152.md#decoding) | I checked the error indicator argument with earlier bits as additional observations. |
| [Finding](#finding) | [v152 comparison](../../claims/Yin_C_G0933_v152.md#statement) | I matched the cyclic span and the separate real rank estimate. |
| [Finding](#finding) | [v151 comparison](../../claims/Yin_C_G0933_v151.md#statement) | I checked the range and nonconstant restriction of the prime theorem. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | I compared the prior coverage of the v113 quotient map and determinant. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | I checked the prior scope for the finite conditioning rules in v76. |
| [Finding](#finding) | [R2252](Yin_R_G2252_v1.md#finding) | I compared the v152 statement and the prior error indicator check. |
| [Finding](#finding) | [R2250](Yin_R_G2250_v1.md#finding) | I checked the earlier coverage of the prime assertion in v151. |
| [Finding](#finding) | [R2251](Yin_R_G2251_v1.md#finding) | I checked the second finding's scope for the nonconstant minimum in v151. |
