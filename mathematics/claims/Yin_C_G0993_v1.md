---
author: Yin
---

# Cyclotomic averages of initial coefficients before and after squaring the roots

<a id="origin"></a>
## Which averages can use the same polynomials?

On 30 December 2026 UTC I proposed this comparison as a strategy delegate for Sheng Yin and developed the argument in a subsequent assignment under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
The question was whether positive averages of cyclotomic polynomials could reproduce integral sums of products of conjugates when the total measure is small.
The [exterior powers in C923 v1](Yin_C_G0923_v1.md#exterior) express each coefficient of a powered polynomial as a signed power sum over subsets of the original roots.
The [rational example in C984 v5](Yin_C_G0984_v5.md#statement) allows a single denominator prime and satisfies the cyclotomic norm inequalities there for every nontrivial Laurent monomial in representatives of the inverse pairs.
Here each polynomial in the average has integer coefficients and the original degree.

When the total logarithmic measures of the powers tend uniformly to zero, separate averages can reproduce every coefficient in a common initial interval.
Using the same polynomials and weights before and after squaring the roots would force many coefficient variances to vanish.
The [integral comparison in C345 v961](Yin_C_G0345_v961.md#statement) excludes the resulting agreement with any individual cyclotomic polynomial.
An estimate on the imaginary axis also excludes a common signed average with exponentially small errors and exponentially small negative mass.

<a id="statement"></a>
## The coefficient interval and the two choices of weights

Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
 m\left(b\prod_i(z-\alpha_i)\right)
       =\log|b|+\sum_i\log\max(1,|\alpha_i|),\qquad b\ne0 .
\]
Let \(P\in\mathbb Z[z]\) be monic, irreducible and reciprocal of degree \(d=2g\) with \(0<\mu=m(P)\le M\) for a fixed \(M>0\).
Suppose \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for a root \(\alpha\) of \(P\) and every integer \(n\ge1\).
In particular these hypotheses hold eventually on any shrinking sequence of [strict degree records in C933 v35, (9)](Yin_C_G0933_v35.md#records).
We impose no bound on the number of exterior roots.

For a monic reciprocal polynomial \(A\) of degree \(d\) and constant term one, write
\[
 A_{[q]}(z)=\prod_{A(\beta)=0}(1-\beta^qz),\qquad q\ge1 .
\]
Use positive integer powers and retain all multiplicities.
The roots other than \(1,-1\) occur in inverse pairs.
Their product is one, so the constant term and the even degree force even multiplicity at \(-1\) and then at \(1\).
Thus \(A_{[q]}\) is monic with roots \(\beta^q\), and \((A_{[q]})_{[2]}=A_{[2q]}\).
Let \(\mathcal C_d\) consist of all monic reciprocal polynomials in \(\mathbb Z[z]\) of degree \(d\) whose roots are roots of unity.
The bound \(|[z^j]C|\le\binom dj\) makes this set finite.
For a polynomial \(R\) put \(E_s(R)=\max_{0\le j\le s}|[z^j]R|\).

Fix \(0<\delta<1\) and take
\[
 a=\lceil\delta g/2\rceil,\qquad k=g-2a,\qquad h=\lfloor k/2\rfloor,
 \qquad D_j(z)=(1-z)^{2(g-j)}(1+z)^{2j}\quad(0\le j\le g).
\]
Consider any sequence of the indicated inputs with \(d\to\infty\) and integers \(Q\ge1\) such that \(Q\mu\to0\).
Use the same \(k,h\) for the entire range of powers of each \(P\), taking \(g\) large enough for \(k\ge2\).

For **separate averages**, eventually for every \(1\le q\le 2Q\) there are integers \(n_{q,j}\ge0\), strictly positive for \(a\le j\le g-a\), such that
\[
 \sum_{j=0}^g n_{q,j}=4^g,\qquad
 4^g P_{[q]}(z)\equiv\sum_{j=0}^g n_{q,j}D_j(z)
                              \pmod {z^{k+1}} .                         \tag{1}
\]
The weights can depend on \(q\).

For a **common average**, fix \(c>0\).
Eventually for every \(1\le q\le Q\) and every real family \((w_C)_{C\in\mathcal C_d}\) with \(\sum_C w_C=1\), one has
\[
 \max\left\{
   \sum_C(-w_C)_+,\quad
   E_k\left(\sum_C w_C C-P_{[q]}\right),\quad
   E_h\left(\sum_C w_C C_{[2]}-P_{[2q]}\right)
 \right\}>e^{-cd}.                                                     \tag{2}
\]
Here \(x_+=\max(x,0)\), and the errors refer to the unscaled polynomial coefficients.
In particular, at \(q=1\) no probability law for \(C\) can give both the coefficients of \(P\) through \(k\) by averaging \(C\) and those of \(P_{[2]}\) through \(h\) by averaging \(C_{[2]}\).

For fixed \(M,\delta,c\), there are also \(\eta>0\) and \(d_0\) such that (1) and (2) hold in their respective ranges whenever \(d\ge d_0\) and \(Q\mu\le\eta\).
Indeed failure would give a sequence of exceptions with \(d\ge n\) and \(Q\mu\le1/n\) for every \(n\).

The [construction with three traces](#three) gives explicit real signed weights matching both entire polynomials.
Their negative mass exceeds \(1/40\) eventually for \(q\mu\le2M\), and also on the separate test \(1+z^{2g}\) at \(q=1\).
The [rational family](#example) has \(g\) exterior roots, preserves degree at every positive power and admits a common point mass on the prescribed intervals at \(q=1\).
The logarithmic measure of the monic rational polynomial tends to zero, and that of the primitive integer multiple exceeds it by \(3\log g\).

<a id="angles"></a>
## The phases and radial displacements at one power

Write \(F=P_{[q]}\) and \(m_q=q\mu\).
We first allow \(m_q\le2M\), which covers all \(q\le2Q\) eventually when \(Q\mu\to0\).
The [algebraic calculation in C933 v8](Yin_C_G0933_v8.md#powers) applies here at every such power.
Indeed \(\alpha^q\) is an algebraic unit of degree \(d\), so the \(d\) powered roots are its distinct images and \(F\) is its monic integral minimal polynomial.
Summing their positive logarithmic moduli gives \(m(F)=m_q\).
If \(\alpha_1,\ldots,\alpha_d\) are the original roots, the observations are
\[
 [z^\ell]F=(-1)^\ell\sum_{\substack{S\subseteq\{1,\ldots,d\}\\|S|=\ell}}
                      \left(\prod_{j\in S}\alpha_j\right)^q .
\]
Choose \(x_i\) with \(|x_i|\ge1\) from each original inverse pair and set
\[
 x_i^q=e^{s_i+\mathrm i\theta_i},\qquad
 t_i=x_i^q+x_i^{-q},\qquad y_i=2\cos\theta_i,\qquad 1\le i\le g .
\]
Then \(\sum_i s_i=m_q\) and
\[
 \sum_i|t_i-y_i|\le2\sum_i\sinh s_i\le 2e^{2M}m_q.                    \tag{3}
\]
Indeed the two radial changes have sizes \(e^{s_i}-1\) and \(1-e^{-s_i}\).

Apply the [discriminant estimate in C345 v108, (3)](Yin_C_G0345_v108.md#phases) to \(F\).
That estimate uses monicity, irreducibility, integral coefficients and constant term of modulus one.
For a root \(\beta\) of \(F\) put \(u(\beta)=(\beta/|\beta|)\exp(-|\log|\beta||)\).
Taking the term of any fixed order \(\ell\ge1\) in that estimate, with damping \(e^{-1/d}\), gives
\[
 \left|\sum_{F(\beta)=0}u(\beta)^\ell\right|^2
       \ll \ell e^{2\ell/d}d\bigl(m_q+\log(2d)\bigr).
\]
Replacing these reflected roots by their phases changes the sum by at most \(\ell\sum_\beta|\log|\beta||=2\ell m_q\).
The full sum of the \(\ell\)-th powers of the phases is \(2\sum_i\cos(\ell\theta_i)\).
Consequently for continuous \(f\) on \([-2,2]\),
\[
 \frac1g\sum_i f(y_i)\longrightarrow
             \int_0^{2\pi} f(2\cos\theta)\,\frac{d\theta}{2\pi}.        \tag{4}
\]
The cosine recurrence first gives this for polynomials.
For the extension use [Bernstein approximation, Enc26, revision 56911](../audits/literature/Enc26/readme.md#uniform).
After rescaling to \([0,1]\), average the values at \(j/N\) with binomial weights of parameter \(x\).
The variance \(x(1-x)/N\le1/(4N)\) makes the weight outside any fixed neighborhood of \(x\) tend uniformly to zero, and uniform continuity controls the values inside.
For a jointly continuous family on the product with a compact parameter interval, a finite net in that interval gives uniform convergence in (4).
All these limits are uniform over \(q\) with \(m_q\le2M\).

<a id="weights"></a>
## An exact signed average over two trace values

The monic polynomial \(\prod_i(T-t_i)\) has integer coefficients by the [integral trace expansion](Yin_C_G0933_v8.md#powers).
Indeed at \(T=z+z^{-1}\) its value is \(z^{-g}F(z)\), an integral linear combination of \(1\) and the \(z^\ell+z^{-\ell}\).
The recurrence \(V_{\ell+1}=TV_\ell-V_{\ell-1}\), \(V_0=2\), \(V_1=T\), writes each such sum in \(\mathbb Z[T]\).
Thus the elementary symmetric functions of the traces lie in \(\mathbb Z\).
By [Mil22, Kea Books edition, Theorem 5.36, p. 100](../audits/literature/Mil22/readme.md#symmetric), every symmetric polynomial with integer coefficients takes an integer value on this list.
In particular
\[
 B(w)=\prod_i\bigl(2+t_i+(2-t_i)w\bigr)=\sum_{j=0}^g B_jw^j
                       \ \in\mathbb Z[w].
\]
Since
\[
 (2+t_i)(1-z)^2+(2-t_i)(1+z)^2=4(1-t_i z+z^2),
\]
we have
\[
 B(1)=4^g,\qquad 4^g F=\sum_j B_jD_j,\qquad
 4^{-g}\sum_j|B_j|\le\prod_i\cosh s_i\le\cosh m_q .                    \tag{5}
\]
The first inequality uses \(|2+t_i|+|2-t_i|=4\cosh s_i\) from the [two endpoint distances in C948 v6](Yin_C_G0948_v6.md#traces).
The second follows by the addition formula and \(s_i\ge0\).

For \(0\le p\le1\) write \(H(p)=-p\log p-(1-p)\log(1-p)\), with \(0\log0=0\).
We will prove that if \(m_q\to0\), then for every fixed \(0<\epsilon<1/2\),
\[
 \begin{aligned}
 B_j&>0,\qquad \log B_j=2gH(j/g)+o(g)
                  &&(\epsilon g\le j\le(1-\epsilon)g),\\
 \log\left(1+\sum_{j=0}^g(-B_j)_+\right)&=o(g).
 \end{aligned}                                                         \tag{6}
\]
The first line holds eventually and uniformly in the indicated indices.
Both estimates will hold uniformly for \(1\le q\le 2Q\) under \(Q\mu\to0\).
Thus the exact signed weights \(B_j/4^g\) in (5) have total negative mass at most \(4^{-g}\exp(o(g))\) before the correction for (1).

<a id="count"></a>
## Counting adjacent subset sizes

Write \(B^0(w)=\sum_j B^0_j w^j\) for the product defining \(B\) with \(y_i\) in place of \(t_i\).
Its factors have nonnegative coefficients, including when a phase is \(1\) or \(-1\).
By (4) there is a \(\gamma\in(0,1]\), depending on \(\epsilon\), such that eventually all but at most \(\epsilon g/4\) factors have both coefficients at least \(\gamma\).
Indeed the limiting distribution gives zero mass to the endpoints, so a continuous majorant of the indicator of sufficiently small endpoint intervals can have integral less than \(\epsilon/4\).

Allow any factors of \(B^0\) to be replaced by \(1+w\) and at most one factor to be removed.
Denote the remaining product by
\[
 D(w)=\prod_{i=1}^{n}(a_i+b_iw)=\sum_j d_jw^j,\qquad n\in\{g-1,g\}.
\]
Let \(G\) be the set of indices where \(a_i,b_i\in[\gamma,4]\), and let \(m=n-|G|\le\epsilon g/4\).
The weight of a subset \(S\) is \(W(S)=\prod_{i\in S} b_i\prod_{i\notin S}a_i\).
Every \(d_j\) with \(m\le j\le n-m\) is positive, since one can choose a positive term at each index outside \(G\) and then fill the prescribed size from \(G\).

For \(\epsilon g/2\le j\le (1-\epsilon/2)g\), count the additions of one index from \(G\) by
\[
 \sum_{|S|=j-1}\sum_{i\in G\setminus S} W(S\cup\{i\})
                  =\sum_{|T|=j}|T\cap G|\,W(T).
\]
Each addition satisfies \(W(S\cup\{i\})=(b_i/a_i)W(S)\) with \(b_i/a_i\in[\gamma/4,4/\gamma]\), even if \(W(S)=0\).
There are at least \(n-j+1-m\) available indices on the left and at least \(j-m\) choices of the added index on the right.
Hence
\[
 \frac\gamma4(n-j+1-m)d_{j-1}\le j d_j,\qquad
 (j-m)d_j\le\frac4\gamma(n-j+1)d_{j-1}.                                \tag{7}
\]
Here \(n-j+1-m\) and \(j-m\) are at least \(\epsilon g/4\).
For large \(g\) both \(d_j,d_{j-1}\) are positive in this range, and \(d_j/d_{j-1}\) and its reciprocal are bounded in terms of \(\epsilon\).

For \(\epsilon g\le j\le(1-\epsilon)g\), replacing one more original factor by \(1+w\) gives a coefficient at most \(L_\epsilon\) times the previous one for a constant \(L_\epsilon\).
With that factor removed, the ratio to bound is
\[
 \frac{d_j+d_{j-1}}{(2+y_i)d_j+(2-y_i)d_{j-1}} .
\]
The denominator is at least \(4\min(d_j,d_{j-1})\), so (7) applies at every replacement.
In the expansion of \(B-B^0\), a nonempty set of changes contributes the factors \((t_i-y_i)(1-w)\) at its indices.
Taking absolute values coefficient by coefficient and using the replacement bound successively gives
\[
 |B_j-B^0_j|\le B^0_j
   \left(\prod_i(1+L_\epsilon|t_i-y_i|)-1\right)
 \le B^0_j\left(\exp(2L_\epsilon e^{2M}m_q)-1\right).                   \tag{8}
\]
This proves positivity on the fixed interior interval when \(m_q\to0\), since \(B_j\) is real.

<a id="entropy"></a>
## The size of an interior coefficient and the two tails

For \(r>0\), (4) gives
\[
 \frac1g\log B^0(r)\longrightarrow L(r)=2\log(1+\sqrt r),\qquad
 \frac{r(B^0)'(r)}{g B^0(r)}\longrightarrow
                     rL'(r)=\frac{\sqrt r}{1+\sqrt r}.                \tag{9}
\]
Indeed
\[
 2+2\cos\theta+r(2-2\cos\theta)
       =|1+\sqrt r+(1-\sqrt r)e^{\mathrm i\theta}|^2 .
\]
After dividing inside the modulus by \(1+\sqrt r\), the real part of the logarithmic power series has zero integral because \(|1-\sqrt r|/(1+\sqrt r)<1\).
On compact subintervals of \(r>0\) the factor is bounded below by \(4\min(1,r)\).
This permits differentiation of the limiting integral and gives uniform convergence in (9) by applying (4) separately to the logarithm and its derivative.

Take \(p=j/g\in[\epsilon,1-\epsilon]\) and \(r=(p/(1-p))^2\).
Dividing each factor of \(B^0(rw)\) by its value at \(w=1\) gives the generating polynomial of a sum of independent Bernoulli variables with success probabilities \(r(2-y_i)/(2+y_i+r(2-y_i))\).
The probability of the sum \(\ell\) is \(\pi_\ell=B^0_\ell r^\ell/B^0(r)\).
The mean is \(j+o(g)\) by (9) and the variance is at most \(g/4\).
The expected squared distance from the mean bounds the probability of distance greater than \(\sqrt g\) by \(1/4\).
Thus some \(\ell=j+o(g)\) has \(\pi_\ell\ge 3/(4(g+1))\).
The intervening indices lie between \(\epsilon g/2\) and \((1-\epsilon/2)g\) eventually.
By (7) both adjacent probability ratios are at most a constant \(K_\epsilon\ge1\), since \(r\) ranges over a compact subinterval of \((0,\infty)\).
Thus \(0\le-\log\pi_j\le\log(4(g+1)/3)+|j-\ell|\log K_\epsilon=o(g)\) uniformly.
We obtain
\[
 \log B^0_j=g\bigl(L(r)-p\log r\bigr)+o(g)=2gH(p)+o(g).
\]
Together with (8) this proves the first line of (6).

For fixed \(r>0\) and any \(j\), (3) and the same lower bound for each factor of \(B^0(r)\) give
\[
 |B_j|\le r^{-j}\prod_i\bigl(|2+t_i|+r|2-t_i|\bigr)
       \le r^{-j}B^0(r)\exp\left(
            \frac{1+r}{4\min(1,r)}\sum_i|t_i-y_i|\right).
\]
Use \(r=(\epsilon/(1-\epsilon))^2\) for \(j\le\epsilon g\) and its reciprocal for \(j\ge(1-\epsilon)g\).
By (9) both bounds are at most \(\exp(2gH(\epsilon)+o(g))\).
When \(m_q\to0\) every negative coefficient belongs to these tails eventually for each fixed \(\epsilon\).
Taking the upper limit of \(g^{-1}\log(1+\sum_j(-B_j)_+)\) gives at most \(2H(\epsilon)\), since there are at most \(g+1\) terms.
Letting \(\epsilon\) decrease to zero proves (6).

<a id="interpolation"></a>
## Redistributing the negative coefficients

Put \(I=\{a,\ldots,g-a\}\), which has \(k+1\) elements.
For \(i\in I\) use the [Lagrange basis, Nat26, DLMF 1.2.8, (3.3.1)–(3.3.2)](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012)
\[
 L_i(x)=\prod_{\substack{\ell\in I\\ \ell\ne i}}\frac{x-\ell}{i-\ell}
       =\binom{x-a}{i-a}\binom{g-a-x}{g-a-i}.
\]
Both binomial polynomials have integer values at integers by \(\binom{-b}{s}=(-1)^s\binom{b+s-1}{s}\) for \(b\ge1\).
For \(0\le j<a\) each factor \(|j-\ell|\) in the numerator is at most \(\ell\), and for \(g-a<j\le g\) it is at most \(g-\ell\).
In particular
\[
 |L_i(0)|=\binom{g-a}{i}\binom{i-1}{a-1}
  =\binom gi\,\frac{\binom{g-i}{a}\binom{i-1}{a-1}}{\binom ga}
  \le \binom gi\,2^{\min(i,g-i)} .
\]
For the last inequality bound either numerator binomial by \(\binom ga\) and the other by the sum of its row.
Reflection gives \(|L_i(g)|=|L_{g-i}(0)|\).
For \(p=i/g\), a single term in the binomial expansion of \((p+1-p)^g\) gives \(\binom gi\le e^{gH(p)}\).
Concavity gives \(H(p)\ge2\min(p,1-p)\log2\).
Consequently
\[
             |L_i(j)|\le \exp\bigl(3gH(i/g)/2\bigr)
                         \qquad (j\notin I,\ 0\le j\le g).            \tag{10}
\]

Since \(i/g\in[\delta/2,1-\delta/2]\) for \(i\in I\), (6) makes every coefficient in \(I\) positive eventually for \(q\le 2Q\).
Set
\[
 n_{q,i}=B_i+\sum_{j:B_j<0} B_j L_i(j)\quad(i\in I),\qquad
 n_{q,j}=\max(B_j,0)\quad(j\notin I).
\]
By (6) and (10) the absolute correction divided by \(B_i\) is at most \(\exp(-gH(i/g)/2+o(g))\).
Since \(H(i/g)\ge H(\delta/2)>0\), the corrected integers on \(I\) are strictly positive for large \(g\).
This use of (6) keeps each omitted positive coefficient at its original index.
If one moved all the omitted coefficients, positive terms could also give negative contributions through \(L_i(j)\), and the bound on negative mass in (6) would give no estimate for those contributions.

For every polynomial \(f\) of degree at most \(k\), the identity \(f(j)=\sum_{i\in I}L_i(j)f(i)\) holds since both sides agree at \(k+1\) distinct nodes.
Consequently
\[
 \sum_j n_{q,j}f(j)=
 \sum_{j:B_j\ge0}B_j f(j)+\sum_{j:B_j<0} B_j\sum_{i\in I}L_i(j)f(i)
              =\sum_j B_j f(j).
\]
Use first \(f=1\) and then \(f(j)=[z^\ell]D_j(z)\) for \(0\le\ell\le k\).
The latter is polynomial in \(j\) of degree at most \(\ell\), since in the expansion
\[
                 D_j(z)=(1-z)^{2g}\left(1+\frac{4z}{(1-z)^2}\right)^j
\]
only binomials \(\binom ju\) with \(u\le\ell\) contribute at that order.
This proves (1) by (5).

<a id="agreement"></a>
## The first disagreement with an integral cyclotomic polynomial

Take \(1\le q\le Q\) and \(F=P_{[q]}\).
For \(C\in\mathcal C_d\) let \(j(C)\) be the least index of a nonzero coefficient of \(C-F\).
This index exists since \(m(C)=0<m(F)\), and \(j(C)\ge1\).
We have
\[
                    \max_{C\in\mathcal C_d}j(C)=o(d)                 \tag{11}
\]
uniformly for the indicated powers.
Otherwise for some fixed \(\xi>0\) a subsequence would have \(z^{j(C)}\mid F-C\) with \(j(C)\ge\xi d\).
In [C345 v961, (2)](Yin_C_G0345_v961.md#statement) take the integral pair \(F,C\), both auxiliary polynomials equal to one, and the order \(j(C)\).
All constant terms are one, the auxiliary joint height is zero and \(m(F)+m(C)\le Q\mu\to0\).
The [integral conclusion](Yin_C_G0345_v961.md#integer) would make \(F/C\) a finite product of integer powers of \(1-z^\ell\).
This is impossible because \(F\) has an exterior root and every root of \(C\) lies on the circle.
This uses the fixed fraction conclusion checked in [R2167](../audits/reviews/Yin_R_G2167_v1.md#finding) and [R2168](../audits/reviews/Yin_R_G2168_v1.md#finding).

To see the obstruction for probability weights, let \(C\) have probabilities \(w_C\) and write \(c_\ell=[z^\ell]C\), \(f_\ell=[z^\ell]F\).
The identity \(C(z)C(-z)=C_{[2]}(z^2)\) follows by pairing the two factors for each root, and the same identity holds for \(F\).
If the last two errors in (2) vanish, then for \(1\le j\le h\),
\[
 \sum_{\ell=0}^{2j}(-1)^\ell\mathbb E(c_\ell c_{2j-\ell})
                     =\sum_{\ell=0}^{2j}(-1)^\ell f_\ell f_{2j-\ell}.
\]
Assume that \(c_\ell=f_\ell\) almost surely for \(\ell<j\), starting with \(c_0=f_0=1\).
Every term except the middle one agrees separately, since the smaller index is below \(j\) and the larger is at most \(2j\le k\), where the means agree.
Hence \(\mathbb E c_j^2=f_j^2\), so the variance vanishes.
Induction forces \(j(C)>h\) at every positive weight, contradicting (11) since \(h/d\to(1-\delta)/4\).

<a id="coefficient"></a>
## A coefficient bound on the imaginary axis

Use \(d\nu(t)=(2/\pi)\sqrt{1-t^2}\,dt\) on \([-1,1]\).
For a complex polynomial \(V\) of degree at most \(d\) and \(0\le j\le d\), we have
\[
            |[t^j]V|\le(d+1)2^j\binom dj\,\|V\|_{L^2(\nu)} .         \tag{12}
\]
For the normalization of the second-kind Chebyshev polynomials I checked [Nat26, DLMF 1.2.8, (18.12.10)](../literature/pdf/Nat26/section-18-12-20261103.html#E10) in the retained HTML at formula level.
For \(-1\le t\le1\) the generating function there is
\[
             \sum_{n\ge0} U_n(t)z^n=\frac1{1-2tz+z^2},\qquad |z|<1 .
\]
The following calculation derives (12) directly.
Multiplication by the denominator gives \(U_0=1\), \(U_1=2t\) and \(U_{n+1}=2tU_n-U_{n-1}\).
The sine recurrence gives \(U_n(\cos\theta)=\sin((n+1)\theta)/\sin\theta\) for \(0<\theta<\pi\).
Thus the inner products under \(\nu\) equal
\[
 \frac2\pi\int_0^\pi\sin((n+1)\theta)\sin((m+1)\theta)\,d\theta
                      =\mathbf 1_{n=m}.
\]
The degrees \(0,\ldots,d\) give a basis, and Cauchy–Schwarz bounds the absolute value of each expansion coefficient of \(V\) by \(\|V\|_{L^2(\nu)}\).
Expanding the geometric series in \(2tz-z^2\) at zero yields
\[
 U_n(t)=\sum_{\ell=0}^{\lfloor n/2\rfloor}
             (-1)^\ell\binom{n-\ell}{\ell}(2t)^{n-2\ell}.
\]
For \(j=n-2\ell\) the binomial is \(\binom{n-\ell}{j}\le\binom dj\).
Summing over the \(d+1\) basis polynomials proves (12).

Fix \(0<r<1\) independently of the input.
Apply (12) to \(V(t)=C(\mathrm i rt)-F(\mathrm i rt)\) at \(j=j(C)\).
Since \([z^j]C-[z^j]F\) is a nonzero integer, \(|[t^j]V|\ge r^j\).
Consequently
\[
 \|C(\mathrm i r\,\cdot)-F(\mathrm i r\,\cdot)\|_{L^2(\nu)}
          \ge \frac{(r/2)^j}{(d+1)\binom dj}\ge \exp(-o(d)).           \tag{13}
\]
The last bound is uniform by (11), \(\log\binom dj\le dH(j/d)\) and continuity of \(H\) at zero.

<a id="errors"></a>
## Signed weights and exponentially small errors

Suppose along a subsequence that all three quantities in (2) are at most \(b=e^{-cd}\).
Write
\[
 R_1=\sum_C w_C C-F,\qquad
 R_2=\sum_C w_C C_{[2]}-F_{[2]} .
\]
The sum of absolute weights is at most \(1+2b\).
For \(A=F,F_{[2]},C,C_{[2]}\) one has
\[
                    |[z^\ell]A|\le e^{m(A)}\binom d\ell
                                     \le e^{2M}\binom d\ell
\]
eventually, since the absolute product on any subset of roots is at most \(e^{m(A)}\).
Here \(m(F_{[2]})=2q\mu\to0\) and \(m(C)=m(C_{[2]})=0\).

For \(z=\mathrm i rt\), \(-1\le t\le1\), the prescribed coefficients and the remaining tails give
\[
 \max\{|R_1(z)|,|R_2(z^2)|\}
       \le \frac{b}{1-r}+(1+2b+e^{2M})2^d r^{k+1}.                   \tag{14}
\]
Indeed the first \(k+1\) or \(h+1\) terms cost at most \(b/(1-r)\) by the geometric series.
The tails start at exponents \(k+1\) and \(2(h+1)\ge k+1\) in \(z\), and the binomial row sums are \(2^d\).
At these points \(\overline z=-z\), and the coefficients are real.
Using the product identity from the [exact comparison](#agreement) and \(\sum_C w_C=1\) gives
\[
 \sum_C w_C |C(z)-F(z)|^2
       =R_2(z^2)-2\operatorname{Re}\bigl(\overline{F(z)}R_1(z)\bigr).
\]
We have \(|C(z)|\le(1+r)^d\) and \(|F(z)|\le e^{2M}(1+r)^d\).
Replacing \(w_C\) on the left by \((w_C)_+\) adds at most \(b(1+e^{2M})^2(1+r)^{2d}\).

Put \(\rho=(1-\delta)/4\), so \(k\ge\rho d\) eventually.
Choose \(0<r<1\) with \(2\log(1+r)<c/2\) and \(\rho\log(1/r)>c+2\log2\).
Then \(2^d r^{k+1}(1+r)^d\le e^{-cd}\).
It follows from (14) that
\[
         \sum_C(w_C)_+|C(\mathrm i rt)-F(\mathrm i rt)|^2
                         \ll_{M,r} e^{-cd/2}\qquad(-1\le t\le1).
\]
Integration against \(\nu\) contradicts (13), since the positive weights sum to at least one.
This proves (2).

<a id="three"></a>
## An exact signed average using three trace values

Take \(F=P_{[q]}\) with \(q\mu\le2M\) and put \(u_i=t_i/2\).
At position \(i\) give the values \(1,0,-1\) the respective weights
\[
 \lambda_i(1)=\tfrac12(u_i^2+u_i),\qquad
 \lambda_i(0)=1-u_i^2,\qquad
 \lambda_i(-1)=\tfrac12(u_i^2-u_i).
\]
For \(v=(v_1,\ldots,v_g)\) use the product weight \(\prod_i\lambda_i(v_i)\) and form
\[
                   C_v(z)=\prod_i(1-2v_i z+z^2).
\]
Each factor is \((1-z)^2\), \(1+z^2\) or \((1+z)^2\), so \(C_v\in\mathcal C_d\).
Individual weights can be complex.
After summing over all choices giving the same polynomial \(C\), the weights \(w_C\) are real rationals in \(8^{-g}\mathbb Z\).
Indeed \(C\) determines the three multiplicities by its factorization.
Since \(8\lambda_i(\pm1)=t_i^2\pm2t_i\) and \(8\lambda_i(0)=8-2t_i^2\), the collected sums multiplied by \(8^g\) are [symmetric integral polynomials in the traces](#weights).
At position \(i\) the sums of \(\lambda_i(v)\), \(v\lambda_i(v)\) and \(v^2\lambda_i(v)\) over \(v=1,0,-1\) are \(1,u_i,u_i^2\), respectively.
The weighted sum of the traces \(2v\) is \(2u_i=t_i\).
Squaring the roots changes \(2v\) to \(4v^2-2\), whose weighted sum is \(4u_i^2-2=t_i^2-2\).
Multiplying over the positions thus gives
\[
 \sum_C w_C=1,\qquad \sum_C w_C C=F,\qquad
                          \sum_C w_C C_{[2]}=F_{[2]}.                 \tag{15}
\]

For \(C\in\mathcal C_d\) let \(Y(C)\) be half the multiplicity at \(1\) minus half the multiplicity at \(-1\).
Then \(Y(C_v)=\sum_i v_i\).
Use the characteristic function convention in [RV08, arXiv:math/0703503v2, Section 4.2, Lemma 4.2](../audits/literature/RV08/readme.md#edition), extended by linearity to real signed masses.
We derive the limit directly from (4) and the weights in (15).
For real \(\theta\) the transform is
\[
 \phi_g(\theta)=\sum_C w_C e^{\mathrm i\theta Y(C)}
        =\prod_i\bigl(1+\mathrm i u_i\sin\theta+u_i^2(\cos\theta-1)\bigr).
\]
Reality of the collected weights gives \(\overline{\phi_g(\theta)}=\phi_g(-\theta)\).
Multiplying these two products with the same \(u_i\) gives
\[
 |\phi_g(\theta)|^2
       =\prod_i\bigl(1-A_i(1-\cos\theta)^2\bigr),\qquad
                           A_i=u_i^2(1-u_i^2).                        \tag{16}
\]
Since \(|u_i|\le\cosh(2M)\), the individual \(A_i\) are bounded in modulus in terms of \(M\).
By (3) the sum of absolute changes in \(A_i\) on replacing \(u_i\) by \(\cos\theta_i\) is \(O_M(1)\), since the defining polynomial has bounded derivative on the relevant disk.
The identity \(\cos^2 x(1-\cos^2 x)=(1-\cos(4x))/8\) and (4) give \(g^{-1}\sum_i A_i\to1/8\).

For fixed real \(t\), put \(\theta=tg^{-1/4}\) and \(x=(1-\cos\theta)^2=t^4/(4g)+O_t(g^{-3/2})\).
Eventually \(|x A_i|\le1/2\) at every position.
The logarithmic series at one gives \(|\log(1-xA_i)+xA_i|\le2|xA_i|^2\) even for complex \(A_i\).
Exponentiating the sum of these logarithms in (16) yields
\[
 |\phi_g(tg^{-1/4})|^2
       =\exp\left(-x\sum_i A_i+O_M(gx^2)\right)
                \longrightarrow \exp(-t^4/32).                       \tag{17}
\]
The same calculation applies to \(F=1+z^{2g}\) with \(q=1\) and \(g\to\infty\).
All radial displacements then vanish and the \(2g\) angles \((2j+1)\pi/(2g)\), \(0\le j<2g\), give (4) by equally spaced integration.

Set \(\varepsilon=\sum_C(-w_C)_+\).
For ordered pairs \(C,C'\) the total absolute weight of the negative products \(w_Cw_{C'}\) is \(2\varepsilon(1+\varepsilon)\).
For \(y=\theta(Y(C)-Y(C'))\) we have
\[
 \sum_{C,C'} w_Cw_{C'}\cos(ny)=|\phi_g(n\theta)|^2
                      \qquad(n=1,2)
\]
by taking real parts of the product with the conjugate.
Summing \(3-4\cos y+\cos(2y)=2(1-\cos y)^2\in[0,8]\) against the signed products over all ordered pairs gives
\[
       3-4|\phi_g(\theta)|^2+|\phi_g(2\theta)|^2
                          \ge -16\varepsilon(1+\varepsilon).
\]
Choose \(t>0\) with \(\exp(-t^4/32)=9/10\).
By (17) the left side tends to \(3-4(9/10)+(9/10)^{16}<-41/100\).
Since \(16(1/40)(1+1/40)=41/100\), eventually \(\varepsilon>1/40\).
This lower bound concerns the product weights defined above (15).
For the torsion example a point mass at \(F\) itself also satisfies both identities and has zero negative mass.

<a id="example"></a>
## Real perturbations with one denominator prime

For \(g=3^b\) with integer \(b\ge2\), put \(\epsilon=g^{-2}\), \(\lambda=2g^{-3}\) and
\[
 R_g(z)=z^{2g}-\lambda(z^{g+1}+z^{g-1})-(2+\epsilon)z^g+1 .
\]
The sum of absolute coefficients of \(R_g-(1-z^g)^2\) is \(\epsilon+2\lambda\to0\).
This construction adapts the [irreducible family of C345 v142](Yin_C_G0345_v142.md#family) by changing the two coefficients in the equation for \(z^g+z^{-g}\).
The integer polynomial \(g^3R_g\) has content one since \(g^3\) is odd and the coefficient at degree \(g-1\) is \(-2\).
Its reduction modulo two is \(z^{2g}+z^g+1\), irreducible by the order calculation in that family for \(g=3^b\).
Since the leading coefficient stays nonzero modulo two, any nontrivial factorization over \(\mathbb Q\) would give by primitivity a factorization modulo two with both degrees positive.
Thus \(R_g\) is irreducible over \(\mathbb Q\).

At a root, \(w=z^g+z^{-g}=2+\epsilon+\lambda(z+z^{-1})\).
No root lies on the circle, since there the right side is at least \(2+\epsilon-2\lambda>2\).
Reciprocity therefore gives \(g\) exterior roots.
With \(s=|\log|z||\), the [endpoint identity](Yin_C_G0948_v6.md#traces) gives
\[
 4\cosh(gs)=|w-2|+|w+2|
       \le 4+2\epsilon+2\lambda|z+z^{-1}|
       \le 4+2\epsilon+4\lambda\cosh s .
\]
Equality throughout forces \(z+z^{-1}\) to be positive real and \(|z+z^{-1}|=|z|+|z|^{-1}\), hence \(z>0\).
The function \(\cosh(gs)-\lambda\cosh s\) is strictly increasing for \(s>0\), since \(g\sinh(gs)>\lambda\sinh s\).
It starts below \(1+\epsilon/2\) and tends to infinity.
At its unique crossing \(s_0>0\), \(e^{s_0}\) is a root, and the preceding inequality makes it the unique root of largest modulus.
If two distinct roots had a torsion quotient, sending the first to this largest root by a splitting field automorphism would give another root of the same modulus.
It follows that the \(2g\) images remain distinct after any common positive power, so every such power of a root has degree \(2g\).

Now \((1-\lambda)\cosh(gs_0)\le1+\epsilon/2\), so \(\cosh u\ge1+u^2/2\) gives
\[
 0<m(R_g)\le gs_0=O(1/g),\qquad m(g^3R_g)=3\log g+m(R_g).
\]
For \(T=1+z^{2g}\) we have \(z^{g-1}\mid R_g-T\).
Multiplying at \(z,-z\) shows that \(z^{g-1}\) also divides \((R_g)_{[2]}(z^2)-T_{[2]}(z^2)\).
Since \(2h\le k\le g-2\), the point mass at \(T\) matches the two prescribed intervals for \(R_g\) at power one.
The coefficient of \(z^{g-1}\) in \(R_g\) has denominator \(g^3\), a power of three.
The cost of that denominator enters the leading coefficient of the integer input.

<a id="limits"></a>
## What information is missing?

Equation (1) concerns sums over all subsets of each size, including multiplicities of equal products.
It supplies no representation of a specified individual Galois orbit inside such a sum.
The choice of weights in (1) can change even between \(P\) and \(P_{[2]}\).
An argument using (2) to contradict shrinking would have to produce a common family of weights with all three required bounds.
The exact signed construction fails the negative mass bound even on the torsion grid.
The rational examples show why (11) needs a restriction on the coefficients, and (13) uses the integer lower bound for the first nonzero difference.
The comparison leaves open how to obtain the required common average from an arbitrary shrinking record.

## Assessment history

### Decision separate-and-joint-averages

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:11 |
| status | proved |
| reason | I adopt (1), (2), their uniform forms and the two examples after R2831. I checked the correction at the interior nodes by moving just the negative terms, the denominator 4^g, both tail orders in (14) and the use of (13) with the positive part of the signed weights. The separate laws may vary with the power. The explicit signed law pays for a negative part even in the torsion example. A general construction of compatible weights remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C993 v1](#statement) | Positive cyclotomic representations for each power separately and exclusion of common weights with the three stated errors. |
| argument | [Powered roots](#angles) | Uniform control of the phases and radial displacements. |
| argument | [Two endpoints](#weights) | Integer coefficients and signed weights before interpolation. |
| argument | [Adjacent counts](#count) | Uniform comparison under replacements on an interior interval. |
| argument | [Size of weights](#entropy) | Logarithmic growth inside and control of the negative tails. |
| argument | [Interpolation](#interpolation) | Redistribution at consecutive integer nodes preserving the coefficient prefix. |
| argument | [First difference](#agreement) | Uniform upper bound for the first unequal coefficient. |
| argument | [Imaginary axis](#coefficient) | An integral coefficient difference forces a lower bound in mean square. |
| argument | [Errors](#errors) | Squaring and the variance calculation with signed weights. |
| argument | [Three traces](#three) | Exact common law with a quantitative cost in negative mass. |
| argument | [Rational controls](#example) | Full degree after powering and the denominator cost. |
| argument | [Scope](#limits) | Remaining requirement on compatible weights. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and the degrees of powers. |
| dependency | [C933 v8](Yin_C_G0933_v8.md#powers) | Integral trace polynomial and powered roots. |
| dependency | [C345 v108](Yin_C_G0345_v108.md#phases) | Discriminant bound for phases. |
| dependency | [C948 v6](Yin_C_G0948_v6.md#traces) | Sum of endpoint distances. |
| dependency | [C345 v961](Yin_C_G0345_v961.md#statement) | Fixed fraction of coefficient agreement. |
| dependency | [C345 v961](Yin_C_G0345_v961.md#integer) | Integral conclusion forbidding that agreement. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#symmetric) | Symmetric polynomials over the integers. |
| support | [C923 v1](Yin_C_G0923_v1.md#exterior) | Power sums over subsets. |
| support | [C984 v5](Yin_C_G0984_v5.md#statement) | One denominator prime as a control. |
| support | [Enc26](../audits/literature/Enc26/readme.md#uniform) | Bernstein approximation proved directly. |
| support | [Nat26](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Interpolation at consecutive nodes. |
| support | [Nat26 formula](../literature/pdf/Nat26/section-18-12-20261103.html#E10) | Normalization for the Chebyshev polynomials of the second kind. |
| support | [RV08](../audits/literature/RV08/readme.md#edition) | Characteristic function convention. |
| support | [C345 v142](Yin_C_G0345_v142.md#family) | Family adapted for the rational test. |
| support | [R2167](../audits/reviews/Yin_R_G2167_v1.md#finding) | Review of the fixed fraction argument. |
| support | [R2168](../audits/reviews/Yin_R_G2168_v1.md#finding) | Additional review of the integral test. |
| review | [R2831](../audits/reviews/Yin_R_G2831_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-separate-and-joint-averages)
