---
author: Yin
---

# Independent review of prime powers and occupied coefficients in one Szegő composition

## Finding

I found no mathematical gap in (A), (B), (C) or the stated restrictions on a positive output in [C999 v12](../../claims/Yin_C_G0999_v12.md#statement).
I reviewed the entire working candidate for Sheng Yin at 2026-12-30T22:49 UTC.
Its SHA-256 was `8618546AA1A070174A1E0F54BE062E25BF556689B60A974D02DD85F82191916B`.
I worked as a separate agent in a fresh context and took no part in developing the proof.
The assignment supplied the fixed candidate, its scope and the shared research setting.
I formed my initial findings from the mathematical text of the candidate and the relevant passages of its inputs with assessment histories withheld.
I then checked the applicable fixed decisions, retained source inspections and the coverage of R2856.
This finding covers the intermediate claim only.

### Orientation and interpolation

At index \(j\), changing the sign of the argument of the kernel multiplies \(k_j^\circ\) and \(b_j^\circ\) by \(\sigma^j\) with \(a_j\) unchanged.
At even degree the identity \(\sigma^{N-j}=\sigma^j\) preserves the reciprocal symmetry, and \(\sigma^N=1\) preserves the leading coefficient.
One can choose \(\sigma\) to make \(k_1\ge0\), and the estimates hold with either orientation whenever its own hypotheses on \(r\) hold.
All multiplicities at \(-1\) and all uses of \(r\) refer to the resulting kernel.

In the contribution of \(w_i\) the binomial quotient reduces to \((j)_i(N-j)_{r-i}/(N)_r\) by cancellation wherever \(0\le j-i\le N-r\).
Outside that range one of the two falling factorials vanishes.
The top coefficient of \(F\) is \(\sum_i(-1)^{r-i}w_i=(-1)^rW(-1)\), which is nonzero since the full multiplicity was removed.
The product of the distances from \(-1\) to the \(r\) remaining roots is at most \(2^r\).

For \(h>r\), any \(r+1\) occupied indices give distinct integer nodes and rational values \(b_j/a_j\), including zero values.
The difference of the two sides of (1) vanishes at those nodes and has degree at most \(r\), proving the identity.
It gives rational coefficients for \(A\) even for a real kernel.
The leading coefficient of \(U=DA\) has absolute value \(D|W(-1)|/(N)_r\) and is a nonzero integer, proving (2).
For \(h\le r\) all terms on the right of (A) are nonnegative, including for an empty support or \(L=0\).
The interval assertion also permits \(r=N\).

### The full valuation at each prime

For \(p\mid D\) minimality of \(D\) gives a coefficient of \(U\) prime to \(p\).
Truncating \(v_p(U(x))\) at \(e=v_p(D)\) retains the lower bound \(v_p(a_x)\ge e-u_x\) from \(a_xU(x)=Db_x\), including \(U(x)=0\).
The maximum defining \(S\) exists since the set of choices is finite and each pair of indices is distinct.
For \(E=S\cup\{j\}\), let \(t_x=u_x-\sum_{y\in E\setminus\{x\}}v_p(x-y)\).
In the comparison with \(S\setminus\{i\}\cup\{j\}\) all pairs away from \(i,j\) cancel.
Subtracting the common \(v_p(i-j)\) from the two remaining expressions gives \(t_i\ge t_j\) for each \(i\in S\).
If \(t_j>0\), every Lagrange term for \(U\) belongs to \(p\mathbb Z_{(p)}[z]\), since its numerator product has integral coefficients and its denominator has exactly the displayed sum of valuations.
This contradicts the unit coefficient, so \(u_j\le\sum_{i\in S}v_p(j-i)\) simultaneously for every \(j\in J\setminus S\).

For fixed \(i\), distances on the left are distinct members of \(1,\ldots,i-u\) and those on the right are distinct members of \(1,\ldots,u+L-i\).
The two factorials therefore account for a distance occurring on both sides, and their product divides \(L!\) by the binomial identity.
Summing gives \(\sum_{j\notin S,\,j\in J}u_j\le r v_p(L!)\), which yields (3) with the full \(e\).
The resulting inequality has no dependence on the choice of \(S\), so choices may vary with \(p\).
After weighting by \(\log p\), omitted primes contribute nonnegatively to the coefficient and factorial logarithms.
This gives (A) also for \(D=1\), when the prime sum is empty.

### Padded power sums and the first interval

The root product bounds each coefficient of \(P\) by \(e^\mu\binom dj\), so bounded degrees would give only finitely many possibilities along a subsequence and preclude \(\mu\to0^+\).
Thus \(N\ge d\to\infty\), and \(\deg C=O(\sqrt N\log N)\) gives \(d\sim N\).
Reciprocity gives \(R(X)=X^NR(1/X)=\prod_\nu(1+z_\nu X)\) for the negatives of the roots.
Only the \(d\) parameters from \(P\) enter (5).
Irreducibility in characteristic zero gives simple roots, and a root of unity would force \(\mu=0\).

For \(|w|\le1\) the difference of squares \(|1-\rho w|^2-\rho|1-w|^2\) equals \((1-\rho)(1-\rho|w|^2)\).
For a mixed pair the reflection \(z\mapsto1/\bar z\) on the exterior parameter gives exactly the normalized separation in (5).
For two exterior parameters their reflected distance is \(|z_i-z_j|/(M_iM_j)\), and for two parameters of modulus at most one both normalizing factors equal one.
The disk inequality in the candidate then gives the required comparison.
The logarithm series converges absolutely for each \(\rho=1-1/d\).
The \(d\) diagonal terms cost at most \(d\log d\), and the ordered distinct pairs give the absolute discriminant once, \(2(d-1)\mu\) from the normalizers and \(-d(d-1)\log\rho/2=O(d)\).
Since the discriminant is a nonzero integer, (5) bounds each nonnegative summand by \(O(d\log d)\).
Taking square roots and using \(\rho\ge1/2\) gives \(\left|\sum_i v_i^\ell\right|\ll\sqrt{d\log d}\sqrt{\ell}\,2^{\ell/2}\).
Here \(\sqrt{\ell}\le2^{\ell/2}\) at every positive integer order.
The total cost of undoing reflection is at most \(2\ell\mu e^{\ell\mu}=O(2^\ell)\) uniformly in \(\ell\), since \(e^{1/4}<2\) and eventually \(\mu\le1/4\).
The padding adds at most \(\deg C\) at every order, even with repeated roots, proving (4).

Since \(r\to\infty\), the assumed limit \(\alpha<1\) is nonnegative.
Then \(r=N^{\alpha+o(1)}=o(N)\) and eventually \(0<L<N\) for each fixed \(\kappa>1\).
The constant term of \(R\) is one and its leading term ensures that \(q\) exists.
The logarithm at zero has first term \(a_qX^q\), so (6) holds throughout its indicated coefficient range.
If \(\alpha<1/2\) and \(q\) stays bounded along a subsequence, eventually \(1\le q<N\) and \(0<r<N\).
Equality in the triangle inequality for the mean of the indexed products would identify any two parameters by adjoining them separately to the same \(q-1\) other indices.
The two types of parameters exclude equality.
The expected number of exceptional indices is \(qr/N\), so \(|1-\beta_q|\le2qr/N\).
Consequently the nonzero integer \(a_q-b_q\) has modulus at most \(2r|s_q|/N=O(rH/N)=o(1)\) on that subsequence.
This proves the required divergence of \(q\) without any assumption on interior coefficients of \(B\).

For each fixed \(\epsilon>0\), the radius \(N^{-\epsilon}\) eventually lies inside \(e^{-\mu}\) and \(2N^{-\epsilon}<1/2\).
Summing the absolute logarithm series from \(q\) and extracting a coefficient on that circle gives (7).
For \(\alpha<1/2\) the diverging \(q\) makes the error \(o(1)\).
For \(\alpha\ge1/2\) its ratio to \(r\log N\) is \(O(N^{1/2-\alpha-\epsilon+o(1)})=o(1)\), including at equality.
The limsup of the maximum in (8) divided by \(r\log N\) is therefore at most \(\kappa\epsilon\) for every fixed \(\epsilon>0\).
Nonnegativity and \(h\le L+1=O_\kappa(r)\) give both parts of (8).

Each factor of \((N)_r\) lies between \(N-r+1\) and \(N\), so the logarithm in (A) divided by \(r\log N\) tends to one.
Since \(L/r\to\kappa\) and \(\log L/\log N\to\alpha\), the upper bound \(L\log L\) for \(\log(L!)\) divided by the same scale tends to \(\kappa\alpha\), including for \(\alpha=0\).
Dividing (A) by \(r^2\log N\) and using (8) gives \(\limsup (h-r)_+/r\le\kappa\alpha\), hence (B).
Only (A) applies to arbitrary shifted intervals in this argument.

### Large primes for (C)

Integral \(K^\circ\) gives integral \(K\), and exact division by the monic power of \(1+X\) gives integral \(W\) and \(F\).
Dividing by \(p^{g_p}\) leaves a nonzero polynomial modulo \(p\) even if its degree drops.
For \(p>2L\) all \(L+1\) indices are distinct modulo \(p\), so at least \((h-r)_+\) occupied indices have valuation exactly \(g_p\) in \(F\).
At each such index \(a_jF(j)=(N)_r b_j\) gives the lower bound \((e_p-g_p)_+\) for \(v_p(a_j)\).
The exceptional indices may vary with the prime because (9) first sums over all occupied indices for each prime.

Here \(p>2L\ge r\) gives \(v_p(r!)=0\), so \(e_p=v_p\binom Nr\).
For smaller primes the three factorial counts give at most one per level \(p^a\le N\), a cost of at most \(\log N\) per prime in the logarithm of the binomial coefficient.
The product bound on \((n,2n]\) summed at dyadic endpoints gives \(\sum_{p\le x}\log p=O(x)\).
Primes above \(\sqrt x\) then cost at least \((\log x)/2\) each in this sum, and at most \(\sqrt x\) primes remain below or at the cutoff.
Thus the cost through \(2L\) is \(O_\kappa(r\log N/\log r)=o(r\log N)\) as \(r\to\infty\).
No upper bound on the large prime exponents independent of \(N\) is required.
The leading coefficient of \(F\) bounds the total loss from the \(g_p\) by \(\log|W(-1)|\le r\log2\), even when individual \(g_p\) exceed \(e_p\).
The product of \((N-i)/(r-i)\) for \(0\le i<r\) is at least \((N/r)^r\).
The sum in (9) therefore has lower bound \((1-\alpha+o(1))r\log N\) with \(1-\alpha>0\).
Comparison with (8) gives \((h-r)_+=o(r)\), exactly the upper bound in (C).

### Strict decrease and scope of the inputs

The monic cyclotomic padding leaves the measure equal to \(\mu>0\).
Since the product of the root moduli is one, \(R\) has parameters of modulus above and below one.
For \(0<r<N\) there are at least two distinct kernel parameters.
This excludes all three equality cases of C999 v6, (1), including for repeated padding roots.
Its strictness argument uses the loss for a mixed pair averaged over the other slots, which remains positive even if the bound using only \(\beta_2-\beta_1^2\) vanishes.
I checked that the mathematical text of v6 through the end of its proof matches the input hash of [R2856](Yin_R_G2856_v1.md#finding) before the appended decision.
I used that finding at its recorded scope for the underlying composition inequality and equality analysis.

The output is monic and integral, and rotation by the sign preserves the root moduli, so \(0\le m(B^\circ)=m(B)<\mu\) in this range.
For a factorization over the integers, each factor has nonnegative measure and the measures add.
A factor of positive measure and degree at most \(d\) would therefore contradict the minimum through \(d\), including competitors of degree exactly \(d\).
The estimates allow zero measure and require integrality of the whole output.
A factor alone supplies no such divisibility at every occupied index.
The multiplicity condition concerns exact equality of roots, which angular proximity alone cannot force for real kernels.
The comparison in C917 v193 concerns a maximizer of the penalized expression and requires quantitative control of the gain relative to degree growth.
The present estimates force neither positivity nor enough occupied indices for a contradiction under every eligible padding.

I found the retained source evidence adequate for these uses.
Pri08, printed pages 255–256, (1.1), gives the unsigned binomial normalization, and Den09, arXiv v1, §1, gives the natural logarithm with multiplicities and leading coefficient included.
Nat26, version 1.2.8, §3.3(i), (3.3.1)–(3.3.2), allows arbitrary distinct nodes, so missing indices and an endpoint at zero cause no restriction.
The interpolation identity is also proved locally.
I checked these local records without reinspecting the original source proofs.
I used the power sum and prime counts only through the calculations verified above.
The two-output hypothesis of C999 v10 and the unpadded conclusions of C999 v11 serve only as context.
I make no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v12 question](../../claims/Yin_C_G0999_v12.md#origin) | I checked the proposed single output and the comparison with the earlier settings. |
| [Finding](#finding) | [C999 v12 statement](../../claims/Yin_C_G0999_v12.md#statement) | I checked the sign, multiplicity, input classes, interval endpoints, limits and quantifiers of (A)–(C). |
| [Finding](#finding) | [C999 v12 multiplier](../../claims/Yin_C_G0999_v12.md#multiplier) | I checked the falling factorial identity, exact degree, rational interpolation and denominator bound. |
| [Finding](#finding) | [C999 v12 prime powers](../../claims/Yin_C_G0999_v12.md#powers) | I checked the optimizing subset, exchange inequality, unit coefficient, factorial divisibility and sum over full valuations. |
| [Finding](#finding) | [C999 v12 power sums](../../claims/Yin_C_G0999_v12.md#moments) | I checked the ordered pairs in (5), uniformity in the order and the separate contribution of the padding. |
| [Finding](#finding) | [C999 v12 first interval](../../claims/Yin_C_G0999_v12.md#coefficients) | I checked the first occupied index, coefficient extraction, both regimes of the error and the limit in (B). |
| [Finding](#finding) | [C999 v12 integral kernel](../../claims/Yin_C_G0999_v12.md#integral) | I checked the content loss, exceptional indices, prime counts and the positive lower bound used in (C). |
| [Finding](#finding) | [C999 v12 limits](../../claims/Yin_C_G0999_v12.md#limits) | I checked the strict decrease, factor degrees and the remaining positivity and degree restrictions. |
| [Finding](#finding) | [C917 v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | I checked the even degree convention and the coefficient normalization in (2). |
| [Finding](#finding) | [C917 v193 comparison](../../claims/Yin_C_G0917_v193.md#statement) | I compared the maximizer hypothesis and degree cost in (A) with the qualitative decrease here. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the class of all integer competitors and the two minima in (9). |
| [Finding](#finding) | [C999 v10 setting](../../claims/Yin_C_G0999_v10.md#statement) | I compared the two distinct outputs and linear dependence hypothesis for context. |
| [Finding](#finding) | [C999 v11 setting](../../claims/Yin_C_G0999_v11.md#statement) | I compared the original degree, orientation and interior coefficient hypothesis. |
| [Finding](#finding) | [C999 v11 power sums](../../claims/Yin_C_G0999_v11.md#bounds) | I checked the reflected power sum argument of (6) on the unpadded polynomial. |
| [Finding](#finding) | [C147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | I checked (2) at the chosen radius and the effect of negating and conjugating the reflected parameters. |
| [Finding](#finding) | [C1003 v4 prime count](../../claims/Yin_C_G1003_v4.md#large) | I checked the factorial floor differences and dyadic count with the cutoff changed to twice the interval length. |
| [Finding](#finding) | [C999 v6 equality](../../claims/Yin_C_G0999_v6.md#statement) | I checked (1) and excluded each equality case for the padded input in the stated range. |
| [Finding](#finding) | [C999 v6 specialization](../../claims/Yin_C_G0999_v6.md#polarization) | I checked the preservation of distinct directions under the admissible boundary specializations. |
| [Finding](#finding) | [C999 v6 mixed pair](../../claims/Yin_C_G0999_v6.md#quadratic) | I checked why the loss in (7) is positive for each fixed list of remaining boundary parameters. |
| [Finding](#finding) | [C999 v6 averaging](../../claims/Yin_C_G0999_v6.md#averaging) | I checked the passage to strict loss with repetitions and the padded consequence. |
| [Finding](#finding) | [R2856 finding](Yin_R_G2856_v1.md#finding) | I matched its reviewed input and checked its coverage of the composition estimate and strictness. |
| [Finding](#finding) | [Pri08 composition](../literature/Pri08/readme.md#composition) | I checked the recorded complex coefficient convention in (1.1) on printed pages 255–256. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total one-variable measure in arXiv v1, §1, including roots on the circle. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked the distinct-node hypothesis and the product basis in version 1.2.8, (3.3.1)–(3.3.2). |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the unrestricted domain and normalization only to delimit this intermediate result. |
