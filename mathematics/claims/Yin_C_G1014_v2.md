---
author: Yin
---

# A common prime average for simultaneous evaluations of an integral multiple

<a id="origin"></a>
## The coefficient loss at the first nonzero restriction

On 31 December 2026 UTC I tested [the independent power substitutions](../strategies/Yin_S_G0078.md#mechanism) for [Sheng Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [single evaluation bound](Yin_C_G1014_v1.md#primes) gives a factor \(p\exp(-pu)\) for a prime \(p\) in each changed coordinate.
Its best value is at most \(1/(\mathrm e u)\).
I retain many primes in the same interval and bound the mean square of the evaluations.
The estimates apply in each embedding to complex coefficient lists.
The arithmetic lower bound will use the integrality of all the lists in one number field.

<a id="statement"></a>
## An estimate uniform in the number of variables

Let \(P\) be the monic minimal polynomial of a nontorsion algebraic unit \(\alpha\) of degree \(d\ge2\).
Suppose \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for every \(n\ge1\).
Write \(\Omega\) for its roots and
\[
            \mu=m(P)=\sum_{\beta\in\Omega}\log^+|\beta|,\qquad
            u=\frac{L\mu}{d},\qquad \log^+ y=\log\max(1,y)
              \quad(y\ge0)
\]
for an integer \(L\ge d\).
Here \(m\) denotes total logarithmic Mahler measure with the [integral normalization](../audits/literature/Den09/Yin_U001.md#mahler-measure) and [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) of [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
Use natural logarithms and let \(\|\cdot\|_1\) denote the sum of absolute coefficients.

There are absolute \(u_0\in(0,1/2),\ c_0,c>0\) with the following property.
Assume
\[
        0<u\le u_0,\qquad \frac Ld\le\frac{c_0}{u\log(1/u)} .
\]
Let \(K\) be any number field with ring of integers \(\mathcal O_K\), and let \(t\ge1\).
For \(0\ne H\in\mathcal O_K[X_1,\ldots,X_t]\) with every separate degree at most \(L-d\), set \(G=H\prod_{i=1}^t P(X_i)\).
The geometric mean over the embeddings \(\sigma:K\to\mathbb C\), with both embeddings of a complex pair counted, satisfies
\[
       \boxed{\quad
       \mathcal L_K(G)=
       \exp\bigl(\mathbb E_\sigma\log\|G^\sigma\|_1\bigr)
                \ \ge\
        \left(\frac{c}{u^{5/4}(\log(1/u))^{1/4}}\right)^t .
       \quad}                                                        \tag{1}
\]
All fields, degrees of the coefficients and numbers of variables are allowed to vary.

In particular for \(d\le L<2d\) and sufficiently small \(\mu\), take a nonzero integral polynomial \(F\) of separate degrees at most \(L\) in \(k\) variables.
Write \(t\ge1\) for the first number of prime replacements giving a nonzero restriction as in [C1014 v1, (1)](Yin_C_G1014_v1.md#statement).
For reciprocal \(P\) under those hypotheses,
\[
       \boxed{\quad
        \left(e^{(k-t)u}\|F\|_1\right)^{1/t}
              \ge \frac{c}{u^{5/4}(\log(1/u))^{1/4}} .
       \quad}                                                        \tag{2}
\]
The right hand side divided by the best single prime factor tends to infinity as \(\mu\to0\).
The result also applies to every one-variable multiple \(G=P H\) as in (1) with \(t=1\), without reciprocity.

<a id="energy"></a>
## Powers of the reflected roots

All implied constants below are absolute.
Write \(N=\lfloor1/u\rfloor\) and let \(\mathcal P\) denote the primes in \([N,2N]\), of cardinality \(q\).
By the [prime estimate of JY22, Theorem 1.1 and its interval consequence](../audits/literature/JY22/readme.md#error),
\[
                         q\gg N/\log N
\]
for large \(N\).
We take \(u_0\) small and then \(c_0\) small enough to have \(L-d\le qd/2\).
By [Vou96, Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) and the [height normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), \(\mu=d h(\alpha)\gg(\log(2d))^{-3}\).
In particular \(N\ll(\log(2d))^3\) and \(N\log(2d)/d\ll1\).

Write \(\ell_\beta=\log|\beta|,\ \omega_\beta=\beta/|\beta|\), and
\[
                 z_\beta=e^{-|\ell_\beta|}\omega_\beta .
\]
For \(1\le n\le L\), we have the uniform bound
\[
            \sum_{j=1}^{4N}
              \left|\mathbb E_{\beta\in\Omega} z_\beta^{nj}\right|^2
                         \ll 1 .                                    \tag{3}
\]
Here and below finite sets carry the uniform probability unless a different distribution is specified.

We give the details to keep the frequency range explicit in the [reflected root estimate](Yin_C_G0904_v271.md#phases).
For \(y_\beta=\beta^n,\ R_\beta=\max(1,|y_\beta|)\), the folded points \(y_\beta/R_\beta^2\) equal \(z_\beta^n\).
The \(y_\beta\) are the distinct conjugates of \(\alpha^n\), whose monic integral polynomial has nonzero integer discriminant.
Indeed its squared Vandermonde product is a symmetric algebraic integer fixed by the Galois group, hence an integer by the [splitting field properties](../audits/literature/Mil22/readme.md#finite-splitting-field) and the rational root test for monic equations.
For \(\beta\ne\gamma\),
\[
        |1-z_\beta^n\overline{z_\gamma^n}|
              \ge |y_\beta-y_\gamma|/(R_\beta R_\gamma).
\]
For two points inside the closed disk this follows from
\(|1-a\overline b|^2-|a-b|^2=(1-|a|^2)(1-|b|^2)\).
For two exterior points apply the same inequality to the folded points.
For one interior and one exterior point the displayed bound is an equality.
With \(r=\exp(-1/(4N))\) use \(|1-rv|^2\ge r|1-v|^2\) for \(|v|\le1\).
Expanding the absolutely convergent logarithm, summing over ordered pairs and using \(\sum_\beta\log R_\beta=n\mu\) gives
\[
 \begin{split}
 \sum_{j\ge1}\frac{r^j}{j}\left|\mathbb E_\beta z_\beta^{nj}\right|^2
 &=-\frac1{d^2}\sum_{\beta,\gamma}
                 \log|1-r z_\beta^n\overline{z_\gamma^n}|\\
 &\le \frac{2n\mu}{d}+\frac1{8N}
                            +\frac{\log(1/(1-r))}{d}.
 \end{split}
\]
The last term accounts for the diagonal.
On \(1\le j\le4N\) the weight is at least \(1/(4\mathrm e N)\).
Since \(Nu\le1\) and \(N\log(2N)/d\ll1\), (3) follows.
The same inequality at \(j=1\) gives
\[
                   |\mathbb E_\beta z_\beta^n|\ll N^{-1/2}.          \tag{4}
\]

<a id="weights"></a>
## Positive kernels and radial weights

For every choice of \(0\le b_\beta\le1\) and fixed \(1\le n\le L\), we have
\[
           \sum_{j=1}^{2N}|\mathbb E_\beta b_\beta z_\beta^{nj}|^2
                         \ll 1 .                                    \tag{5}
\]
To see this use the polynomial in \(v,\overline v\)
\[
      K(v)=1+2\Re\sum_{j=1}^{4N-1}(1-j/(4N))v^j .
\]
It is nonnegative for \(|v|\le1\).
On \(|v|=1\) this is the square \(|\sum_{k=0}^{4N-1}v^k|^2/(4N)\).
For \(v=r_0 e^{i\theta}\), \(0\le r_0<1\), average the boundary expression at \(e^{i(\theta+\phi)}\) against the nonnegative weight
\((1-r_0^2)/|1-r_0 e^{i\phi}|^2\) with probability arclength.
The coefficient of frequency \(j\) in the weight is \(r_0^{|j|}\) by multiplication of geometric series, which gives the formula at \(v\).
Consequently
\[
 \mathbb E_{\beta,\gamma} b_\beta b_\gamma
                  K(z_\beta^n\overline{z_\gamma^n})
       \le \mathbb E_{\beta,\gamma}K(z_\beta^n\overline{z_\gamma^n})
       \ll1
\]
by (3).
Expanding the left side with independent \(\beta,\gamma\), every frequency contributes a nonnegative square with weight at least one for \(1\le j\le2N\) when the two signs are combined.
This proves (5).

For any nonnegative real weights \(\lambda_\beta\), the estimate also gives
\[
           \sum_{N\le j\le2N}
              |\mathbb E_\beta e^{-j\lambda_\beta} z_\beta^{nj}|^2
                        \ll1 .                                      \tag{6}
\]
Indeed
\[
         e^{-j\lambda_\beta}=
              \int_0^\infty j e^{-jy}\mathbf 1_{\{\lambda_\beta\le y\}}\,dy .
\]
The Euclidean norm in \(j\) of the vector under this integral after taking the mean with \(z_\beta^{nj}\) is \(O(2N e^{-Ny})\) by (5).
Integration and the triangle inequality give (6).
This passage lets the relative weight of a root vary with the prime.

<a id="sample"></a>
## A mean square saving in one variable

For \(0\le a\le L\) and \(j\ge1\) define
\[
       D_a(j,\beta)=\beta^{ja}\max(1,|\beta|)^{-jL}.
\]
It has modulus at most one.
If \(a>b\) and \(n=a-b\), then
\[
 D_a(j,\beta)\overline{D_b(j,\beta)}
                   = z_\beta^{nj}e^{-j\lambda_\beta},\qquad
 \lambda_\beta=
 \begin{cases}
  2(L-a)\ell_\beta & \ell_\beta\ge0,\\
  -2b\ell_\beta & \ell_\beta<0 .
 \end{cases}
\]
Both cases have \(0\le\lambda_\beta\le2L|\ell_\beta|\).
The unit condition gives \(\sum_\beta|\ell_\beta|=2\mu\).
For \(j=1\) the off-diagonal means over \(\beta\) thus have modulus at most \(O(N^{-1/2})+4u\) by (4) and \(1-e^{-x}\le x\) for \(x\ge0\).
The diagonal means are at least \(1-4u\) by the same calculation with \(a=b\).

If \(Y(X)=\sum_{a=0}^L c_a X^a\) has complex coefficients and is divisible by \(P\), then
\(\sum_a c_a D_a(1,\beta)=0\) for every \(\beta\).
Expanding the absolute square and taking the mean gives
\[
                   \sum_a |c_a|^2\ll N^{-1/2}\|Y\|_1^2.              \tag{7}
\]
Next use (6) and Cauchy–Schwarz over the primes to bound the absolute value of each off-diagonal mean of \(D_a(p,\beta)\overline{D_b(p,\beta)}\) over \(p\in\mathcal P,\ \beta\in\Omega\) by \(O(q^{-1/2})\).
The diagonal means are at most one.
By (7), with \(\mathbb E_0\) denoting the uniform mean on \(\mathcal P\times\Omega\), this proves
\[
   \left(\mathbb E_0
         |Y(\beta^p)\max(1,|\beta|)^{-pL}|^2\right)^{1/2}
                  \le C q^{-1/4}\|Y\|_1 .                           \tag{8}
\]
Here \(q\le2N\), and the bound is absolute for every complex list in the indicated subspace.

<a id="product"></a>
## The same gain in every coordinate

For \(t\) independent pairs \((p_i,\beta_i)\) sampled as in (8), write
\[
 \mathcal T_t G=
 G(\beta_1^{p_1},\ldots,\beta_t^{p_t})
                   \prod_{i=1}^t\max(1,|\beta_i|)^{-p_i L}.
\]
Under uniform product probability, for any complex \(G\) as in (1) with arbitrary complex cofactor of the same separate degrees,
\[
                     \|\mathcal T_t G\|_2
                         \le (C q^{-1/4})^t\|G\|_1 .                 \tag{9}
\]
Indeed fix the evaluations for the last \(t-1\) variables with their normalizations.
As a polynomial in the first variable the result is still divisible by \(P\).
Writing \(G=\sum_a X_1^a G_a\), apply (8) to obtain the bound
\[
                C q^{-1/4}\sum_a|\mathcal T_{t-1}G_a|
\]
for the conditional square mean to the power \(1/2\).
Each \(G_a\) is divisible by the product of the other \(P(X_i)\).
The triangle inequality in the remaining square mean and induction give (9), since \(\sum_a\|G_a\|_1=\|G\|_1\).
The argument includes zero slices.

<a id="choices"></a>
## A probability supported on nonzero evaluations

Return to integral \(H\).
Pass from \(K\) to a finite splitting field over \(\mathbb Q\) containing \(K\) and \(\Omega\), keeping the notation \(K\).
The geometric mean is unchanged since each embedding extends with the same multiplicity by the [splitting field argument](../audits/literature/Mil22/readme.md#finite-splitting-field).
The sets \(\{\beta^p:\beta\in\Omega\}\) for different primes are disjoint, with \(d\) points each and disjoint from \(\Omega\).
Indeed they are complete conjugate sets by the degree assumption and the sum of the positive logarithms in each is \(p\mu\), distinguishing these orbits, as in [C1014 v1](Yin_C_G1014_v1.md#division).

Choose the pairs \((p_i,\beta_i)\) successively, beginning with the given embedding of \(K\) into \(\mathbb C\).
At each step retain exactly the choices which leave the current specialization of \(H\) nonzero as a polynomial in the remaining variables.
Use the uniform probability on the retained choices at that step.
At most \(L-d\) of the \(qd\) pairs can be excluded.
Indeed at least one coefficient in the other variables is a nonzero polynomial in this variable of degree at most \(L-d\).
Its zeros include all excluded values, which are distinct.
The retained proportion is at least \(1/2\), and every final value of \(G\) in this procedure is nonzero.

Write \(\nu\) for the resulting probability on tuples.
Its density relative to uniform product probability is at most \(2^t\) by multiplying the conditional bounds.
Also for each \(i\),
\[
           \mathbb E_\nu\, p_i L\log^+|\beta_i|
                 \le 4N L\mu/d\le4.                                \tag{10}
\]
Indeed at each step the conditional mean of a nonnegative function is at most twice its unrestricted mean.
This separate bound avoids any exponential factor in the total radial cost.

<a id="lower"></a>
## A lower estimate from all embeddings

At every tuple retained by \(\nu\), the nonzero value \(G(\beta_i^{p_i}:1\le i\le t)\) belongs to \((\prod_i p_i)\mathcal O_K\).
For each \(i\), \(P(\beta_i^{p_i})\equiv P(\beta_i)^{p_i}=0\bmod p_i\mathcal O_K\), and the other factor \(H\) is integral at the tuple.
The product includes every repetition of a prime.
By the [norm calculation](Yin_C_G1014_v1.md#primes), the mean over \(\sigma\) of the logarithm of the absolute value of this conjugated evaluation is at least \(\sum_i\log p_i\ge t\log N\).

For each \(\sigma\) also apply \(\sigma\) to the sampled roots, keeping the primes fixed, to obtain a probability \(\nu_\sigma\).
Since \(\sigma\) permutes \(\Omega\), this probability still has density at most \(2^t\).
The conditional estimate (10) holds for the permuted roots since their unrestricted mean is unchanged.
Consequently
\[
           \mathbb E_\sigma\mathbb E_{\nu_\sigma}
                    \log|\mathcal T_t G^\sigma|
                        \ge t\log N-4t .                            \tag{11}
\]
In this expression the choices for \(G^\sigma\) come by transporting the original choices.
Thus the arithmetic norm is applied to the conjugates of a single nonzero value for each tuple before taking its mean in \(\nu\).

For each \(\sigma\), concavity of the logarithm, the density bound and (9) give
\[
 \mathbb E_{\nu_\sigma}\log|\mathcal T_t G^\sigma|
       \le \tfrac12\log \mathbb E_{\nu_\sigma}|\mathcal T_t G^\sigma|^2
       \le \log\|G^\sigma\|_1+t\log(\sqrt2 C q^{-1/4}).
\]
Average and compare with (11).
We obtain \(\mathcal L_K(G)^{1/t}\gg N q^{1/4}\).
Since \(N\asymp1/u\) and \(q\gg N/\log N\), this proves (1).

<a id="limits"></a>
## Comparison with a single prime

For (2), when \(d\le L<2d\), the size condition on \(L/d\) holds for all sufficiently small \(\mu\) since \(u\le2\mu\).
By [the specialization of the unchanged variables](Yin_C_G1014_v1.md#cost), some \(G\) in (1) with \(t\) variables satisfies
\[
                    \mathcal L_K(G)\le e^{(k-t)u}\|F\|_1 .
\]
Substitution proves (2).
Since \(p\exp(-pu)\le1/(\mathrm e u)\), the gain over the best bound from a single prime per coordinate is at least a constant times \((u\log(1/u))^{-1/4}\).
In particular, on [shrinking strict records](Yin_C_G0933_v35.md#records) even the scalar minimum \(\lambda_L(P)\) must exceed the earlier single prime scale by a diverging factor, uniformly through \(L<2d\).
The argument gives a lower bound for all the allowed polynomials.
It gives no independent upper bound for any of them on a shrinking sequence and does not compare the exact minimum in (2) to \(\lambda_L(P)\) in the remaining cofactor cases.

## Assessment history

### Decision common-prime-average

| Field | Value |
| --- | --- |
| date | 2026-12-31T09:34 |
| status | proved |
| reason | I adopt (1) and (2) after R3088 and R3089. I checked the Fourier weights at the lower end of the prime interval, the use of nonnegativity before masking, the separate mean square argument on each complex slice and the cost of excluding zero values. Transporting the choices to the conjugate lists preserves the norm of the same evaluation at every step. The estimate is uniform in the number of changed variables and in the coefficient field. It supplies no upper bound for a multiple on a shrinking sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1014 v2](#statement) | For a product of the same minimal polynomial in separate variables the geometric mean of the coefficient lengths gains a factor of order at least the fourth root of the number of tested primes per slot over the single prime scale. The bound also applies at the first nonzero restriction. |
| argument | [Reflected powers](#energy) | An interval of Fourier frequencies with bounded total square sum. |
| argument | [Radial weights](#weights) | Nonnegative kernel for fixed masks and integration of the variable masks. |
| argument | [Prime sample](#sample) | Saving from divisibility over the complex numbers and the prime average. |
| argument | [Several slots](#product) | Square mean bound by iteration over coefficient slices. |
| argument | [Choices avoiding zero](#choices) | Conditional probabilities and radial cost. |
| argument | [All embeddings](#lower) | Transport of the choices, norm and logarithmic mean. |
| argument | [First restriction](#limits) | Comparison with the scalar prime bound and scope. |
| dependency | [C1014 v1](Yin_C_G1014_v1.md#statement) | Parameters and the first nonzero restriction. |
| dependency | [C1014 v1](Yin_C_G1014_v1.md#primes) | Product divisibility and norm. |
| dependency | [C1014 v1](Yin_C_G1014_v1.md#division) | Conjugate sets of powers. |
| dependency | [C1014 v1](Yin_C_G1014_v1.md#cost) | Specializing the unchanged coordinates. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Torus convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | One-variable convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula. |
| dependency | [JY22](../audits/literature/JY22/readme.md#error) | Number of primes in the interval. |
| dependency | [Vou96](../audits/literature/Vou96/Yin_U001.md#height) | Height lower bound. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and absolute height. |
| dependency | [C904 v271](Yin_C_G0904_v271.md#phases) | Reflection and the logarithmic series estimate. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Conjugates and extensions of embeddings. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record hypotheses. |
| review | [R3088](../audits/reviews/Yin_R_G3088_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3089](../audits/reviews/Yin_R_G3089_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-common-prime-average)
