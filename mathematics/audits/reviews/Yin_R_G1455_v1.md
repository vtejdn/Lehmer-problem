---
author: Yin
---

# Review of the square-root discriminant bound from primes with rough shifted factors

<a id="finding"></a>
## The dyadic sieve and both discriminant estimates give the stated bound

At 2026-12-11T12:54 UTC an agent for Yin independently reviewed the five sections of the fixed argument proposed for G0219 v8.
The reviewer received the candidate and the review scope without participating in proof development or receiving development dialogue, author explanations or earlier conclusions on the candidate.
The absolute lower bound (1) and its consequence (2) hold for every nonzero nontorsion algebraic integer with the discriminant of its monic minimum.

For each odd squarefree \(b\), the two congruences specify a reduced class modulo \(4b\), with \(\varphi(4b)=2\prod_{q\mid b}(q-1)\).
Subtracting Theorem 4 of Kedlaya at \(Y\) and \(2Y\) gives (4) with an absolute error \(O_R(Yx^{-R})\) uniform in this class and its modulus, where \(x=\log Y\).
This uses the prime-counting form on printed page 3, with fixed \(\epsilon=1\).
The analytic theorem is accepted at statement scope with its ineffective constant. [Kedlaya, Theorem 4](https://kskedlaya.org/18.785/errorbounds2.pdf#page=3)
The factor \(1/2\) in \(W\) accounts for the mod-four condition.
The bound \(\pi(v)\ll v/\log v\) and partial summation give \(\sum_{u<q\le u^2}1/q\ll 1+\int_u^{u^2}dv/(v\log v)\ll1\) for \(u\ge2\).
This controls the sums of \(1/(q-1)\) on every block, including the last block with bounded endpoints.

The alternating binomial truncations through degrees \(m_j\) and \(m_j+1\) enclose \(I_j\), so \(0\le U_j-I_j\le T_j\).
In the telescoping product the other factors are either \(I_i\) or \(U_i\), both between zero and \(U_i\), giving (5) with the stated sign.
Choosing \(\ell\) distinct primes from a block represents \(\binom{r_j}{\ell}\) by their divisibility indicator.
The block decomposition is disjoint, so in each of the \(1+O(1+\log\log z)\) products on the right, unique factorization gives at most one occurrence of each squarefree \(b\).
The largest possible \(\log b\) is bounded by \(\log z\sum_{j\ge0}(2M+2j+1)2^{-j}=(4M+6)\log z\), independently of the growing number of blocks.
Consequently even the sum of absolute errors, divided by \(Y/[x(\log x)^H]\), tends to zero for the stated fixed \(R>4B_0+3\).
For the main terms the weights in (4) give exactly independent Bernoulli probabilities.
One has \(V_j\ge e^{-2C}\), by \(g_q\le1/2\), and \(\mathbb E T_j\le C^{m_j+1}/(m_j+1)!\), by the elementary symmetric sum.
Their tail ratios have sum at most \(1/2\) for one fixed \(M\), even when the estimate is extended over all \(j\ge0\).
Multiplying the block lower bounds gives \(\prod V_j\gg(\log z)^{-H}\) for a fixed \(H>0\), and \(W\asymp Y/x\) proves (3).
The cited Gupta–Murty argument provides a precedent for choosing primes with rough shifted factors.

Over \(F=\mathbb Q(y^p)\), the orbit of the label of \(y\) in the splitting field has cardinality \(h=[\mathbb Q(y):F]\).
For \(1<h<p\) the orbit mean exists in \(\mathbb F_p\) and is fixed by every affine permutation in the Galois action.
The corresponding root \(y\zeta_p^j\) is in \(F\), with \(j\ne0\) since \(y\notin F\).
It follows that \(\mathbb Q(y)=F(\zeta_p)\), \(h\mid p-1\), and \(\zeta_p\notin F\).
When other primes subsequently change their fibre sizes, all resulting fields are still subfields of \(F\), so the partial charge for this \(p\) can never recur.
Full drops of the same prime can recur, but each has measure multiplier \(p/h=1\), and every step reduces the positive integer degree.
The total logarithm of the multiplier from all partial steps is at most \(\pi(2Y)/(Y-1)=O(1/x)\).
At every step the prime-fibre formula gives \(D_{y^p}\le D_y\), with equality for a full drop.
All steps preserve the nontorsion unit hypothesis and this reasoning permits arbitrarily large starting degrees.

At termination \((p-1)/h_p\) is an integer greater than one.
It is either two or has an odd divisor exceeding \(z\), since \(p\equiv3\bmod4\).
This includes degree preservation \(h_p=1\).
For quotient two, \(\ell_p=\tfrac12\log p-\log2+\log(1-1/p)+\log p/(p-1)\) and \(a_p=\log2+\log(p/(p-1))\).
The first crossing of \(L+1\) therefore uses at most \(2L/x+O(1)\) primes, since \(L/x^2\) is fixed.
The sum of \(a_p\) is at most \(2(\log2)L/x+O(1)=x+O(1)\).
The squarefree-power estimate applies to these original fibres at the terminal unit \(\beta\).
Its coordinate count gives a joint relative degree at least \(\prod h_p\), the order-\(p\) ratios contribute \(p^{n\gamma_p}\) for \(n=\deg\beta\), and ratios of mixed squarefree order contribute one in complete Galois orbits.
Together with the between-fibre divisibility, this gives the sum of the discriminant charges and the upper bound for \(\mu_{\beta^m}\), even if successive individual relative degrees would change.
Now \(-2\mu_{\beta^m}\le\log D_{\beta^m}\le-1\) gives \(\mu_{\beta^m}\ge1/2\), and the cost bound (7) gives \(\mu_\beta\gg e^{-x}\).

If the first crossing is unavailable, there are \(O(L/x)=O(x)\) half-size fibres.
After these are removed, (3) and \(1/h_p>z/(p-1)\ge z/(2Y)\) give total weight \(\gg x^3/(\log x)^H\), which eventually exceeds \(k^2\) for \(k=\lceil 2L/x\rceil\).
The first crossing now gives \(k^2\le t\le k^2+1\), since each summand is at most one, and \(g\le2Yt\).
In the varying-fibre determinant the distinct powers have distinct positive logarithmic heights, \(n(k+t)\) is an integer, and the resultant and discriminant bounds give the coefficient \((2k-\gamma_p)/h_p\) of \(\log p\).
Thus \(0\le\gamma_p\le1\), \(\log p\ge x\), and \(\log D_\beta\le L\) give exactly the displayed lower estimate, including when \(\log D_\beta<0\).
On division by \(k^2 L\) its first term tends to four and the subtracted term tends to two.
The factor of \(\mu_\beta\) is positive and \(O(Yk^4)\), while \(L/k^2\to(\log2)/2\).
This proves \(\mu_\beta\gg Y^{-1}\), and the clearing multiplier in (6) transfers both branches to the original measure with an absolute factor.

For bounded \(L\), the bounded-parameter gap applies with \(D\) bounded above, including \(D\le1\).
A nonunit has absolute norm at least two and hence \(\mu\ge\log2\), also in degree one.
A rational algebraic unit is torsion.
These cases give one absolute positive \(c\).
Along \(\mu\to0\), the bound forces \(L=\log D\to\infty\), and division of the squared logarithmic bound by \(L\) gives the reciprocal constant \(1/(2\log2)\) in (2).
The comparison with the earlier unrestricted exponent and with the cubic estimate under its stated degree or torsion hypotheses uses the respective statements.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Unrestricted bound](../../claims/Yin_C_G0219_v8.md#bound) | Power-basis discriminant, uniformity, absolute factor, limiting constant and comparisons. |
| [Finding](#finding) | [Shifted prime factors](../../claims/Yin_C_G0219_v8.md#primes) | Dyadic class normalization, block inclusion-exclusion, multiplicities, truncation tails and the total absolute error. |
| [Finding](#finding) | [Clearing](../../claims/Yin_C_G0219_v8.md#clearing) | Field equality, termination, possible changes of fibre sizes, and accumulation of partial charges. |
| [Finding](#finding) | [Half-size fibres](../../claims/Yin_C_G0219_v8.md#half) | Factor dichotomy, first crossing, accumulated measure cost, simultaneous discriminant charge and Hadamard bound. |
| [Finding](#finding) | [Determinant branch](../../claims/Yin_C_G0219_v8.md#determinant) | Remaining prime weight, first crossing, normalized determinant, asymptotic constants, bounded parameters and nonunits. |
| [Finding](#finding) | [Siegel–Walfisz estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Prime-counting normalization, modulus uniformity, the modulus-one estimate and ineffective constants, at statement scope. |
| [Finding](#finding) | [Gupta–Murty sieve](../literature/GM84/Yin_U001.md#gm84-u001) | The cited example of using rough odd divisors of a shifted prime as context. |
| [Finding](#finding) | [Prime fibres](../../claims/Yin_C_G0219_v2.md#partial) | Exact prime discriminant factor, unit hypothesis and common fibre measure multiplier. |
| [Finding](#finding) | [Partial cyclotomic twist](../../claims/Yin_C_G0219_v7.md#torsion) | Fixed-label argument, relative degree dividing \(p-1\), and loss of the \(p\)-th roots of unity. |
| [Finding](#finding) | [Squarefree-power estimate](../../claims/Yin_C_G0219_v6.md#joint) | Joint degree, discriminant and measure bounds for the original fibres, and Hadamard lower bound for \(\log D_m\). |
| [Finding](#finding) | [Between-fibre divisibility](../../claims/Yin_C_G0219_v2.md#fibres) | The nonzero integral complementary product in the joint discriminant bound. |
| [Finding](#finding) | [Varying-fibre determinant](../../claims/Yin_C_G0219_v3.md#determinant) | Disjoint blocks, exact weights and normalized inequality for any finite set of distinct primes at a nontorsion unit. |
| [Finding](#finding) | [Bounded-parameter gap](../../claims/Yin_C_G0219_v2.md#gap) | Degree-uniform positive bound when \(D\) lies below the fixed threshold. |
| [Finding](#finding) | [Earlier unrestricted estimate](../../claims/Yin_C_G0219_v6.md#bound) | Comparison of the orders of the exponents as \(\log D\) tends to infinity. |
| [Finding](#finding) | [Cubic estimate](../../claims/Yin_C_G0219_v7.md#bound) | Comparison under the indicated restrictions on the degree or the roots of unity. |
