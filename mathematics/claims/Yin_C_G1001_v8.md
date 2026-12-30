---
author: Yin
---

# Selecting symmetric differences of actual return words with a short trace polynomial

<a id="origin"></a>
## Forcing one coordinate to vanish

On 30 December 2026 UTC I proposed this project deduction as a strategy delegate for Sheng Yin and developed the argument as a proof delegate under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [ordered returns in S1](../strategies/Yin_S_G0001.md#ordered) leave the problem of selecting exceptional inputs among the [many actual block differences with small readings](Yin_C_G1001_v5.md#inputs).
The [two coordinates in C1001 v6](Yin_C_G1001_v6.md#order) recover the input multiplied by a character polynomial in the trace order.
The earlier reviews [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding) and [R2905](../audits/reviews/Yin_R_G2905_v1.md#finding) cover the inputs from C1001 v5 and v6, respectively.

We select actual pairs by revealing differences within a single block before drawing a second word.
The selected block difference has one zero coordinate for every character, and the same suffix controls its values at all interior roots.
For the remaining coordinate we give a content bound and a test for a prescribed rational direction.

<a id="statement"></a>
## Symmetric inputs on the original support

Use natural logarithms and the [one-variable formula of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
 m\left(a\prod_j(X-\gamma_j)\right)
   =\log|a|+\sum_j\log\max(1,|\gamma_j|),\qquad a\ne0,
\]
with multiplicities.
Take a sequence of monic irreducible reciprocal \(P\in\mathbb Z[X]\) with \(P(0)=1\), \(d=\deg P=2g\to\infty\) and \(0<\mu=m(P)\to0\).
For a root \(\alpha\) put
\[
 \begin{gathered}
 F=\mathbb Q(\alpha),\quad t=\alpha+\alpha^{-1},\quad
 F_0=\mathbb Q(t),\quad P(X)=X^gS(X+X^{-1}),\quad N=d^2,\\
 \Delta=|\operatorname{disc}P|^{1/d},\quad \eta=\log(d/\Delta),\quad
 D=\bigl(|\operatorname{disc}P|\,|P(1)P(-1)|\bigr)^{1/(2d)},\quad
 \lambda=\sqrt{2/\pi}.
 \end{gathered}
\]
Choose one \(\beta_i\) of modulus at most one from each reciprocal pair and set \(t_i=\beta_i+\beta_i^{-1}\), \(\delta_i=\beta_i-\beta_i^{-1}\) and \(\ell_i=-\log|\beta_i|\).
Then \(\sum_i\ell_i=\mu\).

Use the [length \(d\) experiment of C1001 v5](Yin_C_G1001_v5.md#statement).
For two independent uniform sign words \(x,y\) of length \(N\) in ascending powers let \(p(N)=\Pr(x(\alpha)=y(\alpha))\) and \(\mathcal R=\log(1/p(N))\).
Condition on this equality, denote the resulting law by \(\Pr_N\), and set \(W=(x-y)/2\) and \(J=\{j:W_j=0\}\).
Independently choose \(k\) uniformly from \(1,\ldots,d-1\).
Write
\[
 \mathcal G=\bigl(k,W|_{[0,(k-1)d)},W|_{[kd,(k+1)d)}\bigr),\qquad
 Z_p=W_{kd-1-p}\quad(0\le p<d).
\]
Given \(\mathcal G\), draw \(W'\) conditionally independently of \(W\) with the same conditional law.
Let \(Z'\) be its corresponding reversed block and \(\sigma\) the law of \(B=Z-Z'\), with support \(\mathcal S_d\subseteq\{-2,-1,0,1,2\}^d\).
Write \(b(X)=\sum_{p=0}^{d-1}b_pX^p\) for the polynomial of a vector \(b\).

Use the weights
\[
 T_i=\sum_{v\ne j}\Pr_N(v,j\in J)|\beta_i|^{2|v-j|},\qquad
 L_N=\left(\prod_i T_i\right)^{1/(2g)},\qquad
 \tau_d=\frac1d\sum_i\min\{1,1/d+d\ell_i\},
\]
summing over ordered pairs of positions in \([0,N)\).
Take the common power of two \(q\) and family \(\mathcal W\) of more than \(2^g\) lifts of distinct new characters supplied by C1001 v5, writing \(q\) for its modulus \(m\).
Fix any \(\mathcal F\subseteq\mathcal W\) of size \(2^g\) before choosing the input.
Use the [representation in C1001 v6, (1)–(2)](Yin_C_G1001_v6.md#statement) with \(f_w\in\mathbb Z[T]\) nonzero of degree below \(g\),
\[
 \begin{gathered}
 w_i=\overline{f_w(t_i)/(\delta_i S'(t_i))},\qquad
 \sum_i T_i|w_i|^2\le\lambda^2 q^2 g,\qquad
 L_N/(2\Delta)\le q<16L_N/D,\\
 (U_d(w))_{jp}=\Re\sum_i\overline{w_i}
    (\beta_i^{j+p+1}-\beta_i^{-j-p-1})\qquad(0\le j,p<d),\\
 \mathcal B_0=\left\{b\in\mathcal S_d:
   2^{-g}\sum_{w\in\mathcal F}\|U_d(w)b/q\|_2^2
                         \le(256/\pi)\tau_d\right\}.
 \end{gathered}                                                       \tag{1}
\]

Choose integers \(r\) with
\[
 1\le r\le g-1,\qquad r\to\infty,\qquad r=o(d),\qquad
                         \mathcal R/(d-1)=o(r).                      \tag{2}
\]
Such choices exist on every sequence above.
Put \(a=g-1\) and \(I_r=\{a-j,a+j:1\le j\le r\}\).
For one block \(Z\) define the data
\[
       D_r(Z)=\bigl((Z_p)_{p\notin I_r},\quad
                       (Z_{a+j}-Z_{a-j})_{1\le j\le r}\bigr).
\]
Keep the original joint law of \(k,W\).
Given \(\mathcal G,D_r(Z)\), draw \(\widetilde W\) independently of \(W\) from the conditional law of \(W\) given these data, including the return condition.
Write \(\widetilde Z\) for its reversed block and \(\widetilde\sigma\) for the law of \(\widetilde B=Z-\widetilde Z\).
Denote probabilities and expectations for this sampling by \(\widetilde{\Pr}\) and \(\widetilde{\mathbb E}\).

Define \(H_1(T)=T,\ H_2(T)=T^2-2,\ H_{j+1}=TH_j-H_{j-1}\) for \(j\ge2\), so \(H_j(X+X^{-1})=X^j+X^{-j}\) for \(j\ge1\).
Let \(\mathcal V_r\) be the set of coefficient vectors of the polynomials
\[
 b(X)=X^{g-1}h(X+X^{-1}),\qquad
 h(T)=\sum_{j=1}^r z_jH_j(T),\qquad z_j\in\{-2,-1,0,1,2\}.           \tag{3}
\]
The two digits at \(a-j,a+j\) both equal \(z_j\).
All other digits, including the center, are zero.

**Selection.**
The support of \(\widetilde\sigma\) is exactly \(\mathcal S_d\cap\mathcal V_r\).
For each \(w\in\mathcal W\) and each eligible \(k\) we have
\[
 \widetilde{\mathbb E}\bigl(\|U_d(w)\widetilde B/q\|_2^2\mid k\bigr)
                         \le (128/\pi)\tau_d .                      \tag{4}
\]
Averaging over the original uniform choice of \(k\) gives
\[
 \boxed{\begin{aligned}
 \widetilde{\Pr}(\widetilde B=0)
   &\le \frac{2\mathcal R/(d-1)+\log2}{r\log(8/5)}=o(1),\\
 \widetilde\sigma(\mathcal B_0\setminus\{0\})&\ge\tfrac12-o(1),
                  \qquad \sigma(\mathcal V_r)=o(1).
 \end{aligned}}                                                     \tag{5}
\]
In particular, for every prescribed \(\mathcal F\) there is eventually a nonzero actual input satisfying (1) and (3) with the same \(b\) for all terms of the average.

**Values and content.**
For any realization with \(\widetilde B=b\ne0\) put
\[
 C_{\rm suf}(X)=\sum_{s=0}^{N-kd-d-1}
            (W_{kd+d+s}-\widetilde W_{kd+d+s})X^s ,
\]
using zero for an empty sum.
For the \(h\) in (3) one has
\[
 \boxed{\quad h(t_i)=-\beta_i^{3g}C_{\rm suf}(\beta_i),\qquad
 |h(t_i)|\le \frac{2e^{-3g\ell_i}}{1-e^{-\ell_i}}\quad(\ell_i>0).\quad}
                                                                     \tag{6}
\]
The equality holds for all \(i\).

For every \(f=f_w\) or \(f=f_w-f_{w'}\) with \(w,w'\in\mathcal F\) distinct in the second case, define integral coordinates \(A_f,C_f\) and a relative norm \(R_f\) of degree below \(g\) by
\[
 \alpha^{1-g}f(t)b(\alpha)=A_f(t)+\alpha C_f(t),\qquad
 R_f=(A_f^2+T A_f C_f+C_f^2)\bmod S.
\]
For every nonzero \(b\in\mathcal V_r\) one has simultaneously
\[
 C_f=0,\qquad A_f=fh\bmod S\ne0,\qquad R_f=A_f^2\bmod S\ne0.          \tag{7}
\]
Write \(A_f=cK\) with \(K\in\mathbb Z[T]\) primitive of positive leading coefficient and \(c\in\mathbb Z\setminus\{0\}\).
Eventually
\[
 \boxed{\begin{aligned}
 \frac{|c|}{q}
   &\le 8\lambda e^{2\mu}\frac{\sqrt{dr\Delta}}{L_N}
    \le 8\sqrt5\,\lambda e^{2\mu}e^{-\eta/2}
                \sqrt{\frac rd\left(\frac1d+2\mu\right)},\\
 |c|&\le128\lambda e^{2\mu}\sqrt{dr}.
 \end{aligned}}                                                     \tag{8}
\]
The same absolute content applies to \(\mathcal L(A_f)=X^{g-1}A_f(X+X^{-1})\).
The least positive integer clearing \(A_f/q\) or its lift is \(q/\gcd(q,|c|)\), which tends to infinity.

**Test for a prescribed direction.**
Given any such \(f\) and any primitive \(K\in\mathbb Z[T]\) of positive leading coefficient and degree below \(g\), expand
\[
       \frac{K(t)}{f(t)}
          =u_0+\sum_{j=1}^{g-1}u_jH_j(t),\qquad u_j\in\mathbb Q.     \tag{9}
\]
A nonzero \(b\in\mathcal V_r\) with \(A_f\) on the rational line of \(K\) exists precisely when \(u_0=0\), \(u_j=0\) for all \(j>r\) in (9), and the primitive integer vector in the direction of \((u_1,\ldots,u_r)\) has maximum absolute entry at most two.
The admissible digit lists in (3) are exactly its nonzero integral multiples with maximum absolute entry at most two.
To obtain an actual selected input in \(\mathcal B_0\), at least one of these lists must give a vector in \(\mathcal S_d\) passing the reading bound in (1), and these conditions suffice.
Equations (6) and (8) give necessary tests on such a vector.

<a id="sampling"></a>
## Which pairs of words are selected?

By [C1001 v1, (1)](Yin_C_G1001_v1.md#endpoints),
\[
             \mathcal R\le d\log(4N)+(N-1)\mu=o(N).
\]
Thus \(s_d=1+\mathcal R/(d-1)=o(d)\), and \(r=\lceil\sqrt{ds_d}\rceil\) satisfies (2) eventually.

For fixed shared data \(\mathcal G\) of positive probability, let \(p_v\) be the conditional probability of \(D_r(Z)=v\).
Under the additional sampling, first drawing \(W\) assigns weight \(p_v\) to \(v\).
Given this value, \(W,\widetilde W\) are independent draws from the same conditional distribution given \(\mathcal G,D_r(Z)=v\).
For comparison, conditioning the original pair \(W,W'\) on \(D_r(Z)=D_r(Z')\) at fixed \(\mathcal G\) assigns weight \(p_v^2/\sum_u p_u^2\) to \(v\).
Both procedures give positive probability to exactly those pairs in the original conditional support that agree on \(D_r\).

Agreement on \(D_r\) means that the block difference is zero outside \(I_r\) and satisfies
\[
          Z_{a+j}-\widetilde Z_{a+j}
             =Z_{a-j}-\widetilde Z_{a-j}\qquad(1\le j\le r).
\]
This is equivalent to (3) because each digit difference has absolute value at most two.
Every pair realizing a \(b\in\mathcal S_d\cap\mathcal V_r\) already satisfies that agreement.
The additional sampling keeps the law of \(\mathcal G\), so the assertion about the support follows.
Also, under \(\rho^{\otimes d}\) with \(\rho=(1,4,6,4,1)/16\) on the five digits in increasing order, membership in \(\mathcal V_r\) has probability at most \((6/16)^{d-2r}\) from the forced zeros.
Since \(r=o(d)\), the [relative entropy bound of C1001 v5, (20)](Yin_C_G1001_v5.md#inputs) and its [binary comparison (18)](Yin_C_G1001_v5.md#entropy) imply \(\sigma(\mathcal V_r)=o(1)\).

<a id="variance"></a>
## The readings after revealing the extra data

Fix \(w\) and put \(Y=U_d(w)Z/q\).
For two independent copies conditional on data \(\mathcal H\), the conditional mean of the squared norm of their difference is
\[
          2\bigl(\mathbb E(\|Y\|_2^2\mid\mathcal H)
                     -\|\mathbb E(Y\mid\mathcal H)\|_2^2\bigr)
\]
by expanding the square.
Use \(\mathcal H=\mathcal G\) for the original experiment and \(\mathcal H=(\mathcal G,D_r(Z))\) for the additional sampling.
The first term has the same mean given \(k\) in both cases because the single draw has the same marginal law.
For the second term Jensen's inequality conditional on \(\mathcal G\) gives
\[
 \mathbb E\bigl(\|\mathbb E(Y\mid\mathcal G,D_r(Z))\|_2^2
                      \mid\mathcal G\bigr)
              \ge\|\mathbb E(Y\mid\mathcal G)\|_2^2 .
\]
Since \(k\) is part of \(\mathcal G\), the new mean squared difference given \(k\) is bounded by the original one given \(k\).
The latter is at most \((128/\pi)\tau_d\) by [C1001 v5, (3)](Yin_C_G1001_v5.md#statement), proving (4).
Here \(0<\tau_d\le 1/(2d)+\mu\) by the definition in (1) and \(\sum_i\ell_i=\mu\).
Averaging (4) over the fixed subfamily on the same \(\widetilde B\) and applying Markov's inequality at twice the bound gives \(\widetilde\sigma(\mathcal B_0)\ge1/2\).

<a id="collision"></a>
## The probability of recovering the entire block

We use a comparison for the single draw \((\mathcal G,Z)\).
Let \(P_1\) be its actual law and let \(Q_1\) retain the law of \(\mathcal G\) and draw \(Z\) independently with law \(\nu^{\otimes d}\), where \(\nu=(1,2,1)/4\) on \(-1,0,1\).
By [C1001 v5, (19)](Yin_C_G1001_v5.md#entropy),
\[
                    \mathsf D(P_1\Vert Q_1)
                            \le 2\mathcal R/(d-1).                   \tag{10}
\]
Indeed \(\mathcal G\) fixes all blocks before block \(k-1\) and the whole of block \(k\), with blocks numbered from zero.
Reversing block \(k-1\) preserves the product law.
The conditional entropy cost in (19) is bounded in mean by the sum of the two consecutive costs \(c_{k-1}+c_k\) there.
Their sum over \(1\le k<d\) is at most \(2\mathcal R\), which gives (10) after averaging.

Given \(\mathcal G,D_r(Z)\), let \(\widehat Z\) be a most probable full block under \(P_1\), breaking ties by a fixed ordering.
Extend this deterministic rule arbitrarily to data outside the support of \(P_1\).
Under \(Q_1\) the digits outside \(I_r\) are supplied, and each of the \(r\) independent pairs inside \(I_r\) reveals its signed difference.
For one pair the sum of the largest masses for the possible differences is
\[
          \sum_{v=-2}^2\max_{x-y=v}\nu(x)\nu(y)
                        =\frac{4+2(2+1)}{16}=\frac58 .
\]
For each prescribed tuple of differences the largest joint mass is the product of the pairwise maxima.
Summing over tuples gives \((5/8)^r\), and summing over the supplied digits and \(\mathcal G\) preserves this upper bound.
Thus \(Q_1(Z=\widehat Z)\le(5/8)^r\) for the rule chosen under \(P_1\).
Applying [C1001 v5, (18)](Yin_C_G1001_v5.md#entropy) to this event and using (10) bounds \(P_1(Z=\widehat Z)\) by the first right side of (5).

For fixed \(\mathcal G,D_r(Z)\) of positive probability write \(p(z)\) for the conditional block masses under \(P_1\).
The conditional collision probability of the two draws under the additional sampling is \(\sum_zp(z)^2\le\max_zp(z)\).
Averaging against the original distribution of these data gives
\[
      \widetilde{\Pr}(\widetilde B=0)\le P_1(Z=\widehat Z)=o(1)
\]
by (2).
Together with the reading bound and the support comparison this proves (5).
The estimate of the collision probability averages over \(k\).
For \(k=d-1\) the suffix is empty and the difference is forced to vanish, as also follows below.

<a id="suffix"></a>
## The common suffix at every reciprocal pair

For a realizing pair of words let \(\varepsilon_v=W_v-\widetilde W_v\).
Each word vanishes at \(\alpha\), so irreducibility gives vanishing at all \(\beta_i\).
The digits before \((k-1)d\) and in \([kd,(k+1)d)\) agree.
As in the [suffix substitution of C1001 v5](Yin_C_G1001_v5.md#suffix), dividing the evaluation by \(\beta_i^{kd}\) gives
\[
 \begin{aligned}
 0&=\sum_{v=0}^{N-1}\varepsilon_v\beta_i^{v-kd}\\
  &=\sum_{p=0}^{d-1}b_p\beta_i^{-1-p}
                      +\beta_i^d C_{\rm suf}(\beta_i)\\
  &=\beta_i^{-g}h(t_i)+\beta_i^d C_{\rm suf}(\beta_i).
 \end{aligned}
\]
The last equality uses \(\beta_i^{-1}b(\beta_i^{-1})=\beta_i^{-g}h(t_i)\) from (3).
Multiplying by \(\beta_i^g\) gives \(d+g=3g\) in (6).
Every suffix digit has absolute value at most two, giving the bound by a geometric series when \(\ell_i>0\).
The same polynomial \(C_{\rm suf}\) works for all \(i\).
If it vanishes identically, then \(h(t_i)=0\) for every \(i\), forcing \(h=0\) since the \(g\) traces are distinct and \(r<g\).

<a id="order"></a>
## The surviving coordinate

By [C1001 v6, recovery in the integral order](Yin_C_G1001_v6.md#order), \(S\) is the minimal polynomial of \(t\) of degree \(g\), \([F:F_0]=2\) and
\[
 \mathbb Z[\alpha]=\mathbb Z[t]\oplus\alpha\mathbb Z[t],\qquad
                  \mathbb Z[t]\simeq\mathbb Z[T]/(S).
\]
The coordinates come from the integer readings by the unimodular trace pairing there, and subtraction of readings replaces \(f_w\) by \(f_w-f_{w'}\).
Both choices of \(f\) have \(f(t)\ne0\) by (1), distinctness of the lifts and the degree bound.
For nonzero \(b\) in (3) one has \(h(t)=\alpha^{1-g}b(\alpha)\ne0\) since \(\deg b<d\).
Multiplying by \(f(t)\) retains an element of \(\mathbb Z[t]\), so uniqueness of the decomposition gives \(C_f=0\) and \(A_f=fh\bmod S\).
The involution fixes \(A_f(t)\), giving the relative norm \(A_f(t)^2\).
This proves (7).
Division of the readings by \(q\) gives the surviving coordinate \(A_f/q\) and the relative norm \(R_f/q^2\).

<a id="content"></a>
## The finite cost of making the coordinate primitive

Let \(v=w\) or \(v=w-w'\) correspond to the choice of \(f\).
The weighted norm in (1) and the triangle inequality give \(\sum_i T_i|v_i|^2\le4\lambda^2 q^2g\).
For a difference this uses the two original lifts at the same modulus.
The [discriminant product of C1001 v2, (5)–(7)](Yin_C_G1001_v2.md#discriminant) gives \(\prod_i|\delta_iS'(t_i)|=\Delta^g\).
Applying the arithmetic and geometric mean inequality to the weighted squares yields
\[
 |N_{F_0/\mathbb Q}f(t)|^{1/g}
       =\Delta\left(\prod_i|v_i|\right)^{1/g}
       \le 2\lambda q\Delta/L_N .                                  \tag{11}
\]

By (3), \(\|b\|_2^2=2\sum_{j=1}^r z_j^2\le8r\).
Since \(\alpha\) is a unit and \(h(t)\) belongs to the subfield of index two, \(b(\alpha)=\alpha^{g-1}h(t)\) gives
\[
 \begin{aligned}
 |N_{F_0/\mathbb Q}h(t)|^{1/g}
   &=|N_{F/\mathbb Q}b(\alpha)|^{1/d}\\
   &\le\sqrt{2d/\Delta}\,e^{2\mu}\sqrt{8r}
     =4e^{2\mu}\sqrt{dr/\Delta}.
 \end{aligned}                                                       \tag{12}
\]
The inequality is [C1001 v4, (11)](Yin_C_G1001_v4.md#norm) with \(s=\deg b\le d-1\).
The element \(K(t)\) is a nonzero algebraic integer, hence \(|N_{F_0/\mathbb Q}K(t)|\ge1\).
Taking norms of \(cK(t)=f(t)h(t)\) and combining (11) and (12) proves the first inequality of (8).

By [C1001 v5, (10)](Yin_C_G1001_v5.md#scales), eventually \(T_i\ge N^2/(5(1+N\ell_i))\) for every \(i\).
The arithmetic mean of \(1+N\ell_i\) is \(1+2d\mu\).
Consequently \(L_N^2\ge d^4/(5(1+2d\mu))\), as in [C1001 v6, the normalization estimate](Yin_C_G1001_v6.md#cost).
Using \(\Delta=d e^{-\eta}\) gives the second inequality of (8).
Applying \(q<16L_N/D\) to the first inequality gives the last bound there, since \(D^2=\Delta |P(1)P(-1)|^{1/d}\ge\Delta\).

The lift preserves content by the [integral inverse in C1001 v6](Yin_C_G1001_v6.md#order).
A positive integer \(m_0\) clears the coefficients of \(A_f/q\) exactly when \(q\mid m_0c\), by primitivity of \(K\).
The resulting least denominator \(q/\gcd(q,|c|)\) is at least \(q/|c|\).
This tends to infinity by (8), (2) and the eventual positivity of \(\eta\) from [C1001 v5, the discriminant estimate](Yin_C_G1001_v5.md#scales).
For the logarithmic measure the change of scale is exactly
\[
         m(K)=m(A_f/q)+\log(q/|c|),\qquad
         m(\mathcal L(K))=m(\mathcal L(A_f)/q)+\log(q/|c|).
\]
Thus (8) alone gives no small upper bound for either primitive measure.

<a id="inverse"></a>
## Recovering possible symmetric inputs from one line

The polynomials \(1,H_1,\ldots,H_{g-1}\) have successive degrees and leading coefficient one.
Evaluation at \(t\) therefore gives a basis of \(F_0\) over \(\mathbb Q\) and an integral basis of the order \(\mathbb Z[t]\) over \(\mathbb Z\).
Equation (9) is computed by inverting \(f\) modulo \(S\) over \(\mathbb Q\) and expanding the remainder of \(K/f\) in this basis.

If (7) gives \(A_f=cK\), then \(h(t)=cK(t)/f(t)\).
Uniqueness in the basis forces \(u_0=0\), \(u_j=0\) for \(r<j<g\), and \(z_j=cu_j\) for \(1\le j\le r\).
When those vanishing conditions hold, the remaining vector \(u=(u_1,\ldots,u_r)\) is nonzero.
Write \(u=\theta z_*\) for a nonzero rational \(\theta\) and a primitive integral vector \(z_*\).
A rational multiple of \(z_*\) is integral precisely when its multiplier is integral, by the gcd of the entries.
The nonzero integral lists on this line with the digit bound are therefore exactly
\[
              z=l z_*,\qquad l\in\mathbb Z,\qquad
                       1\le |l|\le 2/\|z_*\|_\infty .
\]
For each such list (3) gives \(f(t)h(t)=(l/\theta)K(t)\).
Both representatives of degree below \(g\) agree, so \(A_f=(l/\theta)K\).
The scalar \(l/\theta\) is integral since \(A_f\) is integral and \(K\) primitive.
This proves both directions of the test for (3).

For a lifted direction first require that the line be in the rational image of \(\mathcal L\) and undo the lift.
Injectivity and content preservation give the same test.
If initial monomials have been removed, the test applies to each possible restoration within the degree bound.
For each candidate list, membership in \(\mathcal S_d\) is equivalent to realizability under the additional sampling by the [support calculation](#sampling).
The final average in (1) tests the fixed subfamily on that very input.
In particular, for an actual realization with \(A_f=cK\), (6) requires
\[
       cK(t_i)=-f(t_i)\beta_i^{3g}C_{\rm suf}(\beta_i)
                 \qquad(1\le i\le g)
\]
with a single suffix from the two words.
Separate absolute value bounds at the traces leave the existence of those words to be checked.

<a id="limits"></a>
## What the selection leaves open

The law \(\widetilde\sigma\) supplies nonzero inputs in (1) and (3) for every prescribed subfamily.
The zero coordinate in (7) has no primitive direction.
The inverse test restricts the possible directions of the surviving coordinate, leaving its measure and the primitive measure of the relative norm to be controlled.
In particular no small positive measure follows from the symmetry or the decay in (6).

For [shrinking strict records](Yin_C_G0933_v35.md#records) write \(M(n)\) for the least positive total logarithmic measure through degree \(n\), so \(\mu=M(d)<M(d-1)\).
On the [selection of C904 v321, (1)](Yin_C_G0904_v321.md#statement) put \(\kappa=\min(1,\log(M(g)/\mu))\).
For an integral primitive output \(Q\) of degree at most \(g\), a sufficient contradiction would be \(0<m(Q)<e^\kappa\mu\le M(g)\).
For \(g<\deg Q<d\), \(0<m(Q)\le\mu\) would suffice.
The ordinary representatives have degree below \(g\) and the lifts have degree at most \(d-2\), with the applicable comparison determined after removing any initial monomial.
Producing an output in the range required by the [earlier comparison in C1001 v6](Yin_C_G1001_v6.md#limits) remains open for the selected inputs.

## Assessment history

### Decision symmetric-inputs

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:24 |
| status | proved |
| reason | I adopt (1)–(12), including the exact support statement and the test for one direction, after R2929. I checked the two conditional draws, the entropy comparison with a one-block reconstruction probability and the suffix exponent. The same input works for the prescribed subfamily in its averaged reading bound. One trace coordinate vanishes exactly. The other is nonzero and the content bound does not imply a small primitive measure. Actual support still requires returning words. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1001 v8](#statement) | An exceptional symmetric family of actual inputs preserving small average readings, with one vanishing trace coordinate and a test for a prescribed remaining direction. |
| argument | [Resampling](#sampling) | Original support and the symmetric intersection. |
| argument | [Conditional readings](#variance) | Decrease under additional conditioning. |
| argument | [Nonzero difference](#collision) | Entropy and the reconstruction probability. |
| argument | [Remaining letters](#suffix) | Exact value at each chosen root. |
| argument | [Trace order](#order) | Simultaneous vanishing of one coordinate. |
| argument | [Content](#content) | Relative norm and finite denominator estimates. |
| argument | [Direction test](#inverse) | Two implications in the inverse image calculation. |
| argument | [Earlier degrees](#limits) | Conditions still needed for a positive measure contradiction. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#inputs) | Reference law for the block. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#order) | Coordinates in the trace order. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#statement) | Lifts and simultaneous readings. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#statement) | Original family and normalization. |
| dependency | [C1001 v1](Yin_C_G1001_v1.md#endpoints) | Endpoint convention. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#entropy) | Entropy cost of conditioning on a return. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#suffix) | Conditional variance formula. |
| dependency | [C1001 v2](Yin_C_G1001_v2.md#discriminant) | Discriminant convention. |
| dependency | [C1001 v4](Yin_C_G1001_v4.md#norm) | Integral norm. |
| dependency | [C1001 v5](Yin_C_G1001_v5.md#scales) | Allowed length and scale. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#cost) | Finite content. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record convention. |
| dependency | [C904 v321](Yin_C_G0904_v321.md#statement) | Earlier degree selection. |
| dependency | [C1001 v6](Yin_C_G1001_v6.md#limits) | Positive measure conditions. |
| support | [R2896](../audits/reviews/Yin_R_G2896_v1.md#finding) | Earlier reading estimate. |
| support | [R2905](../audits/reviews/Yin_R_G2905_v1.md#finding) | Earlier trace order estimate. |
| review | [R2929](../audits/reviews/Yin_R_G2929_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-symmetric-inputs)
