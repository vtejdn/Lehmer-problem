---
author: Yin
---

# Review of the common trace discrepancy and the product of eligible primes

<a id="finding"></a>
## First coefficients, density, common prefixes and the cyclotomic kernel

On 11 December 2026 at 02:44 UTC an agent for Yin independently reviewed all four sections of the fixed candidate for G0147 v102 and the hypotheses it uses from the cited inputs.
The reviewer did not develop the result and received the candidate without development discussions, author explanations or prior review findings.

### The first discrepancy and binomial divisibility

For the largest active index \(e\) and largest base modulus \(H>1\), every occurrence of modulus \(H^{emp}\) in \(U_{mp}/U_m\) has the same sign.
Lower active indices, the entire time-\(m\) product and the cyclotomic factors have strictly smaller maximal modulus.
Thus each prime quotient is nonconstant even if several roots coalesce after powering, and the nonempty prime set has a finite first discrepancy index \(g\).
The congruence modulo \(p^{1+v_p(m)}\) applies separately to the full numerator and denominator power lists, and the denominators are units in the integral formal series ring at zero.
It therefore gives the same congruence for their quotient, with constant one.
Through index \(g-1\) each prime quotient is identically one as a truncated series.
Its coefficient at \(g\) equals the coefficient of its formal logarithm, giving \(b_p=(t_{mg}-t_{mpg})/g\) and divisibility by \(q_p\), including when \(p\mid g\) or \(b_p=0\).

If \(b_p\ne b_\ell\), their difference is the first nonzero logarithm coefficient of the output-to-output comparison.
Grouping by numerator and denominator at each time gives at most four polynomials of weight modulus one.
Their total unweighted log measure is at most \(2Wv\), and the centered logarithm has norm at most \(2K\), giving exactly \(D\).
Using times \(mp,m\) gives total log measure at most \(W(v+1/x)\) and norm at most \(K+Y_m\), giving \(T\).
These estimates apply trivially when the coefficient to be bounded vanishes.
At least one coefficient is nonzero by choice of \(g\), and that coefficient has modulus at least \(\min q_p\).
Under the strict diameter hypothesis neither zero nor an opposite sign can occur elsewhere, so every prime first differs at the same \(g\).

Under \(1+D<\min p\), the interval from \(\min|b_p|\) to \(H_0\) contains \(L\le1+\lfloor D\rfloor\) consecutive positive integers, among them a multiple of each \(q_p\).
The \(q_p\) are pairwise coprime and \(L!\) is invertible modulo each of them, proving divisibility of \(\binom{H_0}{L}\) by their product.
This includes a singleton prime set and the case that all coefficients coincide, when \(L=1\).
The monotone majorant \(s\log(\mathrm e(1+T/s))\) controls the logarithm of the binomial even when the upper bound substituted for \(L\) exceeds \(H_0\).
Since \(L\ll_{v,W}1+K\) and \(T\ll_{v,W}1+K+Y_m\), it gives the claimed logarithmic estimate, uniformly in the prime count and in the unconstrained index \(g\).
At \(m=1\) the prime-weight consequence follows by \(p\ge uX\), which makes the size hypothesis hold eventually whenever \(1+K=o(X)\).

### Large prime divisors and the density inverse

At time one the nonempty eligible prime set has \(\log Q\) at least its cardinality times \(\log(uX)\), with the empty case immediate.
For the full window, once \(\delta>\beta+s\), a prime \(p\ge X^\delta\) gives a fiber with \(x=X/m\ge X^\delta/v\).
Each nonempty such fiber eventually meets \(1+D<\min p\), uniformly in \(m\).
The full-fiber logarithm identity and Haar averaging give \(Y_m\le mY_1\) for the very same signed row and correction.
Summing the product bound over at most \(vX^{1-\delta}\) values of \(m\) overcounts eligible indices and hence gives a valid upper bound.
The logarithmic factor \(\log(2+vXY_1)\) is at most \(X^{s+o(1)}\), also for \(s=0\).
The resulting exponent \(1-\delta+\beta+s\) is strictly less than one.
For the remaining indices, subtracting the smooth-number counts at the two endpoints yields the required fraction in the window with denominator \((v-u)X+O(1)\).
Letting \(\delta\) decrease proves (3), using \(\rho(+\infty)=0\) also when \(\beta+s=0\).

For (4), a subsequence with original cost exponent strictly below \(\delta_a-\beta\) has \(\beta+s<\delta_a\le1\) on that subsequence.
The upper density from (3) would then be strictly below the assumed lower density \(a\), including \(a=1\).
When \(\delta_a\le\beta\) the asserted zero floor follows from \(\log\log(\mathrm e+Y_1)\ge0\).
A centered single linear-factor logarithm has squared Haar norm at most \(\frac12\sum_{n\ge1}n^{-2}=\pi^2/12\) after reflecting an exterior base, also at a circle root.
The triangle inequality and the number of factors with absolute multiplicity give the claimed bound by \((\pi/\sqrt{12})(Wd+D_C)\) at all powers.
The dyadic bound \(Y_k\le2L_k+\log2\) preserves the threshold exponent for small outputs and transfers a lower exponent at time one to the genuine original rate.
The transfer to the degree uses the uncorrected row of fixed budget.

