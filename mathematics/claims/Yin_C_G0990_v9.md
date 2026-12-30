---
author: Yin
---

# Disjoint equal positive sums at the prescribed length

For every fixed number of positive sums on a shrinking sequence of records, we can forbid repetitions of exponents at the prescribed common length without changing the exponential rate of equality.
The proof uses an estimate in an arbitrary abelian group.
When the number of possible sums of a given size is subexponential in that size and the size is small relative to the number of positions, the probability of equality for disjoint samples is at least the reciprocal of a subexponential factor.

<a id="origin"></a>
## How to fill the missing positions

On 30 December 2026 UTC I continued [the study of disjoint equal sums in S67](../strategies/Yin_S_G0067.md#length) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [random partition in v8](Yin_C_G0990_v8.md#blocks) gives many solutions but may shorten every set by the size of a common intersection.
We use the [directed cycle in v2](Yin_C_G0990_v2.md#cycle) to bound the Fourier transform of the counts as a function of length.
Interpolation then gives many lengths with large counts near a single such length.
Using two disjoint sets of positions lets us choose two lengths whose sum is exactly the required deficit.

<a id="statement"></a>
## The prescribed length on a shrinking sequence

Take the assumptions and notation of [v8](Yin_C_G0990_v8.md#statement).
Thus \(\alpha\) is a root of a [strict record](Yin_C_G0933_v35.md#records) of degree \(d\to\infty\) and total logarithmic Mahler measure \(\mu\to0^+\).
With natural logarithms assume
\[
        n\ge d,\qquad a=n\mu\to\infty,\qquad d\log(2n)=o(a).
\]
Fix an integer \(r\ge2\) and take positive integers \(L\) with \(L/a\to\lambda>0\).
Put
\[
       \theta=\min\left(1,\frac{r\lambda}{r-1}\right),\qquad
       C=(r-1)\theta-r\lambda\log\theta,\qquad m=\lfloor\theta n\rfloor .
\]
For \(I=\{0,\ldots,n-1\}\) let \(B\subseteq I\) have size \(o(n)\).
Let \(H\subseteq I^2\) be symmetric and contain the diagonal, with \(w=\mu|H|/n\to0\).

Draw \(r\) words of length \(L\) with all \(rL\) letters independent and uniform in \(I\).
Let \(Y_i\) be the sum of \(\alpha^j\) over the letters \(j\) in word \(i\), counting repetitions.
Let \(E_L\) require all \(Y_i\) to be equal.
Let \(D_L\) require every letter to be below \(m\) and outside \(B\), with no two distinct slots among all words having letters related by \(H\).
Then
\[
                  \boxed{\quad \log\Pr(E_L\cap D_L)=-Ca+o(a).\quad}  \tag{1}
\]
The number of common values attained on this event is \(\exp(\theta a+o(a))\).
For every fixed \(0<\delta<\theta\), some \(c>0\) gives
\[
          \Pr(E_L,\ Y_1\in T)\le e^{-(C+c)a}
           \qquad (|T|\le e^{(\theta-\delta)a})                       \tag{2}
\]
eventually.

<a id="group"></a>
## A fixed size in an abelian group

For a finite set \(V\) of positions with weights in an abelian group, let \(N_j(V)\) count ordered tuples of \(r\) pairwise disjoint \(j\)-element subsets with equal sums.
Use \(N_0(V)=1\) and \(N_j(V)=0\) if \(rj>|V|\).
As in [v8](Yin_C_G0990_v8.md#blocks), the probability of equality under uniform sampling of ordered disjoint \(j\)-element subsets is
\[
               F_j(V)=\frac{(j!)^r}{(|V|)_{rj}}N_j(V)
                  \qquad (rj\le |V|),
\]
where \((v)_i\) is the falling factorial.

**Claim.**
Fix \(r\ge2\), let \(s\to\infty\) through integers with \(s=o(|V|)\), and let \(K\) be the number of different sums of \(s\)-element subsets of \(V\).
If \(\log K=o(s)\), then
\[
                         \log F_s(V)=-o(s).                            \tag{3}
\]
The group and the weights may vary along the sequence.

Take two disjoint subsets \(W_1,W_2\) of \(V\), each of size \(v=\lfloor |V|/2\rfloor\).
For either half \(W\) and any \(0\le j\le s\), there are at most \(K\) possible sums of \(j\)-element subsets of \(W\).
Indeed, add a fixed set of \(s-j\) positions in the other half, which is large enough eventually.
Translation by its sum is injective.
Set
\[
                   k=s/2,\qquad u=k/v,\qquad
                   p_j(W)=\frac{u^{rj}N_j(W)}{(1+ru)^v}.
\]
Here \(k\) need not be an integer and \(u\to0\).
For each half \(W\) we first show that some integer \(j_*\sim k\) satisfies
\[
                         p_{j_*}(W)\ge e^{-o(k)}.                     \tag{4}
\]

Take \(b=\lfloor\sqrt{\min(k,\log(1/u))}\rfloor\), \(l=\lfloor k/b\rfloor\) and \(q=\lfloor v/b\rfloor\).
Then \(b\to\infty\), \(b=o(k)\), \(b=o(\log(1/u))\), \(l\sim k/b\) and \(q/l\sim 1/u\).
Since \(bl\le s\) and \(rl\le q\) eventually, [the block estimate (3) in v8](Yin_C_G0990_v8.md#blocks) gives some \(0\le h\le l\) with
\[
    -\log F_{b(l-h)}(W)\le (r-1)\log K+O_r(l)=o(k),\qquad
              h\log(q/l)=o(k).
\]
In particular \(bh=o(k)\) and \(j_*=b(l-h)\sim k\).
For \(j\sim k\), summing logarithms and using \(k=uv=o(v)\) gives
\[
  \log\left(\frac{u^{rj}(v)_{rj}}{(j!)^r(1+ru)^v}\right)
   =rj(1+\log(k/j))-rk+O_r(k^2/v+\log(2k))=o(k).
\]
This proves (4).

<a id="cycle"></a>
## A Fourier bound from the directed cycle

For a half \(W\) define
\[
         \chi(x)=\sum_{j\ge0}p_j(W)e^{\mathrm i jx}
                      \qquad (-\pi\le x\le\pi).
\]
For a constant \(c_r>0\) depending only on \(r\), we have
\[
                         |\chi(x)|\le e^{-c_r kx^2}                    \tag{5}
\]
whenever \(ru\le1\).
This part of the proof uses no restriction on the number of sums.

Augment each weight \(y\) by a cardinality coordinate, giving \((1,y)\) in the direct sum of \(\mathbb Z\) and the original group.
As in [the directed test of v2](Yin_C_G0990_v2.md#cycle), partition the words \(W\to\mathbb Z/r\mathbb Z\) into classes \(U\) according to the ordered list of sums of augmented weights at each letter.
Let \(T\) be the matrix with entry one in row \(i\), column \(i+1\) modulo \(r\), and zero elsewhere.
Write \(\mathbf1_U\) for the indicator vector of a class.
Then
\[
 \chi(x)=\frac{1}{r^v(1+ru)^v}
      \sum_U \mathbf1_U^*
            (I+ru e^{\mathrm i x/r}T)^{\otimes v}\mathbf1_U.           \tag{6}
\]
Indeed, between the two words each letter stays fixed or advances one place.
For the words to belong to the same class, the sums leaving and entering each letter must agree.
Equivalently the \(r\) disjoint sets of advancing positions at the respective letters have equal sums and a common size \(j\).
Each such ordered tuple gives \(r^{v-rj}\) pairs of words, by assigning the unchanged letters freely.
The matrix entry for each pair is \((ru e^{\mathrm i x/r})^{rj}\), which gives (6).

The matrix \(T\) is unitary with the \(r\)-th roots of unity as eigenvalues.
For \(|x|\le\pi\), the largest modulus among \(1+ru e^{\mathrm i x/r}\zeta\) for \(\zeta^r=1\) occurs at \(\zeta=1\).
Using an orthonormal eigenbasis and its tensor products, and \(\sum_U\|\mathbf1_U\|_2^2=r^v\), gives
\[
 |\chi(x)|\le
 \left(1-\frac{2ru(1-\cos(x/r))}{(1+ru)^2}\right)^{v/2}
 \le \exp\left(-\frac{kx^2}{2r\pi^2}\right).
\]
The last step uses \(1-\cos y\ge2y^2/\pi^2\) for \(|y|\le\pi\) and \(ru\le1\).

<a id="interpolation"></a>
## Many nearby sizes and an exact sum of two sizes

For real \(z\) put
\[
            f(z)=\frac1{2\pi}\int_{-\pi}^{\pi}
                               \chi(x)e^{-\mathrm i zx}\,dx .
\]
This function is real since \(\chi(-x)=\overline{\chi(x)}\), and \(f(j)=p_j(W)\) for integers \(j\ge0\).
Differentiation on the bounded interval and (5) give, for every integer \(h\ge1\),
\[
         \sup_{z\in\mathbb R}|f^{(h)}(z)|
           \le\max_{x\ge0} x^h e^{-c_r kx^2}
           \le (D_r\sqrt{h/k})^h                                     \tag{7}
\]
with a constant \(D_r\) depending only on \(r\).

Fix any \(\varepsilon>0\).
Choose \(0<\eta<1/4\) so small that
\[
               4eD_r\sqrt\eta\le1/2,\qquad
               \eta\log(16e)\le\varepsilon .
\]
Here \(e\) is the base of natural logarithms.
Write \(J=\{j\in\mathbb Z:|j-k|\le\eta k\}\) and \(h=\lfloor\eta k/2\rfloor\).
We show that eventually fewer than \(h\) integers in \(J\) satisfy \(p_j(W)\le e^{-\varepsilon k}\).

Otherwise choose \(h\) such nodes \(z_1<\cdots<z_h\) and let \(P\) be their interpolation polynomial of degree at most \(h-1\) for \(f\).
By (4), \(j_*\in J\) eventually and it differs from all these nodes.
Every distance from \(j_*\) to a node is at most \(2\eta k\).
In the Lagrange formula the absolute denominator at \(z_i\) is at least \((i-1)!(h-i)!\) by integer spacing.
Consequently
\[
        |P(j_*)|\le e^{-\varepsilon k}\frac{(4\eta k)^{h-1}}{(h-1)!}
                 \le e^{-\varepsilon k}(16e)^{h-1}
                 \le e^{-\varepsilon k/2}.
\]
We used \(h-1\ge\eta k/4\) eventually and \(j!\ge(j/e)^j\).
The interpolation remainder and (7) give
\[
       |f(j_*)-P(j_*)|
         \le \frac{(2\eta k)^h}{h!}(D_r\sqrt{h/k})^h
         \le (4eD_r\sqrt\eta)^h\le 2^{-h}.
\]
Indeed, subtract from \(f-P\) a multiple of \(\prod_i(z-z_i)\) chosen to make the difference vanish also at \(j_*\).
Repeated applications of Rolle's theorem bound its absolute value by \(\sup|f^{(h)}|/h!\).
The two exponential upper bounds contradict (4).

The reflection \(j\mapsto s-j\) preserves \(J\), including for odd \(s\).
Since \(|J|\ge 2\eta k-1>2h\) eventually, there is some \(j\in J\) with
\[
              p_j(W_1)>e^{-\varepsilon k},\qquad
              p_{s-j}(W_2)>e^{-\varepsilon k}.
\]
Taking unions componentwise in the two halves is injective, so
\[
               u^{rs}N_s(V)\ge (1+ru)^{2v}e^{-\varepsilon s}.
\]
As \(2v=|V|+O(1)\), \(s=o(v)\) and \(u=s/(2v)\), both
\[
               2v\log(1+ru),\qquad
               \log\left(u^{rs}\frac{(|V|)_{rs}}{(s!)^r}\right)
\]
equal \(rs+o(s)\) by the same factorial estimates as in (4).
Thus \(\log F_s(V)\ge-\varepsilon s-o(s)\).
Since \(\varepsilon>0\) was arbitrary and \(F_s(V)\le1\), this proves (3).
In particular the conclusion is uniform over families at each index for which \(s\to\infty\), \(s/|V|\to0\) and \((\log K)/s\to0\) uniformly.
Otherwise a sequence of exceptions would contradict (3).

<a id="fill"></a>
## Filling the deficit at a small cost

In the setting of (1) write
\[
   G=\log(1/w),\qquad t=\sqrt w,\qquad p=\mu/t,\qquad
   \rho=\left(G^{-1/2}+\frac{d\log(2n)}a\right)^{1/2},\qquad
   R=\rho^{-1/2}.
\]
Here \(G\to\infty\), \(G\le\log n=o(a)\) eventually and \(\rho\to0\).
In particular \(tR\to0\), since \(t=e^{-G/2}\) and \(R\le G^{1/8}\).
Also \(\rho a\to\infty\), \(d\log(2n)=o(\rho a)\) and \(\rho\log R\to0\).

Use [the selection and first count in v8](Yin_C_G0990_v8.md#selection) with prescribed length \(L'=L-\lfloor\rho a\rfloor\), which still satisfies \(L'/a\to\lambda\).
The prefix length \(m\) is unchanged.
Choose each position below \(m\) independently with probability \(p\), removing chosen members of \(B\) and both endpoints of chosen off-diagonal pairs in \(H\).
With probability tending to one the remaining set \(M\) satisfies (6) of v8, namely \(|M|=(\theta+o(1))a/t\) with a deterministic error tending to zero.
For each such \(M\), the length estimate before (7) of v8 with block size \(\lfloor\sqrt G\rfloor\) and that inequality give a length \(j_0\le L'\) with
\[
 \begin{aligned}
       L'-j_0&=O_{r,\lambda}(\sqrt G+a/\sqrt G)=o(\rho a),\\
       \log\big(t^{rj_0}N_{j_0}(M)\big)&\ge Aa-o(a),\qquad
       A=r\lambda(1+\log(\theta/\lambda))-(r-1)\theta .
 \end{aligned}                                                        \tag{8}
\]
Here and below the weights are the powers of \(\alpha\).
In the first line we used \(G=o(a)\) and \(\rho\ge G^{-1/4}\).
The estimates are uniform over these \(M\).
In particular \(s=L-j_0\sim\rho a\) is positive and tends to infinity.

For each tuple counted by \(N_{j_0}(M)\), remove its \(rj_0\) positions from \(M\).
There remain \((1+o(1))pm\) positions since \(j_0=O(a)\) and \(t\to0\).
Partition the prefix into consecutive intervals of length
\[
                 U=\lceil 8s/(\mu R)\rceil
\]
and a possible shorter last interval.
Since \(U/m=O_{r,\lambda}(\rho/R+1/n)=o(1)\), there are at most \(2m/U\) intervals eventually.
One interval contains a set \(V\) of remaining positions of size
\[
                  |V|\ge pU/4\ge 2s/(tR).
\]
Choose one such \(V\) for each tuple.
By [the bound (5) in v8](Yin_C_G0990_v8.md#selection), the number \(K\) of sums of \(s\)-element subsets of \(V\) satisfies
\[
            \log K\le U\mu+d\log(8s)
                      \le 8s/R+\mu+d\log(8s)=o(s).
\]
These bounds and \(s/|V|\le tR/2\to0\) are uniform, so (3) gives \(F_s(V)\ge e^{-o(s)}\).
For large indices \(|V|-rs\ge |V|/2\).
Consequently
\[
         t^{rs}N_s(V)
         \ge e^{-o(s)}\left(\frac{t|V|}{2s}\right)^{rs}
         \ge e^{-o(s)}R^{-rs}\ge e^{-o(a)},                           \tag{9}
\]
since \(s\sim\rho a\) and \(\rho\log R\to0\).

Append each of the tuples counted in (9) to the original tuple by taking unions componentwise.
Every resulting tuple has size \(L\) in each component and retains equality and disjointness.
The choice of the added \(s\) positions in each component recovers both tuples.
The multiplicity is therefore at most
\[
                   \binom Ls^r\le(eL/s)^{rs}=\exp(o(a)).
\]
Multiplying the weights in (8) and (9) and summing over the original tuples gives
\[
                 t^{rL} N_L(M)\ge \exp(Aa-o(a)).                     \tag{10}
\]

<a id="average"></a>
## The count on the prefix

Let \(N_L^*\) count ordered tuples of disjoint \(L\)-element sets with equal sums and all the exclusions of \(D_L\).
Each tuple counted on \(M\) satisfies these exclusions and requires \(rL\) distinct initial choices to survive.
Taking expectations in (10) on the event used in (8) gives
\[
       \exp(Aa-o(a))\le t^{rL}\mathbb E N_L(M)
                            \le (pt)^{rL} N_L^*=\mu^{rL}N_L^* .
\]
Ordering the sets internally now yields
\[
 \begin{aligned}
      \log\Pr(E_L\cap D_L)
       &=\log(\mu^{rL}N_L^*)+r\log(L!/a^L)\\
       &\ge Aa-r\lambda(1-\log\lambda)a-o(a)=-Ca-o(a).
 \end{aligned}
\]
The [unrestricted upper bound in v4](Yin_C_G0990_v4.md#upper) proves (1), and [the target estimate there](Yin_C_G0990_v4.md#statement) gives (2).
The prefix permits at most \((8L)^d e^{m\mu}=\exp(\theta a+o(a))\) values by (5) of v8.
If the logarithm of the number used were at most \((\theta-\delta)a\) on a subsequence for some fixed \(0<\delta<\theta\), then (2) would contradict (1).
This proves the assertion about the number of common values.

## Assessment history

### Decision length

| Field | Value |
| --- | --- |
| date | 2026-12-30T02:04 |
| status | proved |
| reason | I accept (1) through (10) after R2812 and the [decision on the required estimates in v8](Yin_C_G0990_v8.md#decision-blocks). The real interpolant has the derivative bounds needed at a positive fraction of the window size. The [Lagrange formula](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) applies to distinct integer nodes. Reflecting the admissible sizes in the two halves works also for odd lengths. The loss of the final extension is subexponential on the original scale. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | Length loss, directed transitions and use of two complementary sizes. |
| statement | [Statement](#statement) | All stated sequences, fixed \(r,\lambda\), exclusions across all slots, (1), (2) and the number of values, together with the general group assertion (3). |
| argument | [Group estimate](#group) | Arbitrary varying abelian groups and weights, padding, block parameters and normalization in (3)–(4). |
| argument | [Cycle](#cycle) | Augmentation, pair multiplicities, tensor norm and Gaussian bound on the full frequency interval. |
| argument | [Interpolation](#interpolation) | Real inversion, derivative bounds, nodal estimate, remainder, parity, combining halves and uniformity. |
| argument | [Filling](#fill) | Choice of scales, shortening, uniformity in the mask and original tuple, support and multiplicity in (8)–(10). |
| argument | [Average](#average) | Sampling probability, ordering, both exponents and the subsequence argument. |
| dependency | [v8 setting](Yin_C_G0990_v8.md#statement) | Shrinking records, scales, exclusions, cost and prefix under shortening. |
| dependency | [v8 blocks](Yin_C_G0990_v8.md#blocks) | Ordered disjoint sets and the two simultaneous bounds in (3) as premises. |
| dependency | [v8 first count](Yin_C_G0990_v8.md#selection) | Interval count, selection, length loss and (7) for the shortened length as premises. |
| support | [v2 directed transition](Yin_C_G0990_v2.md#cycle) | Comparison of augmented weights, class balance and the number of pairs. |
| dependency | [v4 statement](Yin_C_G0990_v4.md#statement) | Unrestricted equal positive lengths and the uniform target estimate (2). |
| dependency | [v4 upper estimates](Yin_C_G0990_v4.md#upper) | Critical intensity, modulus moments, omission exponents and use of the ordered masses. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Strict decrease, irreducibility, algebraic units and eventual reciprocity. |
| dependency | [Embedding cells](Yin_C_G0933_v88.md#cells) | Cell widths and radii on the translated interval and prefix. |
| support | [Lagrange formula](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2) for distinct real nodes. |
| review | [R2812](../audits/reviews/Yin_R_G2812_v1.md#finding) | Independent review of the general abelian group estimate, interpolation, exact length and exponent under the specified inputs from v8. |

## Current assessment

[Selected decision](#decision-length)
