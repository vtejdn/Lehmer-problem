---
author: Yin
---
# Counting large rounded coefficients on multiples in C0917 v123

## Finding

**I recommend acceptance of (1)–(10), the low-frequency alternative and the abstract sharpness test at the scope specified below.**
The example works for any one prescribed nonnegative weighting.
The exponent comparison in line 287 applies **when a subset of (1) of the indicated size is supplied**.
The draft does not itself establish that population lower bound.
Both upper bounds and the construction of the real list hold independently of this size hypothesis.

At 2026-12-13T10:14 UTC I completed the review of the entire [fixed candidate](../../claims/Yin_C_G0917_v123.md#statement), lines 1–298, for Sheng Yin.
Its SHA-256 was `186B40B79DE4A4BD8ECD4CB756503BCBFBBE39B94D2494A30CC452CC7DA05C3C`.
I acted as a separate Codex reviewer, took no part in proof development and received no proposer discussion, development account or defense.
I formed my findings from the candidate, the actual mathematical inputs and the source passages before consulting the earlier project findings listed below.
This is an independent mathematical review, with no adoption or [G0001 completion decision](../../tasks/Yin_T_G0001_v1.md#contract).
The estimates neither give an unrestricted positive Mahler measure gap nor produce integer polynomials of arbitrarily small positive measure.

### Parameters and sources

Write \(Q(b)=1-b+b\log b\) and \(f(b)=2b\log(1+y)-y^2\), with \(y=(\sqrt{1+4b}-1)/2\).
The derivatives are \(\log b\) and \(2\log(1+y)\), since the coefficient of \(y'\) in the latter derivative vanishes.
The endpoint limits of \(Q\) are 1 and 0, while \(f\) starts at zero and increases strictly.
For a check of the displayed decimals, \(Q-f=1-y+b\log(y/(1+y))\) is positive at \(y=0.35530405\) and negative at \(0.35530406\).
The resulting intervals are \(0.4815450<b<0.4815451\) and \(0.1665632<\eta<0.1665634\).
I checked the endpoint signs and bounds with rational arithmetic, taking \(r=(t-1)/(t+1)\) for \(\log t\) and summing \(2r^{2k+1}/(2k+1)\) for \(0\le k<32\).
The absolute tail is at most \(2|r|^{65}/(65(1-r^2))\).
The exponents below use the exact solution.

I checked de la Bretèche, Munsch and Tenenbaum, *Small Gál sums and applications*, arXiv:1906.12203v4.
The definitions preceding [Theorem 1.1, p. 2](https://arxiv.org/pdf/1906.12203v4#page=2) give precisely \(b=\beta,\ y=y(\beta),\ \eta=Q(\beta)=f(\beta)\).
Their [local count (2.1), p. 7](https://arxiv.org/pdf/1906.12203v4#page=7) counts multiplicities.
Their [upper-bound construction (2.9)–(2.11), pp. 9–10](https://arxiv.org/pdf/1906.12203v4#page=9) fixes the total count, uses a constant allowance and sums with a cofactor weight \(m^{-1/2}\) and outer weight \(\varphi(d)/d\).
Here the allowance grows, \(A_j\) is unweighted and its square has weight \(j\).
The citation identifies the parameters and method.
No minimum theorem, mean estimate from that proof or population estimate from (2.9) is needed for (4).
I checked those comparisons without auditing the paper's full proof.

### The actual divisor transform and rounding

The reversal \(F(z)=z^dP(1/z)\) lies in \(1+z\mathbb Z[[z]]\).
After removing the factors of smaller index, minus the coefficient of \(z^m\) gives the integer exponent \(e_m\) of \(1-z^m\).
Both multiplication and division by these integral powers preserve integrality and only finitely many factors contribute in any degree.
Comparing \(-zF'/F\) with the root expansion gives \(t_j=\sum_{m\mid j}m e_m\).
Thus the ordinary Möbius transform divided by \(j\) is \(e_j\).
This part of v111 needs neither degree preservation nor any restriction on prime support.
Conjugation makes both traces real.
Subtracting \(e_j\) inside the translation-invariant remainder gives (3), with either half-integer tie leaving \(-1/2\).
A complete cyclotomic factor adds its integral Euler list to \(g\) because reflection fixes all its roots.

For the rational example the quadratic in \(z^l\) has discriminant \(-15/4\) and its two roots have product one.
All roots have modulus one, the reversal is unchanged, and the negative logarithm starts with \(-z^l/2\).
Hence \(s_j=t_j=0\) for \(1\le j<l\) and \(s_l=t_l=-l/2\).
The left side of (3) is \(-1/2\) and the right side is zero.

For every squarefree divisor of \(an\), its primes dividing \(a\) determine \(\ell\mid r\) uniquely.
The remaining factor \(v\) divides \(n\) and is prime to \(a\), even when \(a,n\) share primes.
Conversely all such pairs with \(v\) squarefree occur with sign \(\mu_{\rm M}(\ell)\mu_{\rm M}(v)\).
This gives exactly (4), including \(a=1\), using only indices through \(aX\) for the observed rows.
Equivalently the forward relation in v120 is
\[
 \frac{Z_n^{(a)}}{an}=\sum_{\substack{v\mid n\\(v,a)=1}}\frac{g_{an/v}}v .
\]
On divisors prime to \(a\), the inverse weights are \(\mu_{\rm M}(v)/v\) by the divisor sum of \(\mu_{\rm M}\).
The factor \(1/v\) cancels the \(v\) from \(1/(a(n/v))\).
Thus one and the same \(\theta_{an}\) is used for all factorizations, and the sum includes the earlier traces.

Since \(|\rho(t)|=\operatorname{dist}(t,\mathbb Z)\le |t|\), we may bound the unrounded absolute sum.
After the triangle inequality, dropping the squarefree and coprimality restrictions and putting \(j=n/v\) gives at most \(A_j\) occurrences with \(1/(an)\le1/(acN)\).
Pairing \(|Z_j^{(a)}|/\sqrt j\) with \(\sqrt j A_j\) yields (6), including all earlier divisors and the zero energy case.

### Uniform estimates and the two divisor ranges

I checked [Ked07, Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) in the Spring 2007 original, printed p. 3.
I accept its statement with modulus and residue 1, \(A=3\) and source parameter \(\epsilon=1\), without a proof audit.
The main term gives \(\pi(t)\ll t/\log(2t)\) and hence \(\sum_{p\le t}\log p\ll t\).
In \(\pi(t)/t+\int_2^t\pi(s)\,ds/s^2\), the logarithmic integral contributes \(\log\log t+O(1)\) by integration by parts.
The error contributes \(O(1)\) since \(\int_2^\infty ds/(s\log^3s)<\infty\).
Replacing \(t\) by \(3t\) in the double logarithm allows the reciprocal-prime estimate down to 1.

In (7) nonnegativity permits the full product over primes through \(x\).
The tail at each prime is \(O(p^{-2})\) uniformly because \(e^{1/4}/2<1\).
For \(r\ge2\) the contribution at exponent \(r\) to the prime-power sum is \(O(r e^{r/4}z^{1/r})\).
Summing up to \(\log z/\log 2\) gives the stated squared logarithm times \(z^{1/2+1/(4\log 2)}\), with exponent strictly below one.
In the logarithmically weighted sum one first extracts the exact prime power, uses multiplicativity, then drops the coprimality restriction by positivity.
The inner sum vanishes for \(x/m<2\).
For \(x\ge2\), \(\sqrt x\ll x/\log(2x)\) handles the short range and \(2/\log x\ll1/\log(2x)\) handles the rest.
For \(1\le x<2\) only 1 contributes.
These constants are independent of every cutoff used below.

For \(j\le\sqrt X\), complete additivity gives \(\Omega(jl)=\Omega(j)+\Omega(l)\).
Since \(0<y<1\), the bound in (1) at \(X\) gives the majorant in the draft with loss \(\exp(O_C(V^{3/4}))=B^{O_C(V^{-1/4})}\).
Here \(\log(2X/j)\asymp B\), so the ordinary mean on \(l\) contributes \(B^{y-1}\) after removing \(X/j\).
Squaring and summing with weight \(j\) leaves \(\sum_{j\le\sqrt X}y^{2\Omega(j)}/j\ll B^{y^2}\).
The net exponent is
\[
 y^2+2y-2-2b\log y=f(b)-2Q(b)=-\eta .
\]

For \(j>\sqrt X\) use the total constraint with \(u=\sqrt b\) and the one at \(x=X/j\) with \(v=y/u\).
Both parameters are in \((0,1)\) since \(v^2=y/(1+y)\).
Every prime of \(l\le x\) contributes both weights at its full multiplicity, even if it divides \(j\).
Their product on \(l\) is \(y^{\Omega(l)}\).
Its sum is \(O(xT^{y-1})\) for \(T=\log(2x)\), and the two constraints cost \(B^{-b\log u+o(1)}T^{-b\log v}\), giving (8) even at \(x=1\).

In a bin \(T_0\le T<2T_0\), decreasing the prime cutoff to \(Y_0=e^{T_0}/2\) increases the weight or leaves it unchanged.
For each intersecting dyadic interval \((z/2,z]\), one has \(Y_0\le\sqrt X\le z\le2X\).
The prime sum for the squared weight is
\[
 u^2\log\log(3z)+(y^2-u^2)\log\log(3Y_0)+O(1).
\]
Thus (7) and \(1/j\le2/z\) cost \(O(B^{u^2-1}T_0^{y^2-u^2})\) per interval.
The width in \(\log j\) is at most \(T_0\), giving \(O(1+T_0)=O(T_0)\) intervals, including at the first and truncated last bins.
Since \(jx^2=X^2/j\), the remaining powers after squaring (8) are
\[
 \begin{aligned}
 u^2-1-2b\log u&=-Q(b)=-\eta,\\
 1+y^2-u^2+2(y-1-b\log v)&=y-1-b\log(y/(1+y))=0 .
 \end{aligned}
\]
The \(O(1+V)\) bins and the two allowances together cost \(B^{o(1)}\).
This proves \(\sum jA_j^2\ll X^2 B^{-\eta+o(1)}\).
Taking the square root in (6) costs \(X/(acN)=2/(ac)\) outside the energy and logarithmic factors.
Division by \(\epsilon>0\) gives the count, uniformly in the real list and the positive integer \(a\), with \(c,C\) fixed.

### Mixed powers, signs and constants

The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) agrees with the total natural logarithm in the Task.
I checked the normalization in §1 of arXiv:0905.0604v1 and used the monic root sum, with no division by the degree.
Each required list of distinct powers is a full Galois orbit of algebraic integers of size \(d\).
Its monic minimum has measure \(i\mu\) and house \(H^i\), where \(H=\max|\beta_i|>1\).
Two such minima sharing a root would coincide, contradicting their different houses.
This proves the nonvanishing needed for (9) exactly on the powers in \(\mathcal I\).

Reflection commutes with positive powers and conjugation.
The Gram vectors are \((\rho_0^{k/2}s_{ik}/\sqrt{k})_{k\ge1}\).
Since \(|s_{ik}|\le d\) and \(\rho_0<1\), the logarithmic series can be summed absolutely over all pairs.
Taking real parts yields the sum of \(-\log|1-\rho_0 w\bar z|\).
For \(q=w\bar z\) the squared radial difference is
\[
 |1-\rho_0 q|^2-\rho_0|1-q|^2=(1-\rho_0)(1-\rho_0|q|^2)\ge0 .
\]
On the same side of the circle the normalized original distance is \(|w-z|\), and the squared disk difference is \((1-|w|^2)(1-|z|^2)\ge0\).
On opposite sides the formula is equality by division by the exterior modulus.
This includes circle roots and requires distinctness only of the original powered roots in the distance products.

Each distance costs \(1/(2R)\) from the radial factor.
For \(i=j\) there are \(d(d-1)\) ordered distinct pairs, product of distances \(|\operatorname{disc}P_{[i]}|\), and each positive log modulus occurs \(2(d-1)\) times.
The \(d\) omitted terms cost at most \(d\log(1/(1-\rho_0))\).
For \(i\ne j\) the \(d^2\) pairs give the absolute resultant once, with \(d\) copies of each list's log moduli.
This proves both upper bounds with their stated signs.

The full signed Gram norm squared dominates \(e^{-1}E_a(X)\) since \(R\ge X\).
Bounding it by twice the sum of the two squared group norms leaves only same-sign pairs with coefficient two inside the parentheses in (10).
This gives exactly \(2e\) outside, also when the negative group is empty.
A mixed entry need not be positive and its upper bound cannot be used with a negative coefficient.

For \(R=\max(Ad,X)\), the inverse-radius terms inside (10) total at most \(A^2d^2/(2R)\le Ad/2\).
This is the \(O(Ad)\) cost in line 247.
The diagonal logarithm is separate and costs at most \(Ad\log(2R)\) since \(1-e^{-1/R}\ge1/(2R)\).
The negative logarithms of the absolute nonzero integer invariants can only reduce the bound.
The measure terms cost at most
\[
 [2(d-1)+2(A-1)d]\mu\sum_{i\in\mathcal I}i
 \le 2Ad\,a\mu J(a).
\]
Indeed each index has at most \(A-1\) partners and \(\sum i=a\sum_{\ell\mid r}1/\ell\).
This proves (5), and \(J(a)\le A\) gives the stated simplification for bounded \(\omega(a)\).

### Low frequencies and order indices

I rechecked C0147 v119 (3) at its own scope of arbitrary distinct complex roots.
In its Poisson minorant the terms \(j\le n\) cancel, leaving nonnegative coefficients for \(n>0\) supported through \(d-2\).
The constant term integrates at zero since \(1-f_0=O_d(\rho^{d-1})\).
Poisson extension preserves the integrable boundary inequality.
In the ordered sum the diagonal subtraction uses \(\sum |w_i|^{2n}\le d\).
At a regular \(d\)-gon equality holds, all positive supported sums vanish and the ordered distance product is \(d^d\), giving the constant \(-d\log d\).
With \(q=d-n\ge2\) the last \(\lceil q/2\rceil\) triangular weights carry at least \(q^2/(8d^2)\) of the mass, a fraction increased by the tilt \(\rho^{-j}\).
There \(j-n\ge q/3\), so for \(\rho=e^{-t/n}\), \(1\le t\le2\), the factor \(1-\rho^{2(j-n)}\gg q/d\).
The integration mass \(1/(2n)\) and \(\rho^n\ge e^{-2}\) give \(h_n\gg(q/d)^3/n\).
The distance inequality above therefore gives the stated deficit bound without an additive error.

Here \(k\le X\le d/4\le d-2\) for \(d\ge4\), so removing the weight costs at most \(64/27\) and Cauchy–Schwarz across the \(A\) lists costs \(A\).
No assumption on all further powers is required.
For each \(i\), evaluation of the integral coordinate columns of \(1,\beta_1^i,\ldots,\beta_1^{i(d-1)}\) in the original power basis gives a Vandermonde determinant ratio.
Full degree makes its absolute value the finite index of the two displayed orders.
Squaring gives \(|\operatorname{disc}P_{[i]}|/|\operatorname{disc}P|\), so the change in deficit is
\[
 \Delta_i-\Delta_1=2(d-1)(i-1)\mu-2\log[\mathbb Z[\beta_1]:\mathbb Z[\beta_1^i]] .
\]
The reference \(\Delta_1\) uses \(P\) even if \(1\notin\mathcal I\).
Cyclotomic padding preserves the remainders but need not preserve these degree or disjointness hypotheses.

### The sharpness example and its limit

At \(a=1\), \(Z_j^{(1)}=s_j\).
The squared first weight has multiplicative part \(y^{2\omega_1(j)}\), with value \(y^2\) at primes and 1 at higher powers.
The harmonic estimate gives exponent \(y^2-2b\log(1+y)=-\eta\).
For the squared indicator use \(b^{\omega(j)-bV}\) on \(j\ge cN\).
The ordinary mean for \(b^{\omega(j)}\) gives \(b-1-b\log b=-\eta\) and \(X/(cN)=2/c\).
Twice the product is at most the sum of the squares, proving the energy cost.

For squarefree \(v\mid n\), \(\mu_{\rm M}(v)\lambda(n/v)=\lambda(n)\).
At a prime of exponent \(h\) the two contributions to the first weight sum to
\[
 y^{\mathbf1_{h=1}}+y^{\mathbf1_{h-1=1}}
 =\begin{cases}1+y& h=1,2,\\2&h\ge3.\end{cases}
\]
Thus the full divisor sum already gives magnitude at least \(N\) when \(\omega(n)\ge bV\).
Otherwise \(v=1\) supplies \(N\) from the indicator with the same sign.
This proves \(|g_n|\ge N/n\ge1/2\) before scaling throughout the interval.

Scaling traverses length \(L=4|g_n|\ge2\) in either direction.
The \(\lfloor L\rfloor\) full periods account for at least half the length, and distance at least \(1/5\) occupies \(3/5\) of each.
The probability is therefore at least \(3/10\) per row.
Linearity of expectation gives one common scalar for the prescribed nonnegative weights, with energy increased by a factor at most 16.
The argument makes no simultaneous assertion over different weightings.

In particular, given \(S\subseteq\mathcal R_N(c,C)\) of size \(NB^{-\eta+o(1)}\), its indicator gives at least \(3|S|/10\) large rows and a rounded absolute sum at least \(3|S|/50\).
The upper scale in (4) is at most \(NB^{-\eta+o(1)}\) for this list.
This proves the conditional exponent comparison.
The example supplies no polynomial realization, no integrality of ordinary Euler exponents and no degree-independent conclusion.

For clarity, (1) at \(X\) and (7) for \(b^{\Omega(n)}\) give the **upper** population bound \(XB^{b-1-b\log b+o(1)}\).
The scaling argument cannot give a lower bound for the number of available rows.
BMT21 (2.9) counts up to a cutoff, without the lower endpoint \(cN\).
An unconditional attainment claim needs a separate lower estimate in the required interval with the simultaneous local constraints, or a justified transfer of such a source count.
The [later use in v125](../../claims/Yin_C_G0917_v125.md#tilt) at line 382 treats the size as a separate input to this test.
I make no finding on v125 and use no later claim to prove v123.

Finally \(\sum_n\xi_n g_n\) on the restricted rows sums the selected unrounded magnitudes and dominates the corresponding sum of \(|\theta_n|\).
Interchanging the finite sums gives coefficient \(b_j=\sum_{n\in\mathcal R_N,\,j\mid n}\mu_{\rm M}(n/j)\xi_n/n\) at \(s_j\).
For fixed \(\xi\), the squared dual norm of this functional on the space with squared norm \(\sum_{j\le X}|s_j|^2/j\) is exactly \(\sum_{j\le X}j|b_j|^2\).
This identity supplies no estimate of the other frequencies of the infinite Gram sums.

### Earlier evidence and source completeness

After the direct checks I compared the relevant parts and bindings of [R1522](Yin_R_G1522_v1.md#finding) and [R1693](Yin_R_G1693_v1.md#finding) for integral expansion, [R1703](Yin_R_G1703_v1.md#finding) for ties, [R1709](Yin_R_G1709_v1.md#finding) for the forward divisor identity, [R1551](Yin_R_G1551_v1.md#finding) for the single-list energy and [R1372](Yin_R_G1372_v1.md#finding) for the polygon estimate.
The [C0231 finding in R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) is a self-review.
I checked the order identity directly above.
None of these findings covers the new mixed Gram estimate, the restricted count or this example by inheritance.
I found no unresolved source or applicability issue for the stated scope.
The cited conventions and comparisons import no density theorem, all-power descent, minimum asymptotic or degree-independent conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v123 statement and reduction](../../claims/Yin_C_G0917_v123.md#statement) | Both assertions of (4), threshold count, hypotheses and conclusion of (5), bounded prime support, exact divisor split and (6). |
| [Finding](#finding) | [v123 rows](../../claims/Yin_C_G0917_v123.md#rows) | Parameters, constants, all cutoffs in (1) and the precise BMT21 comparison. |
| [Finding](#finding) | [v123 powers](../../claims/Yin_C_G0917_v123.md#powers) | Whole definitions, (2)–(3), real versus polynomial scope, rational example, ties and torsion. |
| [Finding](#finding) | [v123 means](../../claims/Yin_C_G0917_v123.md#means) | Modulus one, prime estimates, both bounds of (7) and uniform prime-power control. |
| [Finding](#finding) | [v123 divisors](../../claims/Yin_C_G0917_v123.md#divisors) | Small and large ranges, (8), endpoints, dyadic summation, exponents and uniform loss completing (4). |
| [Finding](#finding) | [v123 products](../../claims/Yin_C_G0917_v123.md#products) | All of (9)–(10), signed Gram bound, constants in (5), polygon alternative and order-index formula. |
| [Finding](#finding) | [v123 sharpness](../../claims/Yin_C_G0917_v123.md#sharpness) | Both energy terms, actual inversion, common scalar for each weighting, conditional size comparison and signed dual norm. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007 Theorem 4, p. 3, prime count at modulus one with logarithmic error exponent three at statement scope. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic Mahler measure of monic lists with all multiplicities. |
| [Finding](#finding) | [C0917 v111 conventions](../../claims/Yin_C_G0917_v111.md#statement) | Complete conjugate list, reversal and reflected traces only. |
| [Finding](#finding) | [C0917 v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Ordinary integer Euler transform and the trace identity before specialization. |
| [Finding](#finding) | [C0917 v22 Euler factors](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial removal and uniqueness in each finite degree. |
| [Finding](#finding) | [C0904 v176 recursion](../../claims/Yin_C_G0904_v176.md#integrality) | Constant-one expansion only, with the reversal in v123. |
| [Finding](#finding) | [C0909 v7 coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected list and inverse divisor operators only. |
| [Finding](#finding) | [C0917 v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | Same denominator and remainder in (3), translation by integers and complete cyclotomic factors. |
| [Finding](#finding) | [C0917 v120 linked powers](../../claims/Yin_C_G0917_v120.md#consequences) | Forward identity (3) without corrections, compared with the direct inverse in v123. |
| [Finding](#finding) | [C0917 v32 energy](../../claims/Yin_C_G0917_v32.md#energy) | Ordered-pair smoothing and reflection argument in (8) only. |
| [Finding](#finding) | [C0147 v119 polygon](../../claims/Yin_C_G0147_v119.md#polygon) | Proof of (3) for distinct roots, exact deficit, support and weight through the quarter-degree cutoff. |
| [Finding](#finding) | [C0231 v1 index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Full-degree criterion and monogenic order index in (1)–(3) for each required power only. |
