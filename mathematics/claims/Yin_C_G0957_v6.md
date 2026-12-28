---
author: Yin
---

# Rigidity of an isometry integral on the first even powers of a reciprocal unit

<a id="origin"></a>
## The order with equal embedding weights

On 28 December 2026 UTC a research delegate for Sheng Yin examined in working draft D59 [the original lattice in S39](../strategies/Yin_S_G0039.md#returns) under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The delegate established the reduction to the trace coordinates, estimates at the first powers and propagation of the signs.
I supplied the [approximation by earlier powers](#polynomial) and the [argument with two integral norms](#integer) to decide one sign at a time.

<a id="statement"></a>
## Equal weights and integrality on half of a power basis

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(2n\), with total logarithmic Mahler measure \(\mu>0\) tending to zero.
Assume that every positive power of a root \(\alpha\) has degree \(2n\) and that \(\tau=\alpha+\alpha^{-1}\) is totally real.
Put
\[
 K=\mathbb Q(\alpha),\quad F=\mathbb Q(\tau),\quad
 \delta=\alpha-\alpha^{-1},\quad
 \tau_j=\alpha^j+\alpha^{-j}.
\]
The inversion automorphism \(J\) on \(K\) has eigenspaces \(F,\delta F\), of dimension \(n\) each.
Consider a \(\mathbb Q\)-linear map \(U:K\to K\) preserving the form
\[
                  \sum_{\sigma:K\to\mathbb C}|\sigma(v)|^2 .
\]
Assume that \(U(\alpha^{2i})\) is an algebraic integer for \(0\le i<n\).
Then \(U\in\{I,-I,J,-J\}\) for all sufficiently small \(\mu\), without a degree record assumption.
This identifies the full linear isometry group of \(\mathbb Z[\alpha]\) in this metric, since these four maps preserve the lattice and the form by reciprocity and permutation of embeddings.
We have \(n\to\infty\) by boundedness of the coefficients at bounded degree and measure.

<a id="reduction"></a>
## The action on the antisymmetric coordinates

In the embedding coordinates of [C926 v45](Yin_C_G0926_v45.md#proof) the matrix \(B\) of \(U\) is unitary.
The equality of the weights removes the diagonal factors in the [conjugation calculation](Yin_C_G0926_v45.md#diagonal).
Indeed, for complex conjugation \(c\) and any Galois element \(g\) of the splitting field, one has
\[
 P_c B P_c^{-1}=\overline B=B^{-t},\qquad
 P_{gcg^{-1}} B P_{gcg^{-1}}^{-1}=B^{-t}
\]
by applying \(g\) and relabeling using \(g(B)=P_g^{-1}BP_g\).
Thus \(B\) commutes with every product of an even number of conjugates of \(c\).
Complex conjugation fixes every inverse pair as a set, so by the [fixed label result](Yin_C_G0926_v45.md#fixed-labels) these products include the flips of any two pairs in one block for \(n\) sufficiently large.
Each block has at least three pairs.

The simultaneous fixed space of these flips is the symmetric space, the complexification of \(F\).
The antisymmetric line at a pair \(\{x,x^{-1}\}\) has a distinct nontrivial character, since a second pair for a flip can be chosen to avoid any other specified pair.
Hence \(B\) preserves the symmetric space and acts diagonally on the antisymmetric lines.
The diagonal entries on those lines are the embeddings of \(U(\delta)/\delta\in F\), by applying \(B\) to \(\delta\).
They are real and of modulus one, so this field element is \(1\) or \(-1\).
After an overall sign, \(U\) is the identity on \(\delta F\) and acts on \(F\) by an isometry \(T\) for the trace pairing \(\langle v,w\rangle=\operatorname{Tr}_{F/\mathbb Q}(vw)\).

For even \(0\le j\le 2n-2\), both
\[
        (I-T)\tau_j/2=\alpha^j-U(\alpha^j),\qquad
        (I+T)\tau_j/2=\tau_j-(I-T)\tau_j/2
\]
are algebraic integers in \(F\).
The two vectors are orthogonal because \(\|T\tau_j\|=\|\tau_j\|\).
Moreover \(T1=\pm1\) by the arithmetic and geometric mean inequality for the squares of its real conjugates and the nonzero integral norm.
These facts require no a priori involution or lattice invariance.

<a id="angles"></a>
## The neutral moments and the roots near the two real directions

Write the real pairs as \(s_i e^{\pm\lambda_i}\) for \(1\le i\le r\), where \(s_i\in\{1,-1\}\), \(\lambda_i>0\), \(\sum_i\lambda_i=\mu\), and \(L=\max_i\lambda_i\).
All other pairs lie on the unit circle since their traces are real.
In particular \(r\ge1\).
The [real root count in C926 v45](Yin_C_G0926_v45.md#fixed-labels) gives \(r\ll\sqrt{n\log n}\).
For \(h\ge1\) let
\[
 b_h=\sum_{P(x)=0}\big(x/\max(1,|x|)^2\big)^h,\qquad
 u_h=\sum_{\substack{P(x)=0\\ |x|=1}}x^h .
\]
Apply [C926 v18, (1)](Yin_C_G0926_v18.md#energy) and [its estimate (4)](Yin_C_G0926_v18.md#distances) to the single list of all roots with starting exponent one.
At depth \(1/n\) they give
\[
      n\mu^{-1/3}\ll \sum_{h\ge1}e^{-h/n}|b_h|^2/h\ll n\log n .
\]
Consequently
\[
 \mu\gg(\log n)^{-3},\quad
 L\ge \mu/r\gg n^{-1/2}(\log n)^{-7/2},\qquad
 |u_h|\le |b_h|+2r\ll\sqrt{hn\log n}\quad (1\le h\le n).
                                                               \tag{1}
\]

For each neutral root \(x\) let \(d_x\in(0,\pi]\) be the distance from \(2\arg x\) to \(2\pi\mathbb Z\).
We have the uniform bound
\[
            \#\{x:|x|=1,\ d_x\le t\}\ll n(t+n^{-1/4})
                         \qquad(0<t\le1).                       \tag{2}
\]
Here and below the roots in counts and sums are those of \(P\).
Take \(m=\lfloor\min(n^{1/4},1/t)\rfloor\).
At a root being counted, \(\big|\sum_{k=0}^{m-1}x^{2k}\big|\ge m\cos 1\) by taking real parts.
Summing the square over all neutral roots and using (1) gives at most
\[
               2nm+2\sum_{k=1}^{m-1}(m-k)|u_{2k}|
                 \ll nm+m^{5/2}\sqrt{n\log n}.
\]
Division by \(m^2\cos^2 1\) proves (2).
In particular, for \(W_x=1+\min(\log n,\log^+(1/d_x))\),
\[
    \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
             \frac1n\sum_{d_x\le\epsilon} W_x^2=0.             \tag{3}
\]
Indeed for fixed \(0<\epsilon<1\), set \(a_0=\log(1/\epsilon)\).
The normalized sum is bounded for large \(n\) by an absolute constant times
\[
   (1+a_0)^2(\epsilon+n^{-1/4})
           +\int_{a_0}^{\log n}(1+y)(e^{-y}+n^{-1/4})\,dy
      \ll \epsilon(1+a_0)^2+n^{-1/4}(1+\log n)^2 .
\]

<a id="window"></a>
## Positive inner products for powers of the same parity

Put \(D(t)=\sum_i e^{2t\lambda_i}\).
Let \(b\) be the least nonnegative integer for which \(D(b)\ge n/\log n\), and set \(a=\lceil 3b/4\rceil\).
The real root count gives \(D(0)<n/\log n\) for large \(n\), so
\[
 \frac{n}{\log n}\le D(b)\le e^{2L}\frac{n}{\log n},\qquad
 \frac12\log\frac{n}{r\log n}\le bL\le \frac12\log\frac{n}{\log n}+L .
                                                               \tag{4}
\]
Thus \(b\to\infty\) and \(b\ll\sqrt n(\log n)^{9/2}=o(n)\) by (1).
The two useful bounds for approximation are
\[
 \max_{0\le j\le b} D(j)=o(n),\qquad
 (\log n)^2 D(a)\le e^{2L}(\log n)^2 r^{1/4}D(b)^{3/4}=o(n),    \tag{5}
\]
by Hölder's inequality and the real root count.

For every integer \(j\ge a\), let \(k\) be the member of \(\{b-1,b\}\) of the same parity as \(j\).
Then
\[
                        \langle\tau_j,\tau_k\rangle>0.          \tag{6}
\]
Indeed the real pairs contribute at least
\[
 \sum_i e^{(j+k)\lambda_i}
       \ge D(b)e^{-(b/4+1)L}
       \gg (n/\log n)^{7/8}.
\]
The parity condition makes every summand positive even at negative real roots.
For \(a\le j\le 8b\) with \(j\ne k\), the remaining contribution is \(u_{j+k}+u_{|j-k|}\), of absolute value
\[
               O(\sqrt{bn\log n})
                 = O\big(n^{3/4}(\log n)^{11/4}\big)
                 =o\big((n/\log n)^{7/8}\big).
\]
For \(j=k\) the inner product is a nonzero squared norm.
For \(j>8b\), a single real pair at \(L\) contributes at least \(e^{8bL}\ge(n/(r\log n))^4\gg n^2/(\log n)^6\), whereas the neutral contribution has absolute value at most \(4n\).
This proves (6) uniformly, including powers well beyond the degree.
For \(0\le j<a\), the same last comparison gives a positive inner product of \(\tau_j\) with \(\tau_{8b}\) if \(j\) is even and with \(\tau_{8b+1}\) if \(j\) is odd.

<a id="polynomial"></a>
## Approximating an even power by a change in its earlier terms

For each even \(0\le j\le 2n-2\) there is a vector \(p_j\) in the real extension of \(F\) with the following properties.
If \(j\le b\), take \(p_j=\tau_j\).
Otherwise
\[
      p_j-\tau_j\in\operatorname{span}_{\mathbb R}
             \{\tau_k:a\le k<j,\ k\ \text{even}\}.
\]
In either case, writing \(N\) for the embeddings of \(F\) under the neutral pairs and \(E\) for the other embeddings, we have uniformly
\[
        \sum_{i\in N}|(p_j-\tau_j)_i|^2=o(n),\qquad
        \sum_{i\in E}|(p_j)_i|^2=o(n).                              \tag{7}
\]
For \(j\le b\) this follows from (5) since \(|(\tau_j)_i|\le2e^{j\lambda_i}\) on \(E\).

For \(j>b\), put \(m=\lfloor(j-a)/2\rfloor\), and use a normalized finite Blaschke product and its partial sum,
\[
 B(z)=\prod_{i=1}^{r}\frac{1-z/\rho_i}{1-\rho_i z}
        =\sum_{k\ge0} c_k z^k,\qquad
 \rho_i=e^{-2\lambda_i},\qquad B_m(z)=\sum_{k=0}^m c_k z^k.
\]
We have \(c_0=1\), all coefficients are real and \(|B|=e^{2\mu}\) on the circle.
Take \(p_j=\sum_{k=0}^m c_k\tau_{j-2k}\).
At the trace of \(x\) its value is
\[
                   x^j B_m(x^{-2})+x^{-j}B_m(x^2).
\]

First consider a real pair, with exterior member \(x\) of modulus \(e^{\lambda_i}\).
On the circle the sum \(B_m\) is bounded by \(O(\log(2n))\), since it is the convolution of \(B\) with \(\sum_{k=0}^m e^{ikt}\).
For \(|t|\le\pi\) this kernel has modulus at most \(\min(m+1,\pi/|t|)\).
The maximum principle gives the same bound on the closed disk for
\[
               \frac{B-B_m}{z^{m+1}},\qquad z^m B_m(1/z).
\]
The singularities at zero are removable.
Since \(x^{-2}=\rho_i\) is a zero of \(B\), the two summands in the value of \(p_j\) are respectively
\[
     O(e^{(j-2m-2)\lambda_i}\log(2n)),\qquad
     O(e^{(2m-j)\lambda_i}\log(2n)).
\]
As \(a\le j-2m\le a+1\), the sum of squares of their combined values over real pairs is \(O(D(a)\log^2(2n))=o(n)\).

For the neutral pairs we need to sample partial sums at the actual roots, even when \(m\) is comparable to \(n\).
Write \(f(t)=B(e^{it})-1\).
If \(d\) is the distance from \(t\) to \(2\pi\mathbb Z\) and \(d>0\), then
\[
   |f(t)|\ll\min(1,\mu/d),\qquad |f'(t)|\ll\mu/d^2.                 \tag{8}
\]
Indeed each factor differs from one by \(O(\lambda_i/d)\) since \(|1-\rho_i e^{it}|\gg d\) for small \(\mu\), and its angular derivative is \(O(\lambda_i/d^2)\).
All partial products are bounded by \(e^{2\mu}\).
In particular \(\|f\|_1=o(1)\) by integration with normalized arclength.

In the convolution for \(B_m(e^{it})-1\), subtract \(f(t)\) inside the integral and restore it outside using the kernel's integral one.
On \(|s|\le \min(d/2,d^2)\) the difference \(f(t-s)-f(t)\) is \(O(\mu |s|/d^2)\) by (8).
Integration against the kernel costs \(O(\mu)\).
On the rest use \(\|f\|_\infty=O(1)\) and the inverse distance estimate for the kernel.
Together with the global bound on \(B_m\), this gives
\[
       |B_m(e^{it})-1|\ll 1+\min(\log n,\log^+(1/d)).
\]
For \(d\ge\epsilon>0\) the integral over the rest is \(o_\epsilon(1)\) uniformly in \(m\) by \(\|f\|_1=o(1)\) and (8).
Thus \(B_m(e^{it})-1\) tends uniformly to zero away from \(1\).
At the points \(x^{\pm 2}\) with neutral \(x\), (3) bounds the remaining mean square by a quantity tending to zero as \(\epsilon\downarrow0\).
This gives the first assertion of (7).

<a id="integer"></a>
## One integral image forces one sign

Suppose \(j\) is even and \(0\le j\le 2n-2\).
When \(j>b\) assume all even \(\tau_k\) for \(a\le k<j\) have a common sign \(\varepsilon\) under \(T\), meaning \(T\tau_k=\varepsilon\tau_k\).
For \(j\le b\) take \(\varepsilon=1\).
Then \(T(p_j-\tau_j)=\varepsilon(p_j-\tau_j)\).
Write \(y=T\tau_j\).
We prove
\[
                             y=\pm\tau_j .                            \tag{9}
\]

Since \(T\) is an isometry, (7) and \(|(\tau_j)_i|\le2\) on \(N\) imply
\[
   \sum_{i\in N}|y_i|^2
       \le \sum_{i\in N}|(\tau_j)_i|^2+o(n).
\]
Indeed the norm of the restriction of \(y\) to \(N\) is at most \(\|Tp_j\|+o(\sqrt n)=\|p_j\|+o(\sqrt n)\).
Consider the nonzero algebraic integer
\[
 v=U(\alpha^j)=\frac{y+\alpha^j-\alpha^{-j}}2
               =\alpha^j-w,\qquad w=\frac{\tau_j-y}{2}\in\mathcal O_F .
\]
The integrality of \(w\) follows from that of \(\alpha^j\) and \(v\).
At either embedding above \(i\in N\), the difference \(\alpha^j-\alpha^{-j}\) is purely imaginary.
Thus the common squared modulus \(t_i\) there satisfies
\[
       t_i=1+\frac{y_i^2-(\tau_j)_i^2}{4}
           =1+w_i(w_i-(\tau_j)_i),\qquad
       \sum_{i\in N}t_i\le |N|+o(n).                                 \tag{10}
\]

The real embeddings contribute only \(o(n)\) in positive logarithms.
In fact \(\|y\|=\|\tau_j\|\le 2\sqrt n\,e^{jL}\) alone could charge the largest depth to every real pair.
Instead \(y=Tp_j-\varepsilon(p_j-\tau_j)\) and \(\|Tp_j\|=\|p_j\|=O(\sqrt n)\).
Hence \(|y_i|\ll\sqrt n+e^{j\lambda_i}\) on \(E\).
It follows that the sum of \(\log^+\) of the moduli of \(v\) over all real embeddings of \(K\) is
\[
                    O(r\log n+j\mu)=o(n).
\]
The same estimate holds over \(E\) for \(w\) and \(w-\tau_j\).

The nonzero integral norm of \(v\) gives \(\sum_{i\in N}\log t_i\ge-o(n)\).
By (10),
\[
                  0\le\sum_{i\in N}(t_i-1-\log t_i)=o(n).
\]
The summand dominates \((\sqrt{t_i}-1)^2\) since \(\log u\le u-1\) for \(u>0\).
Cauchy–Schwarz with \(\sum_{i\in N}(\sqrt{t_i}+1)^2=O(n)\) now gives
\[
                      \sum_{i\in N}|t_i-1|=o(n).
\]
If \(w(w-\tau_j)\) were nonzero, its absolute norm from \(F\) would be at least one.
The real pairs contribute at most \(e^{o(n)}\), while the neutral pairs contribute at most
\[
          \left(\frac1{|N|}\sum_{i\in N}|t_i-1|\right)^{|N|}
\]
by (10).
Since \(|N|=n-o(n)\), this is impossible.
Consequently \(w=0\) or \(w=\tau_j\), which proves (9).

<a id="induction"></a>
## From the first signs to the full group

Equation (9) makes each even \(\tau_j\) for \(0\le j\le b\) an eigenvector of \(T\).
For \(a\le j\le b\), (6) joins each of these to the even representative \(k\in\{b-1,b\}\), since isometries give orthogonal eigenspaces for opposite signs.
Induction using (9) and (6) therefore gives a single sign for all even \(j\in[a,2n-2]\).
Since \(8b\le 2n-2\) eventually, the comparison with \(8b\) for even \(j<a\) fixes all the remaining signs, including that for \(1\).

Now \(F=\mathbb Q(\tau_2)\), since \(\tau_2\in F\) and \(\alpha^2\) has degree \(2n\) and satisfies \(X^2-\tau_2 X+1=0\).
The recurrence \(\tau_{2i+2}=\tau_2\tau_{2i}-\tau_{2i-2}\) gives \(\tau_{2i}\) as a monic polynomial of degree \(i\) in \(\tau_2\) for \(i\ge1\).
Hence \(1,\tau_2,\ldots,\tau_{2n-2}\) span \(F\).
This gives \(T=\pm I\), hence \(U\in\{I,-I,J,-J\}\) before normalization.
For the multiplication operator \(A=M_\alpha\), the choices \(\pm I\) keep the same measure, and \((\pm JA)^2=I\) gives measure zero.
Thus none of these isometries gives a smaller positive measure in the [construction of S39](../strategies/Yin_S_G0039.md#remaining).
The argument uses equal embedding weights and integrality of the images of the indicated powers.
The characteristic polynomial condition alone remains a separate question.

## Assessment history

### Decision even-powers

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:30 |
| status | proved |
| reason | I accept the full classification after checking the sampled partial sums, the contributions to both integral norms and the independent review. The equality of the weights and the integrality of the images have separate uses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Equal weights](#statement) | All rational isometries with integral images on the indicated even powers, including the original lattice. |
| argument | [Antisymmetric part](#reduction) | Galois covariance and repeated flips in the unweighted metric. |
| argument | [Neutral roots](#angles) | Root counts, moments, angular estimates and uniform control of the truncated logarithms. |
| argument | [Initial interval](#window) | Scale and nonvanishing of the inner products at either end of the range. |
| argument | [Approximation](#polynomial) | All real pairs at once and mean square control of partial sums on the neutral pairs. |
| argument | [Integral norms](#integer) | One sign from the two nonzero norm tests, including the real embedding costs. |
| argument | [Propagation](#induction) | Common sign through a basis and the effect on the measure. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#proof) | Rational maps in the embedding coordinates. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#diagonal) | Even products of conjugates of complex conjugation. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#fixed-labels) | Double flips, block sizes and the real root count. |
| dependency | [C926 v18](Yin_C_G0926_v18.md#energy) | Lower bound for the energy of the original orbit. |
| dependency | [C926 v18](Yin_C_G0926_v18.md#distances) | Upper bound from the integral discriminant. |
| review | [R2450](../audits/reviews/Yin_R_G2450_v1.md#finding) | Isolated independent review of the fixed proof through (9), the induction and the cited inputs. |

## Current assessment

[Selected decision](#decision-even-powers)
