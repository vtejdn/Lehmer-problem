---
author: Yin
---

# Uniform logarithmic means for monomials involving three or more inverse pairs

<a id="statement"></a>
## No bound on the number of exponents

On 29 December 2026 UTC I investigated [the monomial tests](../strategies/Yin_S_G0060.md#tests) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The delegate studying [averaged product inequalities](Yin_C_G0983_v3.md#statement) suggested using three random positions for short monomials and many independent signs for longer ones.
Here the set of angles is fixed.
I use its individual Fourier sums and separation bounds, allowing a different separation estimate beyond a specified range.

Take \(d=2b\to\infty\), \(x_0=e^\sigma\) with \(s/2\le\sigma\le 2s\) for fixed \(0<s<1\), and \(x_1,\ldots,x_{b-1}\) on the unit circle.
Assume, for fixed \(C\),
\[
 \max_{1\le k\le d^{1000}}\left|\sum_{j=1}^{b-1}x_j^k\right|
                      \le C\sqrt d(\log d)^2.                                      \tag{1}
\]
For \(v\in\mathbb Z^{b-1}\setminus\{0\}\) put \(r=\#\{j:v_j\ne0\}\), \(A=\|v\|_\infty\), \(X^v=\prod_{j=1}^{b-1}x_j^{v_j}\).
Require
\[
 -\log|1-X^v|\le
 \begin{cases}
  12 r\log(d A),& A\le\exp(d^4),\\
  \exp(d^3)\log(d A),& A>\exp(d^4).
 \end{cases}                                                                        \tag{2}
\]
For example [the clustered list](Yin_C_G0984_v3.md#statement) satisfies both hypotheses.

Let \(\pi\) be a uniform permutation of \(0,\ldots,b-1\) and \(\varepsilon_i\) independent fair signs independent of \(\pi\).
For a nonzero vector \(a\in\mathbb Z^b\) and the [ordinary cyclotomic polynomial](Yin_C_G0975_v2.md#integer) of any order \(m\ge1\) put
\[
 Y=\prod_{i=0}^{b-1}x_{\pi(i)}^{\varepsilon_i a_i},\qquad
 R=\#\{i:a_i\ne0\},\qquad Q=m\|a\|_\infty,\qquad
 H=\frac{\sigma\varphi(m)}d\sum_i|a_i|.
\]
Uniformly over these vectors and orders, one has
\[
  \mathbb E\log|\Phi_m(Y)|=(1+o(1))H
      \qquad\text{if } R\ge3\ \text{or}\ Q>d^{40}.                                 \tag{3}
\]
In particular this holds when every position occurs.
The two-coordinate correlations at bounded powers and the linear means at low orders are separate conditions.

<a id="large"></a>
## Large exponents or orders

One has \(\mathbb E\log^+|Y|=\sigma\sum_i|a_i|/d\), by the uniform position and sign at which the real representative is used.
Put \(\rho=\exp(-|\log|Y||)\) and \(Z=Y/|Y|\).
By factoring \(Y^v-1\) for the positive divisors \(v\) of \(m\) and [Möbius inversion](Yin_C_G0910_v13.md#notation),
\[
 \log|\Phi_m(Y)|-\varphi(m)\log^+|Y|
          =\sum_{v\mid m}\mu_{\rm ar}(m/v)\log|1-\rho^v Z^v| .                    \tag{4}
\]
Taking out the larger modulus may invert the phase, which preserves the absolute distance to one.
No zero occurs by (2) when \(\rho=1\).

If \(Q>d^{40}\), each absolute logarithm on the right is \(O_s(1)\) when \(\rho<1\), since then \(\rho\le e^{-s/2}\).
When \(\rho=1\), (2) bounds it by \(O(R\log(dQ))\) for \(Q\le\exp(d^4)\) and \(O(\exp(d^3)\log(dQ))\) beyond.
In either case multiplication by the divisor count \(\tau(m)\) gives \(o(H)\) uniformly.
Indeed by [the divisor estimates](Yin_C_G0910_v13.md#identities)
\[
 \frac{H}{\tau(m)}\ge\frac{s Q}{2d\,\tau(m)^2}\gg_s Q^{9/10}/d,
\]
and \(R\le b\).
This proves (3) in the large range.

<a id="moments"></a>
## Three random labels and long lists of signs

Now suppose \(Q\le d^{40}\) and \(R\ge3\).
Condition on the index \(J=\pi^{-1}(0)\) assigned to the real representative.
The value of \(\rho\) is fixed by \(J\), including when \(a_J=0\).
For \(v\mid m\), \(1\le k\le d^{100}\) we claim
\[
        \mathbb E_J\left|\mathbb E(Z^{vk}\mid J)\right|
                       \ll_C d^{-3/2}(\log d)^6 .                                    \tag{5}
\]
Averaging over the signs on the remaining occupied positions replaces each factor by a cosine of frequency \(vk|a_i|\) on its assigned point.
Even twice this frequency lies within the range of (1).

Suppose first \(R\le 200\log d\).
When \(a_J=0\), expose all remaining assignments except those at three specified occupied positions, keeping unoccupied positions unassigned too.
These three sample distinct points from a pool of \(b-O(\log d)\) circle positions.
For each of the three cosine functions the sum over the pool is \(O_C(\sqrt d(\log d)^2)\) by (1).
The sum of their products over all ordered triples allowing repetition factors into three such sums.
Each constraint equating two indices contributes at most \(O_C(d^{3/2}(\log d)^2)\) in absolute value, using the remaining sum, and a triple coincidence costs at most \(b\).
Inclusion and exclusion followed by division by the number of ordered distinct triples gives the right side of (5).
If \(a_J\ne0\), use two specified remaining positions, obtaining \(O_C(d^{-1}(\log d)^4)\) by the same subtraction of coincidences.
This case has probability \(R/b\), giving (5) in the short range.

If \(R>200\log d\), retain the absolute cosines on \(\lfloor100\log d\rfloor\) occupied circle positions and bound the others by one.
Expose the retained positions in order.
At each step the mean squared cosine among the available labels is \(1/2+o(1)\), by the double-angle formula, (1) and the loss of only \(O(\log d)\) labels.
The conditional mean absolute cosine is therefore at most \(4/5\) for large \(d\).
Multiplication of these bounds by successive conditioning gives \(O(d^{-20})\), proving (5).

<a id="singularity"></a>
## Passing from powers to the logarithm

Fix \(v\mid m\).
Set \(\delta=d^{-12}\).
Using (5) in the absolutely convergent logarithm series gives
\[
  \left|\mathbb E\log|1-(1-\delta)\rho^v Z^v|\right|
                      \ll_C d^{-3/2}(\log d)^7 .
\]
Indeed each radial coefficient is constant given \(J\), the harmonic sum through \(d^{100}\) is \(O(\log d)\), and the rest is negligible by geometric decay.
This is the [radial series calculation](Yin_C_G0910_v13.md#identities) with radius strictly below one.

Removing \(1-\delta\) costs \(O_s(d^{-6})\) when \(\rho<1\) or \(|1-Z^v|>d^{-6}\), since then the original modulus is bounded below by \(1-e^{-s/2}\) or \(d^{-6}\) in the respective cases with \(\rho<1\) or \(\rho=1\).
To bound the other probability let \(K=\lfloor d^6/4\rfloor\).
On \(|1-Z^v|\le d^{-6}\) one has
\[
      \left|\frac1K\sum_{j=0}^{K-1} Z^{vj}\right|\ge\frac34
\]
by comparison with one termwise.
By expansion and (5) the expectation of the square is at most \(1/K+O_C(d^{-3/2}(\log d)^6)\).
On the exceptional set with \(\rho=1\) the original absolute logarithm is \(O(R\log d)\) by (2), and the regularized one is \(O(\log d)\).
Thus each expected logarithm on the right of (4) has absolute value at most \(O_{s,C}(R d^{-3/2}(\log d)^7)\).
This times \(\tau(m)\) is \(o(H)\) since \(H\ge sR\varphi(m)/(2d)\) and \(\tau(m)/\varphi(m)\) is bounded by the same divisor estimates.
This proves (3).

## Assessment history

### Decision monomials

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:19 |
| status | proved |
| reason | I accept the estimate and its application to the list selected in version 3. Conditioning on the real label and the separation estimates control the logarithmic singularity in both support ranges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both hypotheses, clustered example, normalization and full uniform range of (3). |
| argument | [Large parameters](#large) | Real label, inversion, nonvanishing and both separation regimes in (4). |
| argument | [Moments](#moments) | Both support ranges, conditional sampling, sign averages and frequency limits in (5). |
| argument | [Singularity](#singularity) | Radial cutoff, series tail, exceptional probability and uniform relative error. |
| support | [Random lists](Yin_C_G0983_v3.md#statement) | Comparison with averaging over the list only. |
| dependency | [Clustered lists](Yin_C_G0984_v3.md#statement) | Parameters and implications of (1) and (2) for the fixed-list example. |
| dependency | [Sampling](Yin_C_G0984_v3.md#sample) | Conditional density, union bounds and concentration for those two estimates. |
| dependency | [Density](Yin_C_G0984_v2.md#statement) | Evenness, uniform bounds, admissible cell sizes and individual coefficients in (1). |
| support | [Cyclotomic product](Yin_C_G0975_v2.md#integer) | Definition and monic specialization only. |
| dependency | [Circle kernels](Yin_C_G0910_v13.md#notation) | Möbius indexing and exact orders, with pointwise validity checked here. |
| dependency | [Identities](Yin_C_G0910_v13.md#identities) | Interior radial series and the two divisor estimates. |
| dependency | [Divisor count](Yin_C_G0147_v7.md#sampling) | Prime factor estimate for positive integers with exponent \(1/20\). |
| review | [R2709](../audits/reviews/Yin_R_G2709_v1.md#finding) | Independent check of all regimes and of the two sampling bounds needed for the example. |

## Current assessment

[Selected decision](#decision-monomials)
