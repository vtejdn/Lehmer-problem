---
author: Yin
---

# A quadratic lower bound for the logarithm of the number of shifts

<a id="origin"></a>
## The cost of controlling all short lists of rows

On 29 December 2026 UTC I investigated [the common shifts in S64](../strategies/Yin_S_G0064.md#sections) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [presentation of two sections](Yin_C_G0986_v31.md#rows) uses a box of shifts obtained by controlling a sum of masses.
The [entropy estimate in the rounding argument](Yin_C_G0147_v310.md#rounding) only needs a sum of logarithms on a short list of rows.
I tested whether this relaxation allows a smaller box for arbitrary masses.
The example below places atoms on many generators and averages the heat kernel of the corresponding walk over a long interval of logarithmic times.
The atoms force a small outer boundary, while the heat flow must carry substantial energy outside any set with such a boundary before the walk has spread out.

<a id="statement"></a>
## A finite probability on nonnegative integers

There are absolute constants \(c,\epsilon>0\) with the following property.
For every sufficiently large real \(Q\) there is a probability \(w\) supported on the integers in \([0,\exp(O(Q^2))]\), with \(\max_x w(x)\ll 1/Q\), such that every nonempty finite \(S\subset\mathbb Z\) satisfies
\[
 \log |S|\le cQ^2
 \quad\Longrightarrow\quad
 \left|\left\{x\notin S:w(x-S)\ge\frac1{2Q}\right\}\right|
                                    >\epsilon |S| .                    \tag{1}
\]
Here \(w(E)=\sum_{y\in E}w(y)\), all logarithms are natural and the implied constants are absolute.

Consequently, for every fixed \(C>0\) and every sufficiently large \(D\) depending on \(C\), there is such a finite probability with maximum atom \(O_C(1/D)\) for which every nonempty finite \(S\subset\mathbb Z\) satisfies
\[
 \sum_{x\in I\setminus S}\log(1+D w(x-S))\le C|S|
 \quad\text{for all }I\subset\mathbb Z,\quad |I|\le 2|S|
 \qquad\Longrightarrow\qquad \log |S|\gg_C D^2 .                     \tag{2}
\]
Indeed take \(\epsilon<1\), choose \(J>0\) with \(\epsilon\log(1+J)>C\) and apply (1) with \(Q=D/(2J)\).
If the small size hypothesis in (1) holds, choose as many of the indicated points as possible up to \(2|S|\).
Their contribution exceeds \(C|S|\).
In particular, under the hypothesis of (2), containment of \(S\) in any translate of \(\{g\cdot u:u\in\mathbb Z^n,\ \|u\|_\infty\le R\}\) with \(g\in\mathbb Z^n\) and \(n,R\ge1\) requires \(n\log(2nR)\gg_C D^2\) by counting the \((2\lfloor R\rfloor+1)^n\) possible vectors.

Conversely the [shift estimate in C147 v310, (2)](Yin_C_G0147_v310.md#shifts) at \(\tau=1/D\) gives the hypothesis in (2) with an absolute constant for every mass of total at most two, using \(n\log(2nR)\ll D^2\).
This follows from \(\log(1+t)\le t\).
Thus the quadratic order is necessary for that uniform choice even with logarithms.
The proof leaves open improvements that exploit the [particular analytic coefficient lists](Yin_C_G0147_v293.md#digits) or [which rows increase rank](Yin_C_G0147_v293.md#rows).

<a id="walk"></a>
## Many independent steps up to a finite time

Fix
\[
 a=2^{-7},\quad \eta=2^{-32},\quad \delta=2^{-24},\quad
 N=\lfloor Q/8\rfloor,\quad t_0=(1000N)^{-1},\quad
 T=\exp(a\eta Q/8).
\]
Put \(H=\lceil4T\rceil\), \(g_i=(2H+1)^{i-1}\) for \(1\le i\le N\), \(\mathcal B=\{\pm g_i:1\le i\le N\}\) and \(L=H\sum_i g_i\).
On functions on \(\mathbb Z\) use the operator and its semigroup
\[
     \Delta h(x)=\sum_{b\in\mathcal B}(h(x+b)-h(x)),
     \qquad P_t=\exp(t\Delta),\qquad p_t=P_t\mathbf1_{\{0\}} .
\]
Expanding the exponential of each commuting translation shows that \(P_t\) is convolution by the symmetric probability \(p_t\).
It is the law of \(\sum_i g_i Z_i\), where the \(Z_i\) are independent differences of two independent Poisson variables of mean \(t\).

For \(0\le t\le T\), the chance of any \(|Z_i|>H\) is at most \(2N e^{-2T}\).
Indeed \(\mathbb E e^{\pm Z_i}=\exp(t(e+e^{-1}-2))\le e^{2T}\).
On \([-H,H]^N\cap\mathbb Z^N\) the sum map is injective by successive reduction modulo \(2H+1\), and its image lies in \([-L,L]\).
The maximum probability of one value of \(Z_i\) is
\[
  \rho(t)=\Pr(Z_i=0)=\frac1{2\pi}\int_{-\pi}^{\pi}
                  \exp(-2t(1-\cos\theta))\,d\theta\ll t^{-1/2}
  \qquad(t>0).
\]
Indeed taking Fourier coefficients gives the probabilities, the integrand is nonnegative and \(1-\cos\theta\gg\theta^2\) on this interval.
For \(0<t\le1\) the probability of exactly one jump gives \(\rho(t)\le 1-2te^{-2t}\le\exp(-2e^{-2}t)\).
We obtain, for large \(Q\),
\[
 \|p_T\|_\infty\le \rho(T)^N+2N e^{-2T}\le T^{-N/3},
 \qquad
 \int_{t_0}^T\|p_t\|_\infty\,\frac{dt}{t}\ll 1 .                      \tag{3}
\]
For the integral below time one use \(\rho(t)^N+2N e^{-2T}\) and substitute \(Nt\), whose lower limit is \(1/1000\).
Above time one, conditioning on all but the first coordinate bounds the maximum by \(\rho(t)\).
The same conditioning gives \(\|p_t\|_\infty\to0\) at infinite time.

<a id="energy"></a>
## Where the heat flow dissipates energy

Fix a nonempty finite set \(S\), write \(s=|S|\) and put \(u=u_t=P_t\mathbf1_S\).
For real functions write
\[
 \Gamma(h,k)(x)=\tfrac12\sum_{b\in\mathcal B}
       (h(x+b)-h(x))(k(x+b)-k(x)),\qquad \Gamma(h)=\Gamma(h,h).
\]
Sums without a specified domain are over \(\mathbb Z\).
Symmetry gives \(\sum\Gamma(h,k)=-\sum h\Delta k\), and expansion gives \(\Delta(h^2)=2h\Delta h+2\Gamma(h)\).
The generator is bounded on both \(\ell^1\) and \(\ell^2\), so the flows from finite sets are differentiable there.
They take values in \([0,1]\), preserve their sums and tend uniformly to zero as \(t\to\infty\).

Set \(e(t)=\sum\Gamma(u_t)\) and \(E_U=\int_0^\infty\sum_{x\in U}\Gamma(u_t)(x)\,dt\) for \(U\subseteq\mathbb Z\).
Differentiation gives
\[
   \frac d{dt}\sum u^2=-2e(t),\qquad
   e'(t)=-2\sum|\partial_tu|^2,\qquad
   \frac d{dt}\sum u^3=-6\sum u\,\Gamma(u).
\]
The last identity uses \(\sum\Gamma(u^2,u)=2\sum u\,\Gamma(u)\) by reversing the directed edges.
Integrating, with integration by parts on finite intervals for \(te'(t)\), yields
\[
 E_{\mathbb Z}=s/2,\qquad
 \int_0^\infty t\sum|\partial_tu|^2\,dt\le s/4,\qquad
 \int_0^\infty\sum u\,\Gamma(u)\,dt=s/6 .                              \tag{4}
\]

For finite \(U\), put \(v=P_t\mathbf1_U\) and \(F_U=\int_0^\infty\sum v\,\Gamma(u)\,dt\).
Translation invariance and Jensen's inequality give \(\Gamma(u_t)\le P_{t/2}\Gamma(u_{t/2})\).
Sum on \(U\) and use symmetry and the change of variable \(t/2\) to get \(E_U\le2F_U\).
In particular \(E_S\le s/3\).
For a second bound, differentiate the mixed sum to obtain
\[
          \frac d{dt}\sum vu^2=-2\sum\Gamma(v,u^2)-2\sum v\,\Gamma(u).
\]
Since \(\Gamma(u^2)\le4\Gamma(u)\), Cauchy–Schwarz and (4) for both flows give
\[
      F_U\le\tfrac12 |U\cap S|+\sqrt{|U|s},
      \qquad E_U\le2F_U,\qquad E_{\mathbb Z\setminus S}\ge s/6 .       \tag{5}
\]

<a id="boundary"></a>
## A small boundary forces many large values outside

Assume for now that \(s\le T^{N/4}\) and the set \(B=(S+\mathcal B)\setminus S\) has \(|B|\le\delta s\).
On the region where \(u_t(x)\le a\), the contribution to \(E_{\mathbb Z}\) from \(P_t\mathbf1_B(x)\ge a\) is at most \(F_B/a\le\sqrt\delta\,s/a\).
On the rest of that region every neighbor satisfies \(u_t(x+b)\le 2a\).
Indeed \(\mathbf1_S(x+b)-\mathbf1_S(x)\le\mathbf1_B(x)\), and applying \(P_t\) preserves the inequality.
There \(\Gamma(u)=\Gamma(u,\min(u,2a))\), and the right side is nonnegative everywhere.
Its full integral is at most \(2as\), since for \(\Phi(r)=\int_0^r\min(y,2a)\,dy\) on \([0,1]\) we have
\[
       \frac d{dt}\sum\Phi(u)=-\sum\Gamma(u,\min(u,2a)),
       \qquad \Phi(1)\le 2a .
\]

Before \(t_0\) the total energy is at most \(t_0 e(0)\le 2Nt_0s=s/500\).
After \(T\) it is \(\tfrac12\sum u_T^2\le\tfrac12s^2\|p_T\|_\infty=o(s)\) by (3).
It follows from (5) that the set
\[
       G=\{x\notin S:u_t(x)>a\ \text{for some }t\in[t_0,T]\}
\]
satisfies
\[
 E_G\ge (1/6-\sqrt\delta/a-2a-1/500-o(1))s\ge s/10,
 \qquad |G|\ge s/400 .                                                \tag{6}
\]
The cardinality bound follows from (5) for finite \(G\) and holds immediately otherwise.

By (4), at most \(\eta s/a^2\) points have \(\int_0^\infty t|\partial_tu_t(x)|^2\,dt>a^2/(4\eta)\).
At every other point, Cauchy–Schwarz gives \(|u_r(x)-u_t(x)|\le a/2\) whenever \(|\log(r/t)|\le\eta\).
Thus each such point in \(G\) has \(u_t(x)\ge a/2\) on an interval inside \([t_0,T]\) of logarithmic length \(\eta\), since \(\log(T/t_0)>2\eta\).
By (6) and \(\eta/a^2=2^{-18}\), more than \(\delta s\) exterior points satisfy
\[
                  \int_{t_0}^T u_t(x)\,\frac{dt}{t}\ge a\eta/2 .      \tag{7}
\]

<a id="mass"></a>
## The mass and the translation to nonnegative indices

Define a symmetric measure on \(\mathbb Z\) by
\[
      m=\frac1Q\sum_{b\in\mathcal B}\delta_b
            +\frac1{4\log T}\int_{t_0}^T p_t\,\frac{dt}{t},
\]
where \(\delta_b\) denotes unit mass at \(b\).
For large \(Q\) its total is at most \(3/4\) because \(\log(T/t_0)\le2\log T\).
Its largest atom is \(O(1/Q)\) by (3).
For every \(S\) with \(s\le T^{N/4}\), more than \(\delta s\) exterior points satisfy \(m(x-S)\ge1/Q\).
Indeed this holds on \(B\) by the atoms, which suffices if \(|B|>\delta s\).
Otherwise (7) gives the assertion from the heat term, since \(p_t(x-S)=u_t(x)\) and \(a\eta/(8\log T)=1/Q\).

Restrict \(m\) to \([-L,L]\), losing at most \(2N e^{-2T}<1/(2Q)\) in mass by the bound on the coordinates of the walk.
Translate the restriction by \(L\), add \(Q^{-1}\delta_L\) and normalize the result to a probability \(w\).
The mass before normalization is between \(2N/Q\) and one, so the maximum atom is still \(O(1/Q)\).
The support lies in \([0,2L]\), where \(2L+1=(2H+1)^N=\exp(O(Q^2))\).

Let \(A=\{x\notin S:w(x-S)\ge1/(2Q)\}\).
Every exterior point \(x\) with \(m(x-S)\ge1/Q\) has \(x+L\in A\) or \(x\in(S-L)\setminus S\).
The latter set has size \(|(S+L)\setminus S|\le |A|\) by the added atom.
Consequently \(2|A|>\delta s\).
Since \((N/4)\log T\gg Q^2\), this proves (1) with \(\epsilon=\delta/2\) and an absolute \(c>0\).

## Assessment history

### Decision mass

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:59 |
| status | proved |
| reason | I accept the sharp order for unrestricted masses. The simultaneous outer boundary condition and heat flow force a large shift set even for the relaxed sum of logarithms. This does not impose the same cost on the particular rows selected for an integral quotient. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Origin](#origin) | Motivation from the two presentations and the logarithmic entropy bound. |
| statement | [Statement](#statement) | All quantifiers in (1) and (2), support and atom sizes, box cost, upper comparison and limits. |
| argument | [Walk](#walk) | Generator, Poisson laws, injective range, tails, maximum and integral in (3). |
| argument | [Energy](#energy) | Differentiation, symmetry, time integrals, Jensen and mixed estimates in (4)–(5). |
| argument | [Boundary](#boundary) | Clipping, two time tails, exterior cardinality and persistence through (6)–(7). |
| argument | [Mass](#mass) | Both boundary cases, truncation, translation losses, added atom and normalization. |
| dependency | [Shift set](Yin_C_G0147_v310.md#shifts) | Universal short-list estimate (2), mass range and box size at \(\tau=1/D\). |
| dependency | [Overlap](Yin_C_G0147_v310.md#affinity) | Gaussian fibers, inclusion and change of scale for the upper bound. |
| dependency | [Stages](Yin_C_G0147_v310.md#stages) | Mass removal, residual batch and choice of one stage. |
| dependency | [Excess](Yin_C_G0147_v310.md#bounds) | Early contributions, separation of later pairs and integrated excess. |
| dependency | [Radius](Yin_C_G0147_v310.md#cutoff) | Gaussian tail, averaging and translation for the finite box. |
| support | [Rounding](Yin_C_G0147_v310.md#rounding) | Entropy cost on the selected rows only. |
| support | [Digits](Yin_C_G0147_v293.md#digits) | Form of the analytic squared coefficient weights. |
| support | [Rows](Yin_C_G0147_v293.md#rows) | Rank selection, row count and logarithmic second moment bound. |
| support | [Two sections](Yin_C_G0986_v31.md#rows) | Use of the box estimate for each presentation separately. |
| support | [Parity](Yin_C_G0345_v924.md#correlation) | Cosets modulo twice the lattice and the arithmetic mean inequality. |
| support | [RS17](../audits/literature/RS17/readme.md#edition) | Recorded v3 normalization, Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3. |
| support | [R2554](../audits/reviews/Yin_R_G2554_v1.md#finding) | Existing independent coverage of C147 v310 through the upper comparison and entropy interface. |
| review | [R2752](../audits/reviews/Yin_R_G2752_v1.md#finding) | Independent review of both estimates, the finite measure, the comparison with the upper bound and the stated limitations. |

## Current assessment

[Selected decision](#decision-mass)
