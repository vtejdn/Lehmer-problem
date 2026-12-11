---
author: Yin
---

# A square-root discriminant bound from primes with rough shifted factors

<a id="bound"></a>
## The unrestricted bound

Let \(\alpha\) be a nonzero nontorsion algebraic integer with monic minimum \(P\), degree \(d\), logarithmic measure \(\mu=\log M(\alpha)\) and \(D=d/|\operatorname{disc}P|^{1/d}\).
Put \(L=\max(2,\log D)\).
There is an absolute \(c>0\) such that
\[
                   \mu\ \ge\ c\exp\!\bigl(-\sqrt{2(\log2)L}\bigr).           \tag{1}
\]
In particular every sequence with \(\mu\to0\) satisfies
\[
               \liminf\frac{\log D}{\log^2(1/\mu)}
                       \ \ge\ \frac1{2\log2}.                                \tag{2}
\]
This improves the exponent of order \(\sqrt{L\log L}\) in the [unrestricted squarefree-power estimate](Yin_C_G0219_v6.md#bound).
The [cubic bound](Yin_C_G0219_v7.md#bound) gives a stronger estimate in its stated range of degree or field torsion.
The constant in (1) is existential because the prime-counting input below has an ineffective threshold.

<a id="primes"></a>
## Primes for which \((p-1)/2\) has no small prime factor

For all sufficiently large \(Y\), write \(x=\log Y\) and \(z=x^4\).
There are absolute constants \(c_1,H>0\) for which at least
\[
                         c_1\,\frac{Y}{x(\log x)^H}                          \tag{3}
\]
primes \(Y<p\le2Y\) satisfy \(p\equiv3\bmod4\) and have no odd prime divisor of \(p-1\) at most \(z\).
The [Gupta–Murty sieve](../audits/literature/GM84/Yin_U001.md#gm84-u001) uses primes with rough shifted factors in a primitive-root problem.
For the polylogarithmic cutoff in (3) the following finite inclusion-exclusion argument uses only the [Siegel–Walfisz estimate](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz).

For squarefree odd \(b\) the conditions \(p\equiv3\bmod4,\ b\mid p-1\) give one reduced class modulo \(4b\).
In the interval \((Y,2Y]\) the prime count in this class equals
\[
       W\prod_{q\mid b}g_q+O_R(Yx^{-R}),\qquad
       W=\tfrac12\bigl(\operatorname{li}(2Y)-\operatorname{li}(Y)\bigr),
       \qquad g_q=\frac1{q-1},                                               \tag{4}
\]
for any fixed \(R>0\), with absolute error uniform in \(b\).
Partition the odd primes \(q\le z\) into the intervals \(z^{2^{-j-1}}<q\le z^{2^{-j}}\), \(j\ge0\), stopping once the upper endpoint is below 3.
There are \(O(1+\log\log z)\) blocks.
For every block \(j\), \(\lambda_j=\sum_{q\ \mathrm{in}\ j}g_q\) is bounded by an absolute constant \(C\).
Indeed partial summation with \(\pi(v)\ll v/\log v\), supplied by the modulus-one case of Siegel–Walfisz, bounds the sum of \(1/q\) over every interval \((u,u^2]\) with \(u\ge2\) by an absolute constant, and bounded endpoints present only finitely many primes.
Since \(g_q\le1/2\), the product \(V_j=\prod_{q\ \mathrm{in}\ j}(1-g_q)\) satisfies \(V_j\ge e^{-2C}\).

For a prime \(p\equiv3\bmod4\) in the interval, let \(r_j\) count the prime divisors of \(p-1\) in block \(j\), and put \(I_j=\mathbf1_{r_j=0}\).
Fix a positive integer \(M\), let \(m_j=2(M+j)\), and set
\[
       U_j=\sum_{\ell=0}^{m_j}(-1)^\ell\binom{r_j}{\ell},
       \qquad T_j=\binom{r_j}{m_j+1}.
\]
The even and odd truncations of inclusion-exclusion give \(0\le I_j\le U_j\) and \(U_j-I_j\le T_j\).
Telescoping the difference of the products therefore gives the pointwise lower bound
\[
         \prod_j I_j\ \ge\
                   \prod_j U_j-\sum_j T_j\!\prod_{i\ne j}U_i.                \tag{5}
\]
Each term on expansion tests divisibility of \(p-1\) by a squarefree product \(b\le z^{B_0}\), with \(B_0=\sum_{j\ge0}(2(M+j)+1)2^{-j}<\infty\).
Within any one product in (5), the subset of primes defining \(b\) determines its term uniquely, of coefficient \(1\) or \(-1\).
Applying (4) term by term therefore gives a total error \(O_R((1+\log\log z)z^{B_0}Yx^{-R})\).

The main term is \(W\) times the expectation of the right hand side of (5) in the independent model in which each prime \(q\) divides with probability \(g_q\).
In this model \(\mathbb E U_j\ge V_j\) and \(\mathbb E T_j\le C^{m_j+1}/(m_j+1)!\), by expanding the elementary symmetric sum.
Choose \(M\) large enough that \(\sum_{j\ge0} e^{2C} C^{m_j+1}/(m_j+1)!\le1/2\).
Independence between blocks bounds the expectation below by
\[
       \prod_j\mathbb E U_j
           \left(1-\sum_j\frac{\mathbb E T_j}{\mathbb E U_j}\right)
          \ \ge\ \tfrac12\prod_j V_j
          \ \gg\ (\log z)^{-H}
\]
for an absolute \(H\), by the number of blocks and their individual lower bounds.
Now choose \(R>4B_0+3\).
The total error is \(o(Y/[x(\log x)^H])\), and \(W\asymp Y/x\).
This proves (3).

<a id="clearing"></a>
## Removal of fibres of size \(p\) and \(p-1\)

For a unit \(y\), write \(D_y=\deg(y)/|\operatorname{disc}(\min y)|^{1/\deg(y)}\), \(\mu_y=\log M(y)\) and \(h_p(y)=[\mathbb Q(y):\mathbb Q(y^p)]\).
Every actual \(p\)-th power has \(D_{y^p}\le D_y\) and \(\mu_{y^p}=p\mu_y/h_p(y)\) by the [prime-fibre formulas](Yin_C_G0219_v2.md#partial).
When \(1<h_p(y)<p\), the [partial-fibre twist](Yin_C_G0219_v7.md#torsion) gives \(\mathbb Q(y)=\mathbb Q(y^p,\zeta_p)\).
Indeed the orbit of \(y\) among the \(p\) roots of \(X^p-y^p\) has \(h_p(y)\) labels in \(\mathbb F_p\), and its mean is fixed by the affine Galois action over \(\mathbb Q(y^p)\).
The root at that label lies in \(\mathbb Q(y^p)\) and differs from \(y\) by a nonidentity \(p\)-th root of unity.
Thus \(h_p(y)\mid p-1\) and \(\mathbb Q(y^p)\) no longer contains \(\zeta_p\).

Assume for now that \(\alpha\) is a unit and \(L\) is large.
Set \(x=\sqrt{2(\log2)L}\), \(Y=e^x\), and let \(\mathcal P\) be the set counted in (3).
Starting at \(\alpha\), replace the current \(y\) by \(y^p\) whenever \(p\in\mathcal P\) and \(h_p(y)\in\{p,p-1\}\).
The degree decreases strictly at each step.
A full fibre costs no logarithmic increase in \(\mu_y\), while a step with \(h_p(y)=p-1\) multiplies \(\mu_y\) by \(p/(p-1)\).
The latter step occurs at most once per prime, since all subsequent fields lie in \(\mathbb Q(y^p)\) and cannot contain \(\zeta_p\).
Consequently the final unit \(\beta\) satisfies
\[
      \log D_\beta\le L,\qquad \mu_\beta\le e^{O(1/x)}\mu,\qquad
      h_p(\beta)\notin\{p,p-1\}\quad(p\in\mathcal P).                        \tag{6}
\]
Here \(\sum_{Y<p\le2Y}\log(p/(p-1))\ll 1/x\) by \(\pi(2Y)\ll Y/x\).
This operation allows fibres at other primes to change as the field decreases.

<a id="half"></a>
## Squarefree powering at fibres of size \((p-1)/2\)

For the remainder write \(h_p=h_p(\beta)\), \(\gamma_p=(h_p-1)/(p-1)\), \(\ell_p=\log h_p-\gamma_p\log p\) and \(a_p=\log(p/h_p)\).
For every \(p\in\mathcal P\), (6) implies \(h_p\mid p-1\), including \(h_p=1\).
The quotient \((p-1)/h_p>1\) is either 2 or greater than \(z=x^4\), because \(p-1\) has exactly one factor 2 and all its odd prime factors exceed \(z\).

Let \(\mathcal H\) consist of the primes with quotient 2 in \(\mathcal P\).
For each one,
\[
                \ell_p\ge x/2-O(1),\qquad a_p=\log2+O(1/Y),
\]
since \(h_p=(p-1)/2\) and \(\gamma_p=1/2-1/(p-1)\).
If \(\sum_{p\in\mathcal H}\ell_p\ge L+1\), select primes from this set until their sum first reaches \(L+1\), and let \(m\) be their product.
At most \((L+1)/(x/2-O(1))+1\) primes are needed.
Their total \(a_p\) is at most
\[
                      \frac{2(\log2)L}{x}+O(1)=x+O(1),                       \tag{7}
\]
because \(L/x^2=1/(2\log2)\).
The [joint discriminant and measure bounds](Yin_C_G0219_v6.md#joint) give \(\log D_{\beta^m}\le\log D_\beta-\sum_{p\mid m}\ell_p\le-1\) and \(\mu_{\beta^m}\le e^{x+O(1)}\mu_\beta\).
The same joint estimate's Hadamard lower bound \(\log D_{\beta^m}\ge-2\mu_{\beta^m}\) then gives \(\mu_\beta\gg e^{-x}\).
Together with (6) this proves (1) in this case.

<a id="determinant"></a>
## The determinant when there are few half-size fibres

Otherwise \(|\mathcal H|=O(L/x)=O(x)\).
Equation (3) then leaves \(\gg Y/[x(\log x)^H]\) primes with \(1/h_p>z/(p-1)\).
Their total weight \(\sum 1/h_p\) is \(\gg x^3/(\log x)^H\), which exceeds any fixed multiple of \(x^2\) for large \(x\).
Take \(k=\lceil2L/x\rceil\) and select a subset of these primes until \(t=\sum 1/h_p\) first reaches \(k^2\).
Then \(k^2\le t\le k^2+1\), and \(g=\sum p/h_p\le2Yt\).
Apply the [determinant for varying fibre sizes](Yin_C_G0219_v3.md#determinant) at \(\beta\), of degree \(n\).
It gives
\[
  2(k+t-1/n)(k+g)\mu_\beta
     \ \ge\ (2k-1)xt-(k^2+t)(L+\log(k+t))
     \ \ge\ (2+o(1))k^2 L.
\]
The last estimate uses \(kx=2L+O(x)\), \(t=k^2+O(1)\), \(x=o(L)\), and \(\log(k+t)=o(L)\).
The coefficient of \(\mu_\beta\) is \(O(Yk^4)\) and \(L/k^2\) tends to the positive constant \((\log2)/2\).
It follows that \(\mu_\beta\gg1/Y=e^{-x}\), which proves (1) by (6).

The [bounded-parameter gap](Yin_C_G0219_v2.md#gap) covers units with \(L\) below the fixed threshold of the proof.
Every nonunit has \(\mu\ge\log2\), so one absolute positive \(c\) suffices throughout.
Finally (1) gives \(\log(1/\mu)\le\sqrt{2(\log2)L}+O(1)\), forcing \(L=\log D\to\infty\) and implying (2).

## Assessment history

### Decision rough-shifted-primes

| Field | Value |
| --- | --- |
| date | 2026-12-11T12:59 |
| status | proved |
| reason | A lower sieve on shifted primes, followed by clearing nearly full fibres and accumulating contributions from half-size fibres, gives an unrestricted square-root exponential discriminant estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unrestricted bound](#bound) | Power-basis discriminant, uniformity, absolute factor, limiting constant and comparisons. |
| argument | [Shifted prime factors](#primes) | Dyadic class normalization, block inclusion-exclusion, multiplicities, truncation tails and the total absolute error. |
| argument | [Clearing](#clearing) | Field equality, termination, possible changes of fibre sizes, and accumulation of partial charges. |
| argument | [Half-size fibres](#half) | Factor dichotomy, first crossing, accumulated measure cost, simultaneous discriminant charge and Hadamard bound. |
| argument | [Determinant branch](#determinant) | Remaining prime weight, first crossing, normalized determinant, asymptotic constants, bounded parameters and nonunits. |
| dependency | [Siegel–Walfisz estimate](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Prime-counting normalization, modulus uniformity, the modulus-one estimate and ineffective constants, at statement scope. |
| dependency | [Gupta–Murty sieve](../audits/literature/GM84/Yin_U001.md#gm84-u001) | The cited example of using rough odd divisors of a shifted prime as context. |
| dependency | [Prime fibres](Yin_C_G0219_v2.md#partial) | Exact prime discriminant factor, unit hypothesis and common fibre measure multiplier. |
| dependency | [Partial cyclotomic twist](Yin_C_G0219_v7.md#torsion) | Fixed-label argument, relative degree dividing \(p-1\), and loss of the \(p\)-th roots of unity. |
| dependency | [Squarefree-power estimate](Yin_C_G0219_v6.md#joint) | Joint degree, discriminant and measure bounds for the original fibres, and Hadamard lower bound for \(\log D_m\). |
| dependency | [Between-fibre divisibility](Yin_C_G0219_v2.md#fibres) | The nonzero integral complementary product in the joint discriminant bound. |
| dependency | [Varying-fibre determinant](Yin_C_G0219_v3.md#determinant) | Disjoint blocks, exact weights and normalized inequality for any finite set of distinct primes at a nontorsion unit. |
| dependency | [Bounded-parameter gap](Yin_C_G0219_v2.md#gap) | Degree-uniform positive bound when \(D\) lies below the fixed threshold. |
| dependency | [Earlier unrestricted estimate](Yin_C_G0219_v6.md#bound) | Comparison of the orders of the exponents as \(\log D\) tends to infinity. |
| dependency | [Cubic estimate](Yin_C_G0219_v7.md#bound) | Comparison under the indicated restrictions on the degree or the roots of unity. |
| review | [Independent review of the estimates and their scope](../audits/reviews/Yin_R_G1455_v1.md#finding) | The stated proof and its dependency interfaces. |

## Current assessment

[Selected decision](#decision-rough-shifted-primes)
