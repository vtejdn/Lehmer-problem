---
author: Yin
---

# The denominator of a single weighted power sum on a shrinking record

<a id="origin"></a>
## Which restrictions follow from just one moment?

On 1 January 2027 UTC I proposed the two conjugate differences and the estimate using vacant inverse pairs as a strategy delegate for Sheng Yin in [S104](../strategies/Yin_S_G0104.md#moments).
I developed this candidate proof in the subsequent assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher identified the earlier obstruction for the complete sequence and proposed passing to commutators to fix the additional roots of unity.

For the full sequence one can use the [rank-one case of C904 v288](Yin_C_G0904_v288.md#corollary) by projecting onto the vector of square roots of the weights.
At every embedding these square roots are real and their squares sum to one.
The [finite coefficient calculation](Yin_C_G0904_v331.md#moments) relates the joint denominator of the moments at unit nodes to the numerator of the corresponding partial fractions.
For distinct algebraic units \(z\) with weights \(p_z\) as below, put \(Q(T)=\prod_z(T-z)\) and \(R(T)=\sum_z p_z Q(T)/(T-z)\).
The [determinant expansion at rank one](Yin_C_G0904_v288.md#phase) gives
\[
           Q+(1-Y)\sum_z p_z z\frac{Q}{T-z}
           =Q+(1-Y)(TR-Q)=TR+Y(Q-TR),
\]
using \(\sum_z p_z=1\).
Its maximum coefficient modulus at each finite prime is that of \(R\), since \(Q\) is monic integral and \(R\) is monic.
With at least two distinct nodes of positive weight the projection couples each record root to another node.
The [bound with arbitrary additional roots of unity](Yin_C_G0904_v288.md#unrestricted) thus gives a positive finite cost for the sequence.
Here the denominator belongs to one prescribed moment, with no arithmetic assumption on any other moment.
The [interval argument of C1039 v4](Yin_C_G1039_v4.md#statement) concerns positive measures on real intervals.
We use the action of complex conjugation when at least one trace is nonreal.

<a id="statement"></a>
## Constancy of the weights and a sharp estimate on small supports

Use natural logarithms and put \(\log^+t=\log\max(1,t)\) for \(t\ge0\).
For a nonzero polynomial \(f(X)=a\prod_i(X-z_i)\) use total logarithmic Mahler measure
\[
             m(f)=\log|a|+\sum_i\log^+|z_i|
\]
with multiplicities.
This uses the [integral normalization of Den09 v1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001).

Take any shrinking sequence of monic [strict records](Yin_C_G0933_v35.md#records) \(P\in\mathbb Z[X]\) of degree \(d\).
Thus \(\mu=m(P)>0\) is the smallest positive measure through degree \(d\) and is strictly smaller than the minimum through degree \(d-1\).
We assume \(\mu\to0\).
Work on the tail where \(d\to\infty\), \(P\) is irreducible and reciprocal with constant term one and every positive power of each root has degree \(d\).
The root set \(\Omega\) consists of distinct nontorsion units.
Assume for each record under consideration that some \(x\in\Omega\) has \(x+x^{-1}\notin\mathbb R\).

Use the [canonical blocks](Yin_C_G0345_v270.md#statement) of inverse pairs \(\{x,x^{-1}\}\) and the [two alternatives for the roots](Yin_C_G0345_v274.md#statement).
There are \(u\) blocks of \(b=d/(2u)\) pairs, with \(b\ge d^{2/3}\) eventually by [C995 v1](Yin_C_G0995_v1.md#actions).
We take \(b\ge9\).
In the oriented case let \(\mathcal B\) consist of the two canonical halves of each block, each half containing one root from every pair of its block.
In the case of independent even inversions let \(\mathcal B\) consist of the full sets of \(2b\) roots over the respective blocks.

Take a nonempty \(S\subseteq\Omega\) of size \(k\) and any finite set \(Z\) of roots of unity, possibly empty.
Assume \(k+|Z|\ge2\).
Give the points of \(S\) weights \(w_x\) and the points of \(Z\) weights \(a_\zeta\), all algebraic and strictly positive at every embedding, with sum one.
Extend \(w\) by zero to the rest of \(\Omega\).
Write
\[
       W=\sum_{x\in S}w_x,\qquad
       b_n=\sum_{x\in S} w_x x^n+\sum_{\zeta\in Z}a_\zeta\zeta^n
                  \qquad(n\ge1).
\]
There is no bound on the number or orders of the additional roots of unity, and their powers may coincide.

Take a finite Galois extension \(K/\mathbb Q\) in \(\mathbb C\) containing \(\Omega\), \(Z\) and all the weights.
Write \(D=[K:\mathbb Q]\) and take the uniform mean \(\mathbb E_\sigma\) over all \(D\) embeddings, counting both members of each complex pair.
At a finite prime \(v\) use the [integer order convention of BGH21 v5, §2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization) and put
\[
 |z|_v=(\mathrm N v)^{-\operatorname{ord}_v(z)}\quad(z\ne0),
 \qquad |0|_v=0,\qquad
 h_{\mathrm{fin}}(z)=\frac1D\sum_{v\ \mathrm{finite}}\log^+|z|_v.
\]
The quantity \(h_{\mathrm{fin}}(z)\) is the logarithmic norm of the denominator ideal divided by \(D\).
It vanishes exactly for algebraic integers.
Set
\[
       L=\mathbb E_\sigma\log\frac1{\sigma W}\ge0,\qquad
       \lambda_n=\frac{\log b}{b-1}+\frac{2n\mu}{d}.
\]
The [product formula and extension rules](Yin_C_G0904_v313.md#places) make the means and normalized finite sums independent of the chosen field.
We use the cited source checks at their recorded scopes.

**One moment.**
Eventually, uniformly for \(1\le n\le d\), if \(b_n\) is an algebraic integer then \(w\) is constant on every member of \(\mathcal B\).
Consequently \(S\) is a union of those sets, so \(b\mid k\) in the oriented case and \(2b\mid k\) in the inversion case.
More precisely, if constancy fails, then
\[
     18 h_{\mathrm{fin}}(b_n)+9\lambda_n
                         \ \ge\ \log(3\sqrt3/2).                       \tag{1}
\]

**Small supports.**
Fix \(0<\varepsilon<1\).
On a sufficiently late tail depending on \(\varepsilon\), uniformly for \(k\le(1-\varepsilon)b\) and \(1\le n\le\sqrt d\), one has
\[
 \boxed{\quad h_{\mathrm{fin}}(b_n)
       \ge \log k+(1-C_\varepsilon b^{-1/4})L
                    - C_\varepsilon\left(\frac{\log b}{b^{1/4}}+\mu\right).\quad} \tag{2}
\]
Here \(C_\varepsilon>0\) depends only on \(\varepsilon\).
In particular the lower bound is \(\log k-o(1)\) even with arbitrary additional torsion mass.
For \(W=1\) equal weights attain this bound up to \(o(1)\).
For \(W=1/t\) with any fixed integer \(t\ge2\) the corresponding sharp bound is \(\log(kt)-o(1)\).
All estimates allow the fields, supports, weights and index to vary along the sequence.

<a id="lifts"></a>
## Permutations fixing the weights and the roots of unity

Put \(G=\operatorname{Gal}(K/\mathbb Q)\), let \(c\) be complex conjugation on \(K\), and set
\[
           H=\langle gcg^{-1}\mid g\in G\rangle,\qquad N=[H,H].
\]
Both groups are normal in \(G\).
Each weight is fixed by \(H\), since \(g^{-1}\) sends it to a real number fixed by \(c\) for every \(g\in G\).
On the cyclic group generated by \(Z\) each element of \(G\) acts by a power prime to the group order.
These actions commute, so \(N\) fixes every element of \(Z\).

The image of \(G\) on the roots is the full rational splitting group.
Indeed each automorphism of the splitting field extends to \(K\) by adjoining generators successively, choosing a root of the transported minimum at each step in the algebraic closure.
Normality over \(\mathbb Q\) puts the image back in \(K\).
We use the [finite splitting field conventions of Mil22, Chapter 3, pp. 42–46](../audits/literature/Mil22/readme.md#finite-splitting-field).
Distinct roots have nontorsion quotient by retention of degree under powers.
Thus the [label action in C345 v270](Yin_C_G0345_v270.md#partition) applies to the actual inverse pairs at measure ceiling one.

A nonreal trace means \(c\) moves a pair, since the two members of a pair are exactly the roots of the quadratic with that trace and constant term one.
As in [C926 v42](Yin_C_G0926_v42.md#labels), the image of \(H\) on pairs is a nontrivial normal subgroup, hence contains the unique minimal nontrivial normal subgroup
\[
                         \Delta=\prod_I A_I
\]
where \(A_I\) is the alternating group on block \(I\) fixing all other labels.
The image of \(N\) still contains \(\Delta\).
Indeed each \(A_I\) is perfect, since commutators of \((i\,j)(p\,q)\) and \((i\,l)(p\,q)\) on five distinct labels give three-cycles, and these generate \(A_I\).
Taking commutators of lifts in \(H\) gives the assertion.

Choose representatives \(x_i\) of the labels in each block, using one canonical half in the oriented case.
We need every even permutation of one block acting on \(x_i\) and \(x_i^{-1}\) in parallel and fixing all other roots.
We give the [supported lift calculation](Yin_C_G0995_v1.md#actions) inside the image of \(N\).
Lift a three-cycle confined to a block to \(h\in N\).
On roots \(h^3\) only interchanges members of pairs, so \(h^6\) acts trivially.
Thus \(h^4\) induces the original three-cycle, fixes every root outside its three pairs and acts on roots with order three.
In the [oriented case](Yin_C_G0345_v274.md#cycles) it preserves both halves, since it preserves the block and fixes the roots over unused labels in it.

In the inversion case take a label \(i\) sent to \(j\) by that cycle and another label \(p\) of the block outside the cycle.
There is \(g\in G\) acting on roots by the two flips at \(i,p\).
The commutator \(h^4 g h^{-4}g^{-1}\) lies in \(N\) by normality and flips exactly \(i,j\) on the roots.
This gives every double flip in the block.
The signs along the three-cycle of \(h^4\) have product one by its order on roots, so composing with an even set of flips at the images removes all reversals.
This works for any initial choice of representatives.
Products of the resulting lifts give the required permutations, all fixing the weights and the additional torsion points.

<a id="distances"></a>
## The mean logarithm of one difference

For a fixed choice of representatives on one block put \(y_i=x_i^n\).
The \(y_i\) are distinct units.
For \(i\ne j\) in this block,
\[
                 0\le \mathbb E_\sigma\log|\sigma(y_i-y_j)|
                                    \le \lambda_n.                    \tag{3}
\]
The lower bound follows from the nonzero integer norm.
The mean is the same for every ordered pair of distinct indices, since a permutation carrying one pair of indices to another can be made even by exchanging two unused labels.
The [lifts](#lifts) realize the resulting even permutation, and composing the embeddings with any one lift preserves their uniform distribution.

For the upper bound apply the [Vandermonde identity of C917 v80](Yin_C_G0917_v80.md#determinant) to the rows \((1,\sigma y_i,\ldots,(\sigma y_i)^{b-1})\).
The row Gram matrix is positive definite since the nodes are distinct.
By the [diagonal case of Nay18, Theorem 1.1](../audits/literature/Nay18/readme.md#edition), its determinant is at most the product of its diagonal entries.
Taking square roots bounds the absolute Vandermonde determinant by the product of the row norms.
Each norm is at most \(\sqrt b\max(1,|\sigma y_i|)^{b-1}\).
Transitivity gives \(\mathbb E_\sigma\log^+|\sigma y_i|=n\mu/d\).
Taking mean logarithms bounds the sum over unordered pairs by
\[
                  \frac b2\log b+b(b-1)\frac{n\mu}{d}.
\]
Division by \(\binom b2\) gives (3).
In particular \(\sup_{1\le n\le d}\lambda_n\to0\).

<a id="differences"></a>
## Isolating two weight differences

Fix distinct labels \(i,j\) of one block and choose four more distinct labels \(p,q,r,s\) of that block.
Write \(\pi,\tau\in N\) for lifts acting in parallel by \((i\,j)(p\,q)\) and \((i\,r\,s)\) respectively.
Put
\[
            \beta=b_n,\qquad
            a=w_{x_i}-w_{x_j},\qquad a'=w_{x_i^{-1}}-w_{x_j^{-1}} .
\]
The difference \((1-\pi)\beta\) contains terms only from the two exchanged pairs of labels, since \(\pi\) fixes all weights and the points in \(Z\).
Subtracting its image by \(\tau\) or \(\tau^2\) removes the terms at \(p,q\) and those involving \(y_j,y_j^{-1}\).
We obtain
\[
 \begin{aligned}
     B_r&=(1-\tau)(1-\pi)\beta,\qquad
     B_s=(1-\tau^2)(1-\pi)\beta,\\
     B_l&=a(y_i-y_l)+a'(y_i^{-1}-y_l^{-1})\qquad(l=r,s).
 \end{aligned}
\]
The determinant of these two equations is
\[
       D_0=\frac{(y_i-y_r)(y_i-y_s)(y_s-y_r)}{y_i y_r y_s}\ne0 .
\]
It is integral and \(\mathbb E_\sigma\log|\sigma D_0|\le3\lambda_n\) by (3) and the unit norms.

For either \(\delta=a\) or \(\delta=a'\), the adjugate expresses \(D_0\delta\) as an \(\mathcal O_K\)-linear combination of \(B_r,B_s\).
Together these use the six images \(\tau^j\pi^e\beta\) with \(0\le j\le2\) and \(0\le e\le1\).
At a finite prime \(v\) put \(M_v=\max(1,\max_{j,e}|\tau^j\pi^e\beta|_v)\).
The ultrametric inequality gives \(|D_0\delta|_v\le M_v\) and hence
\[
    |D_0^3\delta(1-\delta^2)|_v
      = |D_0^2(D_0\delta)-(D_0\delta)^3|_v\le M_v^3.
\]
Each automorphism permutes the finite primes preserving their norms, so \(D^{-1}\sum_v\log M_v\le6h_{\mathrm{fin}}(\beta)\).

All the weights sum to one at each embedding, with at least two strictly positive.
For \(\delta\ne0\) every \(\sigma\delta\) lies in \((-1,1)\setminus\{0\}\).
In particular \(D_0^3\delta(1-\delta^2)\ne0\).
The maximum of \(|t(1-t^2)|\) on \([-1,1]\) is \(2/(3\sqrt3)\), attained at \(t=\pm1/\sqrt3\).
The product formula now gives
\[
 -18 h_{\mathrm{fin}}(\beta)
 \le \mathbb E_\sigma\log|\sigma(D_0^3\delta(1-\delta^2))|
 \le 9\lambda_n+\log\frac{2}{3\sqrt3}.
\]
This proves (1) for every nonzero difference tested.

When all these differences vanish, the weights are constant separately on the chosen representatives and on their inverses in each block.
In the inversion case we can repeat the test after reversing the choice at just one label.
The unchanged representatives then force its two weights to agree.
This proves (1) whenever constancy on \(\mathcal B\) fails.
For integral \(\beta\) the left side of (1) is \(9\lambda_n\), which tends uniformly to zero.
Thus \(w\) must eventually be constant on every member of \(\mathcal B\), so its support is a union of those sets.

<a id="vacancies"></a>
## Moving one occupied pair through vacant labels

For each embedding the arithmetic and geometric means of the \(k\) positive record weights give
\[
           \frac1k\sum_{x\in S}\log(\sigma w_x)
                               \le \log(\sigma W)-\log k .
\]
Average first and choose one \(x\in S\) for which \(w=w_x\) satisfies
\[
        h_{\mathrm{fin}}(w)\ge-\mathbb E_\sigma\log(\sigma w)
                                    \ge\log k+L .                      \tag{4}
\]
The first inequality uses the product formula.
The same \(x\) will be used at every finite prime.

Call a label vacant if neither member is in \(S\).
In the block containing \(x\) choose representatives with \(x_i=x\), taking its own canonical half when there is an orientation.
Let \(I_0\) consist of \(i\) and every vacant label in the block.
Its size \(m_0\) is at least \(b-k+1\ge\varepsilon b+1\).
Since \(\varepsilon\) is fixed, eventually \(m_0\ge3\).
For \(j\in I_0\setminus\{i\}\) a three-cycle on \(I_0\) sends \(i\) to \(j\).
Use the identity for \(j=i\).
The [lifts fixing torsion](#lifts) give conjugates of \(\beta\) of the form
\[
       \beta_j=C+w y_j+w' y_j^{-1},\qquad
       w'=w_{x^{-1}},\qquad C=\beta-wy_i-w'y_i^{-1}.
\]
Indeed all other occupied labels are fixed, including their two roots, and every torsion term is fixed.
This argument permits \(w'=0\) and also covers both members of a pair in \(S\).

Fix an integer \(3\le r\le m_0\).
For each finite prime \(v\) order these \(m_0\) images by increasing \(\log^+|\beta_j|_v\), and write \(t_v\) for the \(r\)-th value.
We adapt the [averaging over Vandermonde determinants in C1016 v2](Yin_C_G1016_v2.md#content).
For any three indices among the first \(r\), the evaluation of
\[
                        wT^2+CT+w'
\]
at the corresponding units \(y_j\) gives \(y_j\beta_j\), of modulus at most \(\exp(t_v)\).
The \(3\times3\) evaluation matrix has integral entries, so multiplying by its adjugate bounds the modulus of its determinant times \(w\) by \(\exp(t_v)\).
For distinct indices let \(d_v(j,l)=-\log|y_j-y_l|_v\ge0\).
Taking logarithms, \(\log^+|w|_v\) is at most \(t_v\) plus the sum of \(d_v(j,l)\) over the three unordered pairs.
The right side is nonnegative, which justifies taking the positive part on the left.
Each unordered pair among the first \(r\) occurs in a fraction \(3/\binom r2\) of the triples.
Averaging and enlarging to all pairs in \(I_0\) gives
\[
           t_v\ge\log^+|w|_v-
                \frac{3}{\binom r2}\sum_{\{j,l\}\subset I_0}d_v(j,l).
\]
The sum runs over the two-element subsets of \(I_0\).
At least \(m_0-r+1\) of the local values are at least \(t_v\).
Each \(\beta_j\) has finite height \(h_{\mathrm{fin}}(\beta)\) by conjugacy, even if some of these images coincide.
Averaging over the indices before summing over primes gives
\[
 \begin{aligned}
 h_{\mathrm{fin}}(\beta)
 &=\frac{1}{m_0 D}\sum_v\sum_{j\in I_0}\log^+|\beta_j|_v\\
 &\ge\left(1-\frac{r-1}{m_0}\right)(\log k+L)
                -3\frac{\binom{m_0}2}{\binom r2}\lambda_n .
 \end{aligned}                                                        \tag{5}
\]
Indeed \(D^{-1}\sum_v d_v(j,l)=\mathbb E_\sigma\log|\sigma(y_j-y_l)|\) by the product formula, so (3) bounds each such sum.
We used (4) and replaced the factor \(1-(r-1)/m_0\) on the subtracted term by one.

Take \(r=\lceil m_0^{3/4}\rceil\).
Then \((r-1)/m_0\le(\varepsilon b)^{-1/4}\) and \(\binom{m_0}2/\binom r2\ll\sqrt b\).
For \(n\le\sqrt d\) one has \(\sqrt b\,n\mu/d\le\mu\) since \(b\le d\).
Using \(\log k\le\log b\) proves (2).

<a id="limits"></a>
## Sharpness and the need for the hypotheses

For an integer \(t\ge1\) set \(w_x=1/(kt)\) on \(S\).
When \(t=1\) take no other nodes and \(k\ge2\).
When \(t>1\) give the additional point \(1\) mass \(1-1/t\).
Then \(W=1/t\), \(L=\log t\) and
\[
                        kt\,b_n=\sum_{x\in S}x^n+k(t-1)
\]
is integral.
Thus \(h_{\mathrm{fin}}(b_n)\le\log(kt)\) by the product formula for the rational integer \(kt\).
This proves the stated sharpness in the range of (2) along any such sequence of records.
If \(L\) grows, the error \(C_\varepsilon b^{-1/4}L\) in (2) need not tend to zero.

With one record root of weight one and no other nodes every moment is integral, and the difference of two padded weights can equal one.
When every trace is real, complex conjugation fixes every inverse pair, so the argument placing the alternating factors in the image of \(H\) no longer applies.
Even with a nonreal trace, constancy on the indicated sets leaves the sums over entire blocks or halves to be evaluated.
For instance, on the full orbit with uniform weights and no additional nodes the first moment vanishes whenever the coefficient of degree \(d-1\) is zero, by expanding the root product.
The proof of (1) imposes no condition on the equality of the constants on different members of \(\mathcal B\).
These restrictions supply no construction of weights with the required integral values on arbitrary records and leave the unrestricted Mahler gap open.

## Assessment history

### Decision one-moment-on-a-record-with-nonreal-trace

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:44 |
| status | proved |
| reason | I accept (1) through (5) with their separate ranges after R3466 and R3467. The derived subgroup of the group generated by complex conjugations fixes the weights and the added torsion nodes while retaining the required alternating action. Two supported differences give the two individual weight differences with the same determinant, which has small mean logarithm at the stated powers. Interpolation after moving an occupied pair into vacant positions controls the denominator at one index, with the original orbit mass retained. The nonreal trace is needed for this group argument. A constant assignment on the large groups still has to be tested separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1039 v6](#statement) | A single integral moment with a nonreal trace forces constancy on the specified groups. A small support gives a sharp denominator estimate in the stated power range even with added torsion. |
| argument | [Permutations](#lifts) | Supported actions fixing all weights and torsion nodes. |
| argument | [Pair differences](#distances) | Powered Vandermonde estimates. |
| argument | [Two coordinates](#differences) | Recovery and norm argument. |
| argument | [Vacant positions](#vacancies) | Local interpolation and averaging. |
| argument | [Sharpness](#limits) | Equal weights and remaining cases. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation on strict records. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#statement) | Alternating factors. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#statement) | Two actions on inverse pairs. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Sizes and supported permutations. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite norms. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Product formula and finite contributions. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Lifting automorphisms. |
| dependency | [C345 v270](Yin_C_G0345_v270.md#partition) | Canonical blocks. |
| dependency | [C926 v42](Yin_C_G0926_v42.md#labels) | Normal subgroup on labels. |
| dependency | [C345 v274](Yin_C_G0345_v274.md#cycles) | Supported cycles. |
| dependency | [C917 v80](Yin_C_G0917_v80.md#determinant) | Determinant estimate. |
| dependency | [Nay18](../audits/literature/Nay18/readme.md#edition) | Determinant convention. |
| dependency | [C1016 v2](Yin_C_G1016_v2.md#content) | Local interpolation. |
| support | [C904 v288](Yin_C_G0904_v288.md#corollary) | Earlier full sequence obstruction. |
| support | [C904 v331](Yin_C_G0904_v331.md#moments) | Integral numerator and moments. |
| support | [C904 v288](Yin_C_G0904_v288.md#phase) | Projection determinant. |
| support | [C904 v288](Yin_C_G0904_v288.md#unrestricted) | Unbounded torsion padding in the earlier test. |
| support | [C1039 v4](Yin_C_G1039_v4.md#statement) | Probability measures on a real interval. |
| review | [R3466](../audits/reviews/Yin_R_G3466_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3467](../audits/reviews/Yin_R_G3467_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-one-moment-on-a-record-with-nonreal-trace)