### Arbitrary prefixes at low rank

Two columns giving identical earlier output traces have equal entries in each earlier difference row because the subtracted base trace is common.
A rational linear combination of those rows therefore cannot split their current class.
At any splitting row \(n\), the two outputs have equal logarithms before \(n\), so their first difference divided by \(n\) is an integer as the first differing coefficient of an integral constant-one power series.
The same output-to-output norm and mass bound controls every such difference by \(D\).
Fixing one reference output within a class therefore puts the traces divided by \(n\) in one translate of the integers with diameter at most \(D\).
At most \(r\) rows raise the rational rank, which proves the asserted number of profiles, including one profile when \(r=0\).
Pigeonholing the positive weights \(\log q_p\) gives the heavy class, and its common trace prefix determines a common Taylor prefix by formal exponentiation.
For each member \(p\), the difference between that prefix and the base prefix is coefficientwise divisible by \(q_p\).
Pairwise coprimality yields the product divisibility without a restriction on \(N\).
With bounded \(K\) and \(r=o(\log x)\) the number of classes is \(x^{o(1)}\), so a largest class retains \(x^{1-o(1)}\) members, also for all the rows \(n<ux\).

### Preserving the outputs and changing the base

The logarithmic derivative of each binomial contributes \(q\mu_{\rm Mob}(j)\) to the trace at multiples of \(j\).
Summing over the common divisors gives \(q\mathbf1_{(n,q)=1}\), so the full \(p\)-power has every positive trace zero and constant one, and hence equals one as a rational function.
Substitution \(z\mapsto z^m\) inserts the factor \(m\) at indices divisible by \(m\).
At time \(mp\) the correction is thus identically one even when \(p\mid m\), while the base trace at \(mn\) changes by \(bmq\) throughout \(1\le n<\min S\).
Each of the \(N|S|\) comparisons on the chosen prefix forbids at most one value of \(b\).
Choosing from \(1,\ldots,N|S|+1\) destroys them all while keeping every selected output norm and rational function fixed.
On the indicated short range the change in the difference matrix is constant and alters its rank by at most one.
The degree of the uncancelled signed presentation is \(\sum_{j\mid q}jm\,bq/j=bmq\,2^{|S|}\).
This verifies the stated conditional obstruction for freely varying signed cyclotomic corrections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common discrepancy](../../claims/Yin_C_G0147_v102.md#discrepancy) | Largest modulus, simultaneous first index, prime-power and diameter bounds, binomial divisibility, constants and prime-weight consequence. |
| [Finding](#finding) | [Prime count and smooth density](../../claims/Yin_C_G0147_v102.md#density) | Uniform fiber bounds, both Dickman endpoints, lower-density inversion, degree cost and genuine dyadic transfer. |
| [Finding](#finding) | [Common prefixes](../../claims/Yin_C_G0147_v102.md#profiles) | Rows raising rational rank, integer spacings, heavy class, coefficientwise product divisibility and large classes on the full short range. |
| [Finding](#finding) | [Cyclotomic kernel](../../claims/Yin_C_G0147_v102.md#kernel) | Möbius traces, full-power invisibility, base-trace shift, avoidance count, rank change and exact uncancelled degree cost. |
| [Finding](#finding) | [Weighted coefficient estimate](../../claims/Yin_C_G0147_v95.md#weighted) | Grouped constant-one signed factors, unweighted log-measure exponent and centered boundary norm at the first nonzero coefficient. |
| [Finding](#finding) | [Signed comparisons](../../claims/Yin_C_G0147_v95.md#primes) | Full powering, budgeted Mahler costs, same-row requirement and the folding contraction. |
| [Finding](#finding) | [Full-power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Modulus \(p^{1+v_p(m)}\) on the integral full numerator and denominator lists. |
| [Finding](#finding) | [Smooth numbers](../../claims/Yin_C_G0147_v9.md#smooth) | Fixed-parameter asymptotics at both endpoints, continuity, strict monotonicity and decay of the Dickman function. |
| [Finding](#finding) | [Dyadic rates](../../claims/Yin_C_G0147_v95.md#conditioned) | Comparison between genuine dyadic rates and centered norms at the powers and at the input. |
| [Finding](#finding) | [Earlier density estimate](../../claims/Yin_C_G0147_v100.md#density) | Scope of the prime-count optimization and its quasipolynomial inverse cost. |
| [Finding](#finding) | [Short trace matrix](../../claims/Yin_C_G0147_v100.md#jets) | Earlier derivative difference matrix and its short index range, with harmless sign convention. |
