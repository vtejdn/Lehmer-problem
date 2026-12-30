---
author: Yin
---

# Rational combinations of character lifts on symmetric return differences

<a id="origin"></a>
## Can a prescribed family produce a small primitive polynomial?

On 30 December 2026 UTC I proposed this project deduction as a strategy delegate for Sheng Yin and developed the argument as a proof delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S1](../strategies/Yin_S_G0001.md#ordered) concerns the surviving trace coordinate on the [symmetric inputs of C1001 v8](Yin_C_G1001_v8.md#statement).
For an actual nonzero input selected there, many characters have small readings on the same pair of words.
Can one take a linear combination of their lifts to obtain a primitive polynomial of small positive Mahler measure?

We use the number of lifts left by the [common choice in C1001 v5](Yin_C_G1001_v5.md#descent) to place a whole eligible subfamily in a rational hyperplane.
Its rational span avoids every direction giving a small output on any of the indicated symmetric inputs.
We also count the inputs after the additional conditioning and give necessary conditions for reaching the preceding record from the full group of lifts.
The earlier findings [R2877](../audits/reviews/Yin_R_G2877_v1.md#finding), [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding), [R2905](../audits/reviews/Yin_R_G2905_v1.md#finding) and [R2929](../audits/reviews/Yin_R_G2929_v1.md#finding) cover the inputs from C1001 v2, v5, v6 and v8, respectively.

<a id="statement"></a>
## A subfamily whose rational span avoids small primitive outputs

Use natural logarithms and the [one-variable formula of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_j(X-\gamma_j)\right)
   =\log|a|+\sum_j\log\max(1,|\gamma_j|),\qquad a\ne0,
\]
with roots counted with multiplicity.
For a nonzero polynomial \(G\) over \(\mathbb Q\) write \(m_{\rm prim}(G)\) for \(m\) of the primitive integral polynomial on its rational line with positive leading coefficient.
Removing any initial monomial preserves this value.

Take any sequence of monic irreducible reciprocal \(P\in\mathbb Z[X]\) with \(P(0)=1\), \(d=\deg P=2g\to\infty\) and \(0<\mu=m(P)\to0\).
For a root \(\alpha\) put
\[
 t=\alpha+\alpha^{-1},\qquad F_0=\mathbb Q(t),\qquad
 P(X)=X^g S(X+X^{-1}),\qquad N=d^2 .
\]
Choose one \(\beta_i\) of modulus at most one from each reciprocal pair and set
\[
 t_i=\beta_i+\beta_i^{-1},\qquad \delta_i=\beta_i-\beta_i^{-1},
 \qquad \ell_i=-\log|\beta_i|,\qquad 1\le i\le g .
\]
Thus \(\sum_i\ell_i=\mu\), and \(S\) is the monic minimal polynomial of \(t\) of degree \(g\) by [C1001 v2](Yin_C_G1001_v2.md#coordinates).
Use the representative of degree below \(g\) for each element of \(F_0=\mathbb Q[T]/(S)\).

**Lifts and readings.**
Use the [return law of C1001 v8](Yin_C_G1001_v8.md#statement).
For independent uniform sign words \(x,y\) of length \(N\) in ascending powers let \(p(N)=\Pr(x(\alpha)=y(\alpha))\) and \(\mathcal R=\log(1/p(N))\).
Condition on this equality, denote the resulting law by \(\Pr_N\), and put \(W=(x-y)/2\) and \(J=\{j:W_j=0\}\).
Use the ordered pairs of distinct positions \(v,j\) in \([0,N)\) to define
\[
\begin{gathered}
 T_i=\sum_{v\ne j}\Pr_N(v,j\in J)|\beta_i|^{2|v-j|},\qquad
 L_N=\left(\prod_i T_i\right)^{1/(2g)},\qquad
 \tau_d=\frac1d\sum_i\min\{1,1/d+d\ell_i\},\\
 \Delta=|\operatorname{disc}P|^{1/d},\qquad
 D=\bigl(|\operatorname{disc}P|\,|P(1)P(-1)|\bigr)^{1/(2d)},\qquad
 \lambda=\sqrt{2/\pi}.
\end{gathered}
\]
For \(f\in\mathbb Q[T]\) of degree below \(g\), allowing zero, set
\[
 w_i(f)=\overline{\frac{f(t_i)}{\delta_iS'(t_i)}},\qquad
 u_l(f)=\Re\sum_{i=1}^g\overline{w_i(f)}
                         (\beta_i^l-\beta_i^{-l}),\qquad
 U_d(w(f))_{jp}=u_{j+p+1}(f)\quad(0\le j,p<d).
\]
Choose a common power of two \(q\), common lengths and a group \(\mathcal W\) of lifts of distinct new characters as in [C1001 v5 (1)–(3)](Yin_C_G1001_v5.md#statement).
Here the group is the set retained together in the grouping step of v5, with no assumption of closure under addition.
In particular, each \(w\in\mathcal W\) equals \(w(f_w)\) for a unique nonzero \(f_w\in\mathbb Z[T]\) of degree below \(g\), with
\[
 \sum_i T_i|w_i|^2\le\lambda^2 q^2g,\qquad
                 L_N/(2\Delta)\le q<16L_N/D .                       \tag{1}
\]

**Rational combinations.**
Write \(H_j(X+X^{-1})=X^j+X^{-j}\) for \(j\ge1\), so \(H_1=T\), \(H_2=T^2-2\) and \(H_{j+1}=TH_j-H_{j-1}\) for \(j\ge2\).
Use \(\mathcal A=\{-2,-1,0,1,2\}\) and put
\[
 h(T)=\sum_{j=1}^r z_j H_j(T),\qquad
 b(X)=X^{g-1}h(X+X^{-1}),\qquad z\in\mathcal A^r,\quad 1\le r<g .
\]
Identify \(b\) with its \(d\) coefficients in ascending order, padded with zeros.
For \(f\) as above define
\[
 A_f=fh\bmod S,\qquad R_f=A_f^2\bmod S,\qquad
 \mathcal L(G)=X^{g-1}G(X+X^{-1})\quad(\deg G<g).
\]
Eventually one can make the choice in (1) and fix \(\mathcal F_*\subseteq\mathcal W\) of size \(2^g\) such that simultaneously for
\[
 1\le r\le r_*=\lfloor g/100\rfloor,\qquad
 z\in\mathcal A^r\setminus\{0\},\qquad
 0\ne f\in\operatorname{span}_{\mathbb Q}\{f_w:w\in\mathcal F_*\}
\]
all four outputs are nonzero and satisfy
\[
 \boxed{\quad
 \min_{G\in\{A_f,R_f,\mathcal L(A_f),\mathcal L(R_f)\}}
                   m_{\rm prim}(G)>B_d=\tfrac14\log d-\log\log d .
 \quad}                                                             \tag{2}
\]
The same subfamily works for every such \(r\) and is fixed before sampling.
The coefficients in the combination may depend on the input.
The square in \(R_f\) is taken after forming the combination.

**Actual inputs.**
Use the [additional resampling of C1001 v8](Yin_C_G1001_v8.md#sampling).
Independently of \(W\) choose \(k\) uniformly from \(1,\ldots,d-1\) and put
\[
 \mathcal G=\bigl(k,W|_{[0,(k-1)d)},W|_{[kd,(k+1)d)}\bigr),\qquad
 Z_p=W_{kd-1-p}\quad(0\le p<d).
\]
For \(a=g-1\) and \(I_r=\{a-j,a+j:1\le j\le r\}\) reveal
\[
 D_r(Z)=\bigl((Z_p)_{p\notin I_r},(Z_{a+j}-Z_{a-j})_{1\le j\le r}\bigr).
\]
Given \(\mathcal G,D_r(Z)\), draw \(\widetilde W\) independently of \(W\) with the same conditional return law and form \(\widetilde Z\) from it.
The reversed difference \(Z-\widetilde Z\) is \(b\) above with \(z_j=Z_{a+j}-\widetilde Z_{a+j}\).
Write \(P_r\) for the law of \(z\), averaging over \(k\) and the original weights of the revealed data.
For any prescribed \(2^g\)-element subfamily \(\mathcal F\subseteq\mathcal W\), or for \(\mathcal F=\mathcal W\), let
\[
 \mathcal Z_r(\mathcal F)=
 \left\{z\in\operatorname{supp}P_r\setminus\{0\}:
 \frac1{|\mathcal F|}\sum_{w\in\mathcal F}\|U_d(w)b/q\|_2^2
                         \le(256/\pi)\tau_d\right\}.
\]
Define \(\rho_*\) on \(\mathcal A\) in increasing order and its entropy by
\[
 \rho_*=(1,20,54,20,1)/96,\qquad
 \mathsf H(\rho_*)=-\sum_{j\in\mathcal A}\rho_*(j)\log\rho_*(j).
\]
With \(\mathsf D\) denoting relative entropy we have
\[
 \mathsf D(P_r\Vert\rho_*^{\otimes r})\le\frac{4\mathcal R}{d-1}.      \tag{3}
\]
Whenever \(r\to\infty\), \(r=o(d)\) and \(\mathcal R/(d-1)=o(r)\), uniformly over these choices of \(\mathcal F\),
\[
 \boxed{\begin{aligned}
 P_r(\mathcal Z_r(\mathcal F))&\ge\tfrac12-o(1),\\
 \log|\mathcal Z_r(\mathcal F)|&\ge r\bigl(\mathsf H(\rho_*)-o(1)\bigr).
 \end{aligned}}                                                     \tag{4}
\]
These choices of \(r\) exist by [C1001 v8 (2)](Yin_C_G1001_v8.md#sampling) and eventually satisfy \(r\le r_*\).
For each list counted in (4), at least half of \(\mathcal F\) satisfies \(\|U_d(w)b/q\|_2^2\le(512/\pi)\tau_d\) on this same input.
Every realization of the list has one suffix polynomial with
\[
 C_{\rm suf}(X)=\sum_{s=0}^{N-kd-d-1}
      (W_{kd+d+s}-\widetilde W_{kd+d+s})X^s,\qquad
 h(t_i)=-\beta_i^{3g}C_{\rm suf}(\beta_i)\quad(1\le i\le g).          \tag{5}
\]
In particular (2) holds throughout \(\mathcal Z_r(\mathcal F_*)\), including combinations restricted to the lifts meeting the individual reading bound.

**Preceding record.**
On shrinking strict records, the lifted trace polynomial of the preceding strict record has primitive measure strictly greater than \(\mu\) and eventually below \(B_d\).
Hence (2) excludes that direction for \(\mathcal F_*\).
For the full group we give [necessary bounds (12)](#records) on the integral multiplier of that direction when the sum of absolute coefficients of an integral combination is bounded.

<a id="surplus"></a>
## The number of lifts at common lengths

In [C1001 v5 (17)](Yin_C_G1001_v5.md#selection) the initial modulus \(M_0\) is the first power of two at least \(7.9L_N/D\).
The auxiliary geometric mean \(L_A\) there satisfies \((L_A/L_N)^2\le21/4+o(1)\).
The number of retained lifts before discarding zero is at least
\[
 (1-o(1))(\lambda e^{-1/4}M_0D/L_A)^g,\qquad
 \liminf \lambda e^{-1/4}M_0D/L_A
      \ge 7.9\sqrt{2/\pi}\,e^{-1/4}/\sqrt{21/4}>2.13 .
\]
For the last inequality, the bounds \(\pi<22/7\) and \(e<2.72\) used in v5 give a fourth power greater than \((79/10)^4(7/11)^2(25/68)(4/21)^2>(213/100)^4\).
The strict margin absorbs the prefactor and the loss of at most one zero lift, leaving at least \((2.13)^g\) nonzero lifts eventually.

The [halving and grouping in C1001 v5](Yin_C_G1001_v5.md#descent) preserve distinctness within each stopping modulus, since scaling back recovers the original indices including the last coordinate of period \(2M_0\).
There are at most \(2^{\lfloor g/20\rfloor}\) possible sets of qualifying shorter lengths.
There are \(O(\log d)\) stopping moduli since \(M_0<15.8L_N/D\), \(D\ge1\) and \(L_N\le N\) by \(T_i\le N^2\).
Every group retains the length \(N\) and at least \(\lfloor g/20\rfloor/5\) shorter lengths.
We can thus take a group, with all the bounds of v5 (1)–(3), satisfying for an absolute \(c_0>0\)
\[
                 |\mathcal W|\ge
     \frac{c_0(2.13)^g}{2^{g/20}\log d}.                             \tag{6}
\]

<a id="lags"></a>
## Integral coordinates of bounded size

Use \(u(f)=(u_1(f),\ldots,u_g(f))\).
For \(1\le l\le g\) let \(V_{l-1}(T)\) be the polynomial given by
\[
 V_{l-1}(X+X^{-1})=\frac{X^l-X^{-l}}{X-X^{-1}} .
\]
These are monic integral polynomials of successive degrees starting with \(1,T\) and continuing by the same recurrence as the \(H_j\).
For rational \(f\) the [interpolation pairing of C1001 v2 (6)](Yin_C_G1001_v2.md#discriminant) gives
\[
 u_l(f)=\sum_{i=1}^g\frac{f(t_i)V_{l-1}(t_i)}{S'(t_i)}
       =[T^{g-1}]\bigl(f V_{l-1}\bmod S\bigr).                       \tag{7}
\]
Indeed the factor \(\delta_i\) cancels and the sum is rational by interpolation of the remainder at the \(g\) distinct traces.
For \(f=T^j\) with \(0\le j<g\), (7) vanishes when \(j+l-1<g-1\) and equals one at equality.
All entries are integers since \(S\) is monic integral.
Reversing the columns makes the matrix triangular with diagonal one.
Thus \(u\) is a rational isomorphism carrying the integral coefficient lattice onto \(\mathbb Z^g\).

The [weight bound of C1001 v5 (10)](Yin_C_G1001_v5.md#scales) gives \(T_i\ge N^2/(5(1+N\ell_i))\ge1\) eventually since \(\ell_i\le\mu\).
By (1), \(q<16d^2\) and \(\|w\|_2\le\lambda q\sqrt g\).
For \(1\le l\le g\) the difference of the two powers of \(\beta_i\) has modulus at most \(2e^{g\mu}\).
It follows that
\[
 \|u(f_w)\|_\infty\le 2\sqrt g\,e^{g\mu}\|w\|_2
       \le U,\qquad U=\left\lceil32\lambda d^2g e^{g\mu}\right\rceil
       =\exp(o(g)).                                                  \tag{8}
\]
The last equality uses \(\mu\to0\).
The lifts in (6) therefore give distinct nonzero integral vectors in this box.

<a id="lines"></a>
## Counting directions before choosing a subfamily

For nonzero \(z\) and \(r<g\), the polynomial \(h\) is nonzero of degree below \(g\), since the \(H_j\) are monic of degree \(j\).
Consequently \(h(t)\ne0\).
For nonzero rational \(f\) of degree below \(g\), the [trace coordinate identity of C1001 v8 (7)](Yin_C_G1001_v8.md#order) extends to \(f\) by the same multiplication,
\[
 \alpha^{1-g} f(t)b(\alpha)=f(t)h(t)=A_f(t)\in F_0^\times,\qquad
                       R_f(t)=A_f(t)^2 .
\]
The other coordinate in the basis \(1,\alpha\) of \(\mathbb Q(\alpha)\) over \(F_0\) vanishes.
The involution \(\alpha\mapsto\alpha^{-1}\) fixes \(A_f(t)\), which gives the displayed relative norm.
The [lift of C1001 v6](Yin_C_G1001_v6.md#order) is injective over \(\mathbb Q\), so all four polynomials are nonzero.

Call a rational line in the space of \(u(f)\) forbidden if some \(z,r\) in (2) give an output with \(m_{\rm prim}\le B_d\) on this line.
This property is independent of the nonzero representative, since scaling \(f\) scales \(A_f\) linearly and \(R_f\) quadratically.
Write \(\mathscr D\) for the set of forbidden lines and \(J_0=|\mathscr D|\).
By [C1001 v6 (7)](Yin_C_G1001_v6.md#count) the number of possible small primitive representatives of degree at most \(d\) is bounded by
\[
               \exp\bigl(O(d/(\log d)^{3/2}+(\log d)^2)\bigr)
                    =\exp(o(g)).
\]
This bound includes repeated factors, zero roots and constants.
It covers both the ordinary representatives of degree at most \(g-1\) and the lifts of degree at most \(2g-2\).

Fix a nonzero \(h\) in this range.
A prescribed output line pulls back through \(\mathcal L\) to at most one line because \(\mathcal L\) is injective.
Multiplication by \(h(t)\) on \(F_0\) is a rational isomorphism, so a specified line of \(A_f\) determines one line of \(u(f)\).
For a specified line of \(R_f\) there are at most \(g\) possible lines of \(A_f\).
Indeed, if the inverse image is nonempty, choose \(y_0\in F_0^\times\) whose square lies on the specified line.
Divide representatives of the inverse lines by \(y_0\) to obtain elements \(v_i\) on distinct rational lines with \(v_i^2\in\mathbb Q^\times\).
For \(i\ne j\), rationality of \(v_i v_j\) would make \(v_i/v_j\) rational.
Thus \(v_i v_j\) has degree two over \(\mathbb Q\), with opposite conjugates since its square is rational.
By transitivity of the trace and rationality of the squares we obtain
\[
 \operatorname{Tr}_{F_0/\mathbb Q}(v_i v_j)=0\quad(i\ne j),\qquad
 \operatorname{Tr}_{F_0/\mathbb Q}(v_i^2)=g v_i^2\ne0 .
\]
Pairing a rational linear relation with each \(v_i\) under this trace proves linear independence and gives the bound.

Padding shorter lists with zeros accounts for all \(r\le r_*\) with at most \(5^{r_*}\) lists.
Taking the union over lists and the four outputs gives
\[
                 J_0\le 5^{g/100}\exp(o(g)).                         \tag{9}
\]
This count includes the full alphabet before any test of realizability.

<a id="kernel"></a>
## Choosing a common rational hyperplane

Let \(M=2^{\lfloor g/32\rfloor}\) and take independent uniform vectors \(a',a''\) in \(\{0,\ldots,M-1\}^g\).
Put \(L(x)=(a'-a'')\cdot x\).
For every integral vector \(x\) in (8), the integer \(a'\cdot x\) takes at most \(1+(M-1)gU\) values by the length of its range.
The sum of the squares of their probabilities gives
\[
                        \Pr(L(x)=0)\ge\frac1{1+MgU} .
\]
For \(x\) outside the forbidden lines and nonzero, choose a nonzero representative \(y\) of any forbidden line.
Some two columns of the matrix with rows \(x,y\) are independent.
Fix \(a''\) and all the entries of \(a'\) outside those columns.
At most one choice of the two remaining entries solves both equations, so
\[
                     \Pr(L(x)=L(y)=0)\le M^{-2}.
\]
It follows by summing over the forbidden lines that
\[
 \Pr\bigl(L(x)=0,\ \ker L\text{ contains no forbidden line}\bigr)
              \ge \frac1{1+MgU}-\frac{J_0}{M^2}.                    \tag{10}
\]

A rational line contains at most \(2U\) nonzero integral vectors in the box, by projection onto any coordinate nonzero on the line.
Count the lifts in \(\ker L\) when the kernel avoids every forbidden line and assign the count zero otherwise.
By (10) the expectation is eventually at least
\[
           (|\mathcal W|-2UJ_0)
                    \left(\frac1{1+MgU}-\frac{J_0}{M^2}\right).
\]
In fact \(5^{1/100}<2^{1/32}\) and \(2^{1+1/20+1/32}<2.13\), equivalently \(5^{32}<2^{100}\) and \(2^{173}100^{160}<213^{160}\).
By (6), (8) and (9) these inequalities give
\[
  \frac{J_0(1+MgU)}{M^2}\longrightarrow0,\qquad
  \frac{2UJ_0}{|\mathcal W|}\longrightarrow0,\qquad
  \frac{|\mathcal W|}{2^g(1+MgU)}\longrightarrow\infty .
\]
The expected count exceeds \(2^g\).
There is at least one forbidden line eventually, since \(h=H_1\) and \(f(t)=1/h(t)\) give \(A_f=1\) and \(B_d\ge0\).
Thus the successful \(L\) is nonzero.
Take any \(2^g\) of the surviving lifts as \(\mathcal F_*\).
By (7) their entire rational span in the \(u\) coordinates lies in the same kernel.
This proves (2).

<a id="law"></a>
## The reference law after revealing the paired differences

Use \(P_1^\circ,Q_1^\circ\) for the actual and reference laws of \((\mathcal G,Z)\) in [C1001 v8 (10)](Yin_C_G1001_v8.md#collision).
Under \(Q_1^\circ\) retain the law of \(\mathcal G\) and draw \(Z\) independently with law \(\nu^{\otimes d}\), where \(\nu=(1,2,1)/4\) on \(-1,0,1\).
The one-block comparison, averaged over \(k\), gives
\[
           \mathsf D(P_1^\circ\Vert Q_1^\circ)\le2\mathcal R/(d-1).
\]
Here \(\mathsf D(P\Vert Q)=\sum_{x:P(x)>0}P(x)\log(P(x)/Q(x))\) for finite laws with \(P\) supported on the support of \(Q\).
Use the [finite entropy identities of C1001 v5](Yin_C_G1001_v5.md#entropy).

Write \(V=(\mathcal G,D_r(Z))\).
Under each law first draw \(V\) with its own marginal distribution and then draw two conditionally independent blocks given \(V\).
In particular, writing \(p_v\) for the actual mass function of \(Z\) given \(V=v\), the actual list law is exactly
\[
 P_r(z)=\sum_{v:P_1^\circ(V=v)>0}P_1^\circ(V=v)
       \sum_{Z_1-Z_2=b(z)}p_v(Z_1)p_v(Z_2),
\]
where \(b(z)\) is the padded coefficient vector in the statement.
The weights of the data occur to the first power.
Both draws under the actual law can be completed to return words by their conditional laws.
Let \(\mathcal S_d\) be the support of the difference of two reversed blocks drawn conditionally independently given \(\mathcal G\) alone, averaging over these data.
The [support identity in C1001 v8](Yin_C_G1001_v8.md#sampling) gives
\[
 \{b(z):z\in\operatorname{supp}P_r\}
     =\mathcal S_d\cap\{b(z):z\in\mathcal A^r\}.
\]
In particular the center and every position outside \(I_r\) vanish on both sides.

Let \(D_0\) be the relative entropy of the two marginals of \(V\), and \(D_1\) the mean relative entropy of the conditional block laws with the actual weights of \(V\).
Factoring the joint masses into marginal and conditional masses gives \(D_0+D_1=\mathsf D(P_1^\circ\Vert Q_1^\circ)\), since \(V\) adds only deterministic data.
For the two draws the cost becomes \(D_0+2D_1\le 4\mathcal R/(d-1)\).
Passing to the list drops a nonnegative conditional cost.

Under the reference law the \(r\) digit pairs are independent before revealing their differences.
The supplied outside digits are independent of them, and conditioning on the tuple of differences conditions each pair separately.
For one pair \((X,Y)\) the difference \(v=X-Y\) has masses \((1,4,6,4,1)/16\).
Conditional on \(v\), the contribution to \(z_j\) is the difference of two independent copies of \(X\) with that conditional law.
When \(v=0\) the conditional law of \(X\) is \((1,4,1)/6\), giving difference masses \((1,8,18,8,1)/36\).
When \(|v|=1\) it is uniform on two adjacent digits, giving \((0,1,2,1,0)/4\).
When \(|v|=2\) it is deterministic.
Averaging these three cases gives
\[
 \frac6{16}\frac{(1,8,18,8,1)}{36}
 +\frac8{16}\frac{(0,1,2,1,0)}4
 +\frac2{16}(0,0,1,0,0)=\rho_* .
\]
The difference tuple has product law under the reference experiment, so averaging over it gives \(\rho_*^{\otimes r}\) for the list.
This proves (3).
The actual return condition can still couple the entries of \(z\).

<a id="count"></a>
## A lower bound on the number of actual lists

For every \(w\in\mathcal W\), the [conditional variance bound of C1001 v8 (4)](Yin_C_G1001_v8.md#variance) bounds the mean of \(\|U_d(w)b/q\|_2^2\) by \((128/\pi)\tau_d\).
Average this inequality over a fixed \(\mathcal F\) on the same input and use Markov's inequality at twice the bound.
Subtracting the [collision bound of C1001 v8 (5)](Yin_C_G1001_v8.md#collision) gives
\[
 p=P_r(\mathcal Z_r(\mathcal F))
 \ge \frac12-\frac{2\mathcal R/(d-1)+\log2}{r\log(8/5)} .
\]
The averaging uses only the individual estimates, so it applies also to the full group \(\mathcal W\).
For each list in this event, Markov's inequality on the uniform law of \(w\in\mathcal F\) gives the individual bound for at least half the lifts.

For a finite cardinality estimate suppose \(p>0\), put \(Q=\rho_*^{\otimes r}\), and let \(P_E\) be \(P_r\) conditioned on \(E=\mathcal Z_r(\mathcal F)\).
Writing \(D_E=\mathsf D(P_E\Vert Q)\), we have
\[
 D_E\le \Xi_p=\frac{4\mathcal R/(d-1)+\log2}{p}.
\]
Indeed the \(p,1-p\) weighted mean of the two relative entropies for \(E\) and its complement against \(Q\) equals \(\mathsf D(P_r\Vert Q)\) plus the binary entropy of \(p\).
An event of weight zero contributes zero.

Set \(I(z)=-\log Q(z)\), \(Y=r\mathsf H(\rho_*)-I\) and \(\psi(s)=\log\mathbb E_Q e^{sY}\).
The variable \(Y\) is a sum of independent centered variables, each with range of length \(\log54\).
For one summand \(Y_1\) the second derivative of \(\log\mathbb E_Q e^{sY_1}\) is its variance under the law with density \(e^{sY_1}/\mathbb E_Q e^{sY_1}\) with respect to \(Q\).
This follows by differentiating the finite sum twice.
The variance is at most \((\log54)^2/4\) by bounding the squared distance to the midpoint of the range.
Adding the derivatives and integrating from \(\psi(0)=\psi'(0)=0\) gives \(\psi(s)\le rs^2(\log54)^2/8\) for \(s>0\).
Nonnegativity of the relative entropy of \(P_E\) against the law \(e^{sY-\psi(s)}Q\) gives \(s\mathbb E_{P_E}Y\le D_E+\psi(s)\).
Minimizing the resulting bound over \(s>0\), with the limit at zero if \(D_E=0\), yields
\[
 \log |E|\ge\mathsf H(P_E)=\mathbb E_{P_E}I-D_E
 \ge r\mathsf H(\rho_*)-(\log54)\sqrt{r \Xi_p/2}-\Xi_p .                 \tag{11}
\]
The first inequality follows by comparison with the uniform law on \(E\).
Under the hypotheses of (4), \(p\ge1/2-o(1)\) and \(\Xi_p=o(r)\), proving the asserted lower bound.
This gives no matching upper bound on the support size.

For each realizing pair, the shared prefix and shared block cancel in the difference of evaluations at \(\beta_i\).
Both evaluations vanish by irreducibility.
Dividing by \(\beta_i^{kd}\) gives the [identity of C1001 v8 (6)](Yin_C_G1001_v8.md#suffix),
\[
 0=\beta_i^{-1}b(\beta_i^{-1})+\beta_i^d C_{\rm suf}(\beta_i)
   =\beta_i^{-g}h(t_i)+\beta_i^d C_{\rm suf}(\beta_i).
\]
This proves (5) with \(d+g=3g\), including the points on the circle.
An empty suffix forces \(h=0\) because it gives \(g\) distinct zeros of a polynomial of degree below \(g\).
The count in (4) averages over the position \(k\).

<a id="records"></a>
## The preceding strict record as a prescribed direction

Suppose now that \(P\) runs through shrinking [strict records of C933 v35 (9)](Yin_C_G0933_v35.md#records), with that reduction covered by [R1890](../audits/reviews/Yin_R_G1890_v1.md#finding).
Write \(\mathfrak m_n\) for the least positive total logarithmic measure through degree \(n\), so \(\mu=\mathfrak m_d<\mathfrak m_{d-1}\).
Then \(\mathfrak m_{d-1}\to0\) since the minima decrease weakly and the sequence contains arbitrarily small positive minima.
Let \(d_-\) be the least degree attaining \(\mathfrak m_{d-1}\).
Eventually \(d_->0\) since the minimum for constants is \(\log2\), and \(\mathfrak m_{d_-}<\mathfrak m_{d_- - 1}\) by the choice of \(d_-\).
The reduction in C933 v35 makes a minimizer \(P_-\) at that degree monic, irreducible and reciprocal after a sign choice.
Here the [Smy71 threshold on printed p. 169](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) used in that reduction applies to the monic irreducible minimizer with root different from zero and one and \(\exp(\mathfrak m_{d-1})<\theta_0\), where \(\theta_0>1\) solves \(x^3-x-1=0\).
We use the [retained inspection of the published proof](../audits/literature/Smy71/Yin_U001.md#smy71-u001) at this scope.

Thus \(d_-=2g_-\le d-2\).
Grouping the equal reciprocal coefficients using the monic \(H_j\) gives a monic \(K_-\in\mathbb Z[T]\) of degree \(g_-<g\) with
\[
 P_-(X)=X^{g_-}K_-(X+X^{-1}),\qquad
 \mathcal L(K_-)=X^{g-1-g_-}P_-(X),\qquad
 m_{\rm prim}(\mathcal L(K_-))=\mathfrak m_{d-1}>\mu .
\]
This value is eventually below \(B_d\), so (2) excludes even this lifted direction for \(\mathcal F_*\).

Take \(r\) as in (4) and a list in \(\mathcal Z_r(\mathcal W)\).
Use the full group from (6) to define
\[
 \mathcal W_h=\{w\in\mathcal W:\|U_d(w)b/q\|_2^2\le(512/\pi)\tau_d\},
 \qquad
 \Gamma_h=\sum_{w\in\mathcal W_h}\mathbb Z f_w(t)\subseteq\mathbb Z[t].
\]
The integers \(c\) with \(cK_-(t)\in h(t)\Gamma_h\) form a subgroup of \(\mathbb Z\).
Put \(c_h=\infty\) for the zero subgroup, and otherwise let \(c_h\) be its positive generator.
Since \(h(t)\) is nonzero, \(c_h<\infty\) is equivalent to \(K_-(t)/h(t)\) belonging to the rational span of \(\Gamma_h\), by clearing denominators.
For a real \(C>0\), suppose some integers \(n_w\) with \(\sum_{w\in\mathcal W_h}|n_w|\le C\) give
\[
 f=\sum_{w\in\mathcal W_h} n_w f_w,\qquad
                    h(t)f(t)=cK_-(t),\qquad c\in\mathbb Q^\times.
\]
Then \(c\) is integral by taking representatives below degree \(g\) and using monicity of \(K_-\).
In particular \(c_h\) divides \(|c|\).
Necessary bounds are
\[
 \begin{aligned}
 c_h\le |c|&\le64C\lambda e^{2\mu}\sqrt{dr},\\
 c_h|K_-(t_i)|&\le
 \frac{2C\lambda q\sqrt{g/T_i}\,|\delta_iS'(t_i)|e^{-3g\ell_i}}
      {1-e^{-\ell_i}}\qquad(\ell_i>0).
 \end{aligned}                                                       \tag{12}
\]

Indeed the triangle inequality gives
\[
 \left(\sum_i T_i|w_i(f)|^2\right)^{1/2}\le C\lambda q\sqrt g,\qquad
 \|U_d(w(f))b/q\|_2\le C\sqrt{(512/\pi)\tau_d}.
\]
Using \(\prod_i|\delta_i S'(t_i)|=\Delta^g\) from [C1001 v2 (5)–(7)](Yin_C_G1001_v2.md#discriminant), the geometric mean of the weighted squares gives
\[
 |N_{F_0/\mathbb Q} f(t)|^{1/g}\le C\lambda q\Delta/L_N .
\]
The [block estimate of C1001 v8 (12)](Yin_C_G1001_v8.md#content) gives \(|N_{F_0/\mathbb Q} h(t)|^{1/g}\le4e^{2\mu}\sqrt{dr/\Delta}\) for the indicated digits.
Since \(K_-(t)\) is a nonzero algebraic integer, its absolute norm is at least one.
Taking norms in the equation for \(c\) gives
\[
 |c|\le 4C\lambda q e^{2\mu}\sqrt{dr\Delta}/L_N
       \le64C\lambda e^{2\mu}\sqrt{dr}
\]
by (1) and \(D\ge\sqrt\Delta\).
For each \(i\) the same equation gives \(cK_-(t_i)=-f(t_i)\beta_i^{3g}C_{\rm suf}(\beta_i)\) by (5).
The weighted bound implies \(|f(t_i)|\le C\lambda q\sqrt{g/T_i}\,|\delta_iS'(t_i)|\).
The suffix digits have absolute value at most two, giving \(|C_{\rm suf}(\beta_i)|\le2/(1-e^{-\ell_i})\) when \(\ell_i>0\).
This proves (12) with the same suffix for all traces.
Finiteness of \(c_h\) alone supplies no bound on the sum of absolute coefficients in a representation.

<a id="limits"></a>
## Scope of the obstruction

For each sufficiently late polynomial we found one eligible subfamily for which every nonzero rational combination fails the small measure test on every indicated nonzero list.
The count in (4) applies also to this subfamily and uses the actual conditional sampling.
On the assumed shrinking sequence, the common estimates alone cannot guarantee success for an arbitrary prescribed subfamily.
The argument leaves open what can be achieved with the full group or with a subfamily chosen to reach a particular direction.
It concerns \(A_f\), the square of \(A_f\) reduced modulo \(S\), and their lifts, with primitive normalization and optional removal of initial monomials.
Taking linear combinations of separately formed squares or extracting other polynomial factors lies outside this conclusion.

The test (12) leaves the existence of a bounded representation in the full group open.
Reaching the preceding record would give equality with the least positive measure through degree \(d-1\).
A contradiction by a competitor of degree below \(d\) requires a positive measure strictly below that minimum, for which \(0<m\le\mu\) suffices.
Producing such a competitor by the [earlier degree comparison of C1001 v8](Yin_C_G1001_v8.md#limits) remains open for a family chosen for that purpose.

## Assessment history

### Decision simultaneous-span

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:59 |
| status | proved |
| reason | I adopt (1)–(5) and (12) after R2932. I checked the order of the common choice before sampling, the hyperplane argument with all rational combinations including the square taken afterwards, the reference digits and the distinction between the preceding record and a strict competitor. I also checked Hoe63 on printed p. 22 for the attribution in (11). The proof there in this file is self-contained. The particular subfamily need not exhaust the available lifts, and the argument does not treat combinations of separately formed squares. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v9](#statement) | On the indicated shrinking sequence a single eligible subfamily excludes all small primitive directions throughout its rational span on the specified symmetric inputs. Actual lists remain abundant and a bounded representation in the full group must satisfy (12). |
| argument | [Available lifts](#surplus) | Exponential surplus at common lengths. |
| argument | [Integral coordinates](#lags) | Bounded lag coefficients. |
| argument | [Primitive outputs](#lines) | Counting possible directions, including squares after combination. |
| argument | [Rational hyperplane](#kernel) | One choice for every input in the given range. |
| argument | [Conditional law](#law) | Entropy bound for paired digits. |
| argument | [Actual inputs](#count) | Exponential count with common small readings and one suffix. |
| argument | [Preceding record](#records) | Strict degree comparison and necessary conditions on a representation. |
| argument | [Scope](#limits) | Quantifiers on the subfamily and the allowed operations. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic measure with the leading term. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#coordinates) | Trace field and character lifts. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#discriminant) | Character normalization and volume. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#statement) | Choice of common characters. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#selection) | Bounds for the simultaneous selection. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#scales) | Range of scales and determinant parameters. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#entropy) | Entropy losses at common lengths. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#order) | Size of the integral lag coordinates. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#count) | Counting primitive directions. |
| dependency | [C1001 v8](Yin_C_G1001_v8.md#statement) | Symmetric return construction and record comparison. |
| dependency | [C1001 v8](Yin_C_G1001_v8.md#sampling) | Conditioning the two words. |
| dependency | [C1001 v8](Yin_C_G1001_v8.md#order) | Integral representatives. |
| dependency | [C1001 v8](Yin_C_G1001_v8.md#collision) | Cost in the return law. |
| dependency | [C1001 v8](Yin_C_G1001_v8.md#variance) | Small readings after conditioning. |
| dependency | [C1001 v8](Yin_C_G1001_v8.md#suffix) | A single suffix for all conjugates. |
| dependency | [C1001 v8](Yin_C_G1001_v8.md#content) | Norm estimate for the digit input. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record reduction. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Nonreciprocal gap used for the previous strict record. |
| support | [Hoe63](../audits/literature/Hoe63/Yin_U001.md#independent-sum) | Exponential moment bound on printed p. 22, (4.16) with width log 54 in (11). The argument here proves it directly. |
| support | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Circle formula and boundary terms for total measure. |
| support | [C1001 v5](Yin_C_G1001_v5.md#descent) | Earlier character descent. |
| review | [R2932](../audits/reviews/Yin_R_G2932_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-simultaneous-span)
