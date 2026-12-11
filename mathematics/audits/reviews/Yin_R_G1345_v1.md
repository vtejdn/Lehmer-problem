---
author: Yin
---

# Independent review of the sharp mean and joint law of the prime-valuation bounds

At 2026-12-11T01:28 UTC a reviewer for Yin examined all three sections of the fixed candidate for G0147 v92 and the fixed interfaces used for the polynomial application and lower bound.
The reviewer received the finished text without its development discussion, contributed no part of the argument and independently worked through the estimates.

<a id="finding"></a>
## Optimizing over prime divisors before averaging and trimming

The sharp logarithmic asymptotic, the single-prime mean with bounded additive error, and the joint total variation limit hold under the stated fixed \(0<u<v,\ W\ge1\).
The deletions keep the original denominator \(H\), ties do not affect the trimmed sum, and \(T\to\infty\) forces both \(H\to\infty\) and \(X\to\infty\).
The upper estimates concern the arithmetic certificates.
For a polynomial of logarithmic measure \(1/X\), the established comparison inequality gives the required one-sided application uniformly over its signed comparisons and their allowed base corrections.

### The trimmed optimum

The coefficient \(A_q\) is positive and smaller than one because \(q\le\sigma(q)\) and the denominator exceeds \(2\sigma(q)\).
Hence \(1\le B_1(k)\le B(k)\le k\).
For the lower estimate take \(Q=\prod_{p\mid q}p^{J_p}\le T/2\).
Then \(\min(B,D)\ge A_q(k,Q)\), and each \(m\mid Q\) leaves at least \(H/m-1-h\ge H/(2m)\) multiples after the deletions.
The totient expansion of the gcd gives \(A_q\prod_{p\mid q}(1+(1-1/p)J_p)/2\) in the original normalization.
For \(y=(1-\epsilon)\log\ell\), the accepted prime number theorem at modulus one yields \(\pi(y)\sim y/\log y\) and \(\sum_{p\le y}\log(p+1)\sim y\).
For the product of those primes this bounds \(-\log A_q\) by \(O_{W,v}(\ell)\), whereas the logarithm of each prime factor in the gcd estimate is at least \(\ell-\log(\pi(y)\log y)-O(1)\).
After division by the stated scale the lower limit is at least \(1-\epsilon\), for every \(0<\epsilon<1\).

In the reverse estimate the divisor coefficients \(J_\alpha\) are nonnegative and telescope exactly on every prime power.
For \(m\le vX\), the interval count is \(H/m+O(1)\), so its normalized upper bound is \(C_{u,v}/m\).
This constant occurs once before factoring the divisor sum.
The local series is \((1-1/p)/(1-p^{\alpha-1})\), giving the stated product bound.
For fixed \(0<\alpha<1\) its growth is polynomial in \(q\), dominated by the exponential decay of \(A_q^\alpha\).
At a diverging finite cap \(D'\) the choice \(1-\alpha=1/\log D'\) costs the factor \(e\) and gives each local factor logarithm at most \(l+O(1)\), where \(l=\log\log D'\).
The factorial bound for a squarefree integer with \(s\) prime factors follows by ordering the primes, the \(j\)-th being at least \(j+1\).
For \(q\le l^{1+\epsilon}\) this gives \(s\le(1+\epsilon+o(1))\log l/\log\log l\), and counting all such \(q\) adds only \(O_\epsilon(\log l)\) to the logarithm.
For \(q>l^{1+\epsilon}\), the ratio \(l\log q/q\) tends uniformly to zero by monotonicity of \((\log q)/q\) past \(e\).
Thus \(A_q^\alpha\) absorbs both the Euler product and its polynomial prefactor, leaving a summable exponential majorant even as \(\alpha\uparrow1\).
Sending \(\epsilon\) to zero gives the matching leading constant.

For \(h\ge1\), Markov's inequality at order \(3/4\) puts fewer than \(H/(2K)\le h\) observations above \(K^2\), with \(K=H/(h+1)\to\infty\).
The surviving sum therefore admits the full-mean upper estimate at \(\min(D,K^2,1+vX)\).
For \(h=0\) the bound \(B(k)\le k<vX\) handles the infinite cap directly.
Since \(H\sim(v-u)X\), both choices replace \(\ell\) by \(\ell+O_{u,v}(1)\), preserving the asymptotic.
With the exact price \(k/X\), monotonicity in that price sandwiches each observation and hence its trimmed capped sum between the two fixed endpoint prices.
Both endpoint estimates have the same leading constant.

### The individual-prime coefficient

For each prime \(p\), let \(R=\min(vX,D/A_p)\) and use powers through \(p^J\le R<p^{J+1}\).
Their totient divisor sum equals \(A_p p^{\min(J,v_p(k))}\).
If the cap cuts off the range, its correction is at most \(D\) on multiples of \(p^{J+1}\), with mean \(O_{u,v}(A_p)\) since \(D<A_p p^{J+1}\).
If \(p^{J+1}>vX\) the correction is zero.
Summing the interval-count errors costs \(O(A_pp^J/H)=O_{u,v}(A_p)\).
The main term is \(A_p(1+(1-1/p)J)\), which gives the stated logarithmic coefficient and summable errors on replacing \(\log R\) by \(\log\min(X,D)\).
The factor \(A_p\log(1/A_p)\) still decays exponentially up to polynomial factors.

For two different primes the square root bound for the minimum uses the moment estimate at order \(1/2\) with \(q=pr\), where both Euler factors are bounded by \((1-2^{-1/2})^{-1}\).
The total pairwise error is finite by \(\sum_p\sqrt{A_p}<\infty\).
This gives the coefficient \(b>0\) for the maximum, including the baseline one, with an error uniform in \(X,D\).
For \(x\ge1\), summing the probabilities of the first prime powers above \(x/A_p\) bounds \(\mathbb P_X(B_1>x)\) by \(C/x\).
Taking a sufficiently large fixed multiple of \(K\) therefore bounds every survivor after removing \(h\ge1\) observations.
In the opposite direction, capping first at \(T\) costs at most \(hT/H\le1\) under deletion.
These comparisons change the logarithmic term by a bounded amount through the entire range of caps and deletion counts.

### The joint limiting law

For finitely many primes, valuations truncated at \(J\) are determined by residue classes modulo the product of their \(J\)-th powers.
Uniform interval frequencies and the Chinese remainder theorem give exactly the independent geometric law in the limit, and the sum of the marginal tails \(p^{-J}\) controls passage to the full finite vector.
Both maxima restricted to \(q\le Q\) are functions of the same vector, so this proves joint total variation convergence at each fixed cutoff.
The sum of the fractional moments of \(A_q k_q\) over \(q>Q\) tends to zero uniformly for sufficiently large \(X\).
In the independent model the exact Euler factors give the same tail bound.
The probabilities of either restricted maximum differing from its full counterpart are consequently bounded by the same vanishing sums, using the baseline one.
An order strictly between any requested fractional order and one gives uniform integrability.

In the limit, the sum of the fractional powers is finite almost surely, so the positive terms tend to zero and each maximum with one is attained.
This concentrates the law on a countable set of values.
The event that all \(V_p\) through \(Q\) vanish has positive probability, and under that conditioning all omitted terms can be coupled below their unconditional values by leaving the larger valuations unchanged.
Once the unconditioned probability of an omitted exceedance is below \(1/2\), the same holds conditionally, giving positive mass at \((1,1)\).
For the one-prime maximum the event \(B_1^\circ\le x\) truncates \(V_p\) at \(\lfloor\log(x/A_p)/\log p\rfloor\), giving the displayed product including at equality.
The term \(A_2 2^{V_2}\) alone has infinite mean, consistent with the fractional-moment convergence and with the divergent sample means.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Trimmed optimum](../../claims/Yin_C_G0147_v92.md#optimum) | Divisor estimates, both leading constants, growing products, arbitrary caps and deletions, and the variable-price comparison. |
| [Finding](#finding) | [Single-prime mean](../../claims/Yin_C_G0147_v92.md#single) | Exact prime coefficient, overlapping prime powers, summability, quantile bound and uniform additive trimming error. |
| [Finding](#finding) | [Joint distribution](../../claims/Yin_C_G0147_v92.md#distribution) | Total variation in the joint independent-valuation model, fractional moments, the atom, countable concentration and infinite first moments. |
| [Finding](#finding) | [Signed comparison certificate](../../claims/Yin_C_G0147_v89.md#product) | Fixed-price pointwise inequality uniform over signed comparisons and its application when the seed has logarithmic measure \(1/X\). |
| [Finding](#finding) | [Trimmed divisor lower bound](../../claims/Yin_C_G0147_v89.md#tails) | Surviving multiples and the primorial choice transferred to the optimized arithmetic certificate. |
| [Finding](#finding) | [Prime count at modulus one](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Accepted prime-number asymptotic and its prime-logarithm sum for the lower estimate. |
