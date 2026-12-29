---
author: Yin
---

# The sharp joint height for two simple zeros and the extra cost of a third factor

<a id="statement"></a>
## Three limiting costs

In draft D208 I investigated, as a research delegate for Sheng Yin on 29 December 2026 UTC, [the angular cost of conjugate factors](../strategies/Yin_S_G0059.md#selection) under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher supplied the half-circle test used below and asked whether it leaves a uniform gap for two zeros or for at least three factors.
A conditional quantile gives the sharp bound for two zeros and identifies all optimizing scalar shifts.
The coordinating researcher incorporated the [uniform support bound](Yin_C_G0981_v4.md#support) to remove a restriction on total multiplicity.

Use the [joint height](Yin_C_G0904_v282.md#statement) \(T\), natural logarithms and probability Haar measure \(\nu\) on the circle \(\mathbb T\).
Take reciprocal algebraic units \(x\) of degrees \(d\to\infty\), with bounded positive total logarithmic measure and with every positive power of degree \(d\), as for [shrinking strict records](Yin_C_G0904_v287.md#statement).
For distinct conjugates \(\alpha_j\) of each \(x\) choose one \(\beta_j\) per selected conjugate, with \(\beta_j^{m_j}=\alpha_j^{n_j}\) for some positive integers \(m_j,n_j\).
This permits positive rational powers multiplied by roots of unity.
Suppose \(\sum_j h(\beta_j)\to0\) for the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Write
\[
 R(z)=\lambda z^\ell\prod_{j=1}^k(z-\beta_j)^{a_j},
 \qquad \lambda\in\overline{\mathbb Q}^{\times},\quad
 \ell\in\mathbb Z,\quad a_j\in\mathbb Z\setminus\{0\},\quad N=\sum_j|a_j|.
\]
We allow unbounded \(N\).
For \(T(R)\le2c_0\) the [bound on multiplicities](Yin_C_G0981_v4.md#support) gives \(N\le N_0\) eventually with an absolute constant \(N_0\), where \(c_0\) is the absolute constant defined below.

Put \(F(z)=\log|1-z|\), ignoring null sets, and take independent Haar \(X,r\) on \(\mathbb T\).
Define
\[
 S_r(X)=F(X)+F(rX),\qquad
 \Pr_X(S_r(X)<q(r,p))=p\quad(0<p<1).
\]
There is a unique \(p_*\in(1/3,1/2)\) with \(\mathbb E_r q(r,p_*)=0\).
Write \(q(r)=q(r,p_*)\) and set
\[
 c_0=\tfrac12\mathbb E|F(X)|,\qquad
 c_1=\frac{7\zeta(3)}{2\pi^2},\qquad
 c_2=\tfrac12\mathbb E|S_r(X)-q(r)|.
\]
Then
\[
 c_0<c_1<c_2<\tfrac12\mathbb E|S_r(X)|<2c_0 .
 \tag{1}
\]

Use a uniform embedding \(\sigma\) of a number field \(K\) containing all the data and set
\[
 w_j=\frac{\sigma\beta_j}{|\sigma\beta_j|},\quad
 t_\sigma=\log|\sigma\lambda|,\quad
 B=\frac1{[K:\mathbb Q]}\sum_{\mathfrak p}\big|\log|\lambda|_{\mathfrak p}\big|
\]
with the [finite normalization](Yin_C_G0904_v287.md#statement) using integer orders.

* For \(k=2\) and \((a_1,a_2)=(1,-1)\), we have \(\liminf T(R)\ge c_1\).
  Convergence to \(c_1\) is equivalent to \(h(\lambda)\to0\).
* For \(k=2\) and \((a_1,a_2)=(1,1)\), we have \(\liminf T(R)\ge c_2\).
  Convergence to \(c_2\) is equivalent to
  \[
                 B+\mathbb E_\sigma|t_\sigma+q(w_1/w_2)|\longrightarrow0 .
                 \tag{2}
  \]
  The same holds for two simple poles after replacing \(R\) by \(1/R\).
  For any such sequence of selected points, algebraic units \(\lambda\) can realize (2), and then \(h(\lambda)\to\tfrac12\mathbb E_r|q(r)|>0\).
* If some \(|a_j|\ge2\), then \(\liminf T(R)\ge2c_0\).
  If \(N\ge3\), then \(\liminf T(R)\ge c_2+\eta\) for some absolute \(\eta>0\).

Thus for \(N\ge2\) the limit \(c_1\) requires eventually the first configuration up to reordering and its scalar condition.
If that configuration is excluded throughout a sequence with \(N\ge2\), the limit \(c_2\) requires eventually the second configuration and its scalar condition, allowing inversion separately for each function.
For the gap with \(N\ge3\) it suffices to treat the case of simple factors with \(3\le N\le N_0\).
Indeed the other cases give at least \(2c_0\) in the limit, so we take the smaller of \(2c_0-c_2\) and the gap for that bound on \(N\).

<a id="angles"></a>
## Two and three selected points

For two or three distinct indices the ratios of the other \(w_j\) to the first of them converge jointly in law to independent Haar variables.
Indeed fix a nonzero integer character \((b_j)\) on these points with \(\sum b_j=0\) and put \(y=\prod\beta_j^{b_j}\).
Its height tends to zero by the height inequalities in [C904 v287](Yin_C_G0904_v287.md#statement).
Raise it to a common multiple of the \(m_j\), giving a monomial in the original conjugates with exponents of the same signs as the \(b_j\).
Combine exponents in each inverse pair by subtraction.
Some resulting exponent is nonzero, since either there is a singleton among the indices with nonzero \(b_j\), or there are just two such indices forming an inverse pair and their signs differ.

For one such nonzero exponent, [the supported three-cycles](Yin_C_G0904_v287.md#rank) move its inverse pair to any position in its block except the at most two other occupied labels, fixing the conjugates at those other labels.
The resulting images are distinct by the nontorsion quotient property.
Thus the degree of this power, hence also that of \(y\), tends to infinity as the block size does.
This proves in particular that the selected \(\beta_j\) are distinct for sufficiently large \(d\).
Apply [the phase bound over \(\mathbb Q\)](Yin_C_G0904_v271.md#phases) to \(y\).
Every nonconstant character of the ratios has vanishing limiting mean, giving the assertion by trigonometric approximation.
For independent Haar \(z\), the two or three \(z/w_j\) consequently converge jointly in law to independent Haar variables as well.

Write \(U(z)=\sum_j a_jF(z/w_j)\).
For bounded \(N\) we have
\[
 T(R)=\tfrac12 B+\tfrac12\mathbb E_\sigma\int_{\mathbb T}|U(z)+t_\sigma|\,d\nu(z)+o(1),
 \qquad |\mathbb E_\sigma t_\sigma|\le B,\qquad 2h(\lambda)=B+\mathbb E_\sigma|t_\sigma|.
 \tag{3}
\]
Indeed all \(\beta_j\) are units, so [the calculation for monic factors](Yin_C_G0904_v287.md#pairing) gives the same formula before passing to phases with the extra term \(\tfrac12\sum_j |a_j|h(\beta_j)\) and the actual logarithms of the linear factors.
The [radial estimate](Yin_C_G0904_v287.md#inverse) bounds the \(L^1\) error of each replacement by \(\big|\log|\sigma\beta_j|\big|\), of mean \(2h(\beta_j)\).
The last two assertions in (3) follow from the product formula.

<a id="quantile"></a>
## The conditional quantile

After rotating \(X\) and folding its argument into \([0,\pi]\) we have
\[
 S_r(X)=\log|2\cos v-2u|,\qquad
 u=|1+r|/2,\qquad v\ \text{uniform on }[0,\pi].
\]
This follows by placing the two points at opposite angles about the midpoint of the shorter arc.
The distribution has no atoms and its support is \((-\infty,\log(2+2u)]\).
Its distribution function at a finite level is continuous jointly in \(u\) and that level by bounded convergence.
Strict increase below the upper endpoint then gives a unique quantile, continuous jointly in \(r,p\) for \(0<p<1\).
In particular \(q(\bar r,p)=q(r,p)\).

The probability of \(S_r(X)<0\) equals
\[
 \frac1\pi
 \begin{cases}
  \arccos(u-1/2)-\arccos(u+1/2),&0\le u\le1/2,\\
  \arccos(u-1/2),&1/2\le u\le1.
 \end{cases}
\]
It increases strictly from \(1/3\) to \(1/2\) and decreases strictly to \(1/3\), by differentiation.
Hence the continuous strictly increasing mean of \(q(r,p)\) has opposite signs at \(p=1/3,1/2\).
This gives \(p_*\) and shows \(q(r)\) takes both signs.

For an integrable real boundary function \(V\), a measurable real test \(g\) with \(|g|\le1/2\) and \(s\in\mathbb R\), write
\[
 D(V,g,s)=\int\big(\tfrac12|V+s|-g(V+s)\big)\,d\nu\ge0.
\]
Use
\[
 g_r(X)=\tfrac12-\mathbf1_{\{S_r(X)<q(r)\}},\qquad
 m=\int g_r\,d\nu=\tfrac12-p_* .
\]
Then \(D(S_r,g_r,-q(r))=0\) and \(\mathbb E[g_r(X)S_r(X)]=c_2\), since \(\mathbb E_r q(r)=0\).
For each \(r\), equality in the test requires \(s=-q(r)\), since any other threshold changes the sign on a set of positive measure.
In particular \(c_2<\tfrac12\mathbb E|S_r(X)|\), using \(s=0\) and the nonconstant quantile.
Put \(Y=rX\), so that \(X,Y\) are independent Haar.
The triangle inequality is strict on a set of positive measure for \(F(X)+F(Y)\), giving the final inequality in (1).

For the lower comparison take
\[
 g_0(X,Y)=-\tfrac12\operatorname{sgn}(\operatorname{Re} X+\operatorname{Re}Y)
          =\tfrac12\operatorname{sgn}(F(X)-F(-Y)).
\]
At fixed \(r\ne-1\) this test has mean zero and differs from \(g_r\) on a set of positive measure because \(m>0\).
By symmetry in \(X,Y\), followed by exchangeability of \(X,-Y\),
\[
 \mathbb E[g_0(X,Y)S_r(X)]
   =2\mathbb E[g_0(X,Y)F(X)]
   =\tfrac12\mathbb E|F(X)-F(-Y)|=c_1 .
\]
The last equality follows from [the product Haar calculation](Yin_C_G0147_v22.md#constant), and the [single point comparison](Yin_C_G0981_v4.md#scalar) gives \(c_0<c_1\).
Subtracting \(q(r)\) from \(S_r(X)\) leaves this test integral unchanged, and the difference of the two tests makes the bound strictly smaller than \(c_2\).
This proves (1).

<a id="loss"></a>
## The test at each embedding

Inverting \(R\) preserves the height.
For two positive entries numbered \(1,2\), use \(r=w_1/w_2,\ X=z/w_1\), and take \(g(z)=g_r(X)\).
The test has fixed mean \(m\) at each embedding.
For this or any other test with constant mean \(m\) and \(|g|\le1/2\), (3) gives
\[
 T(R)=
 \mathbb E_\sigma\int g U\,d\nu+
 \mathbb E_\sigma D(U,g,t_\sigma)+
 B/2+m\mathbb E_\sigma t_\sigma+o(1).
 \tag{4}
\]
The last two terms before the error have sum at least \((1/2-|m|)B\).

For the test \(g_r\), the two selected terms, counted once each, contribute \(c_2+o(1)\) to the first integral after averaging.
Every term from a third position contributes \(o(1)\) there by [the three-point law](#angles), since its logarithm is centered and independent of the two test angles in the limit.
For clarity, the translated logarithms are continuous as an \(L^1(\nu)\)-valued function of the phases, by truncation from below with translation invariant error.
The indicator defining the test converges pointwise almost everywhere for converging phases, because the threshold is continuous and its level set has measure zero.
Thus the integrated products are continuous in the phase ratios, by the \(L^1\) continuity and bounded convergence against the fixed limiting integrable function.
This justifies passage to the angle law even for the unbounded logarithms.

If \(a_1\ge2\), instead take \(g(z)=\tfrac12\operatorname{sgn}F(z/w_1)\), of constant mean \(1/6\).
The first integral in (4) is \(a_1 c_0+o(1)\) by the two-point law, with the same continuity argument.
This proves the assertion for repeated factors, allowing inversion first.
For a pair of distinct simple zeros we have \(U=S_r(X)\).
The loss \(D(S_r,g_r,s)\) is continuous in \((r,s)\) and vanishes only at \(s=-q(r)\).
Moreover
\[
 D(V,g,s)\ \ge\ (1/2-|m|)|s|-\|V\|_1 .
 \tag{5}
\]
Thus the loss for two zeros has a positive minimum away from any fixed neighborhood of its zero set on a bounded range of \(s\), and dominates a fixed positive multiple of \(|s|\) for all sufficiently large \(|s|\), uniformly in \(r\).
Since \(q\) is bounded, vanishing expected loss implies \(\mathbb E_\sigma|t_\sigma+q(w_1/w_2)|\to0\) by first controlling the tail, then the bounded range.
The converse follows from the Lipschitz bound one in \(s\).
Together with (4) and \(|m|<1/2\), this proves (2) as an equivalence.

For a simple zero and a simple pole, take \(V=F(X)-F(rX)\), \(g=\tfrac12\operatorname{sgn} V\).
The test has mean zero since \(X\mapsto\overline{rX}\) exchanges the two logarithms.
The first term in (4) tends to \(c_1\) by the two-point law and \(L^1\) continuity.
The loss is
\[
 D(V,g,s)=\tfrac12\int (|s|-|V|)_+\,d\nu
\]
by symmetry.
It is continuous in \((r,s)\) and vanishes only at \(s=0\), since \(V\) is continuous and zero at a midpoint of the longer arc between the two points for \(r\ne1\), and is identically zero almost everywhere for \(r=1\).
Apply (5) as above to conclude that \(T(R)\to c_1\) exactly when \(B+\mathbb E_\sigma|t_\sigma|\to0\).

<a id="third"></a>
## The additional cost of a third point

Suppose now that all entries have absolute value one and \(3\le N\le N_0\).
Two entries have the same sign, so after inversion if needed take \(a_1=a_2=1\) and use \(g_r\) in (4).
We show that the expected loss is bounded away from zero.
Fix a third entry and consider the event that the first three phases are distinct and
\[
 a_3\big(S_r(w_3/w_1)-q(r)\big)>0 .
\]
By the three-point law its probability tends to \(1-p_*\) for \(a_3=1\) or \(p_*\) for \(a_3=-1\), on subsequences of fixed sign.
Indeed \(w_3/w_1,w_3/w_2\) tend jointly to independent Haar variables, and the level set has limiting measure zero.
The limiting law therefore gives positive mass to a strict inequality with a fixed small positive margin.
We may also impose that all pairwise distances \(|w_i-w_j|\) exceed the same small margin while keeping probability bounded below by a positive constant depending only on \(N_0\).
To see this take a smaller margin if necessary and use the two-point law with the union bound over at most \(\binom{N_0}2\) pairs.
Convergence for these tests follows by continuous approximation of interval indicators, since the nonzero distance boundaries and the logarithmic level boundaries have limiting measure zero.

On the compact set where both inequalities hold with weak inequality at the chosen positive margin, \(D(U,g,s)>0\) for every finite \(s\).
In fact near \(z=w_3\) the test has sign \(a_3\) and magnitude \(1/2\), while \(U(z)+s\) has sign \(-a_3\) sufficiently close to \(w_3\) because only its third term is singular there.
The loss is continuous in all positions and \(s\) by the same \(L^1\) and indicator argument as in (4).
By (5) and \(\|U\|_1\le N_0\|F\|_1\), the loss grows to infinity uniformly as \(|s|\to\infty\).
It follows that the loss has a strictly positive lower bound on this event, uniform over the finitely many patterns of signs and lengths.
This proves the asserted gap above \(c_2\) without any joint independence assumption on four points.

<a id="attainment"></a>
## Algebraic scalars realizing the conditional quantile

For any number field \(E\), consider a real vector indexed by its embeddings, equal on conjugate embeddings and of mean zero.
Take one coordinate per complex pair with weight two, leaving weight one at the real places.
The resulting vector lies in the sum-zero hyperplane of [the logarithmic unit lattice](../audits/literature/Con26/Yin_U002.md#con26-u002) for the ring of integers of \(E\).
Rational linear combinations of a lattice basis are dense there.
Hence for any prescribed positive error, we can approximate the vector in every coordinate by the weighted logarithm of a unit divided by a positive integer \(M\).
For the zero-dimensional case take the unit one.
Take \(\lambda\) to be any \(M\)-th root of the unit.
It is an algebraic unit and all extensions of a given embedding have the same logarithmic modulus on \(\lambda\), equal to the divided logarithm after removing the weight.

In fact there is an exact formula for any fixed list of distinct algebraic units \(\beta_j\), without size or degree conditions.
Let \(E\) contain them, put \(V_\sigma(z)=\sum_j a_j\log|z-\sigma\beta_j|\) for embeddings of \(E\) and minimize over vectors \(v\) as above.
Then
\[
 2\inf_{\lambda\in\overline{\mathbb Q}^{\times}}T(R)
    =\sum_j|a_j|h(\beta_j)
       +\min_v\mathbb E_\sigma\int|V_\sigma(z)+v_\sigma|\,d\nu(z).
 \tag{6}
\]
The minimum exists by continuity and growth to infinity with \(\mathbb E_\sigma|v_\sigma|\) on this finite-dimensional space.
For the lower bound use the exact calculation before the phase replacements in (3).
Average the logarithms of \(\lambda\) over extensions of each \(\sigma\), which can only decrease the integral by convexity and gives a vector constant on conjugate embeddings.
Subtracting its mean increases the integral by at most the absolute value of that mean, which the product formula bounds by \(B\).
This proves the lower bound, and the approximation by roots of units gives the reverse inequality since they have \(B=0\).

For two simple zeros we only need approximation over \(E=\mathbb Q(\beta_1/\beta_2)\).
The proposed logarithms \(-q(w_1/w_2)\) agree on conjugate embeddings of \(E\) and have mean \(o(1)\) by the two-point law.
Subtract their mean and use an approximation error tending to zero, allowing the denominator \(M\) to vary with the input.
Then (2) holds and \(T(R)\to c_2\).
Conversely (2) implies \(h(\lambda)\to\tfrac12\mathbb E_r|q(r)|>0\) by (3), continuity of \(q\) and the two-point law.

This identifies the sharp limiting cost when one may choose the scalar in arbitrary algebraic extensions.
The argument supplies no upper bound from shrinking total measure for a function with growing support, the remaining obstruction in [the strategy](../strategies/Yin_S_G0059.md#selection).

## Assessment history

### Decision quantile

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:40 |
| status | proved |
| reason | I accept the three costs and their classification. I checked the threshold probabilities, the scalar condition at each embedding and the collision exclusion around a third point. The absolute bound on the number of simple factors in the low range is now available. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C981 v5 statement](#statement) | All sequences, signs, multiplicities, constants, equivalences, realization and eventual classifications. |
| argument | [Angular laws](#angles) | Characters on at most three points, moving exponents and the height reduction (3). |
| argument | [Conditional quantile](#quantile) | All phases, continuity, centering, uniqueness and strict comparisons in (1). |
| argument | [Loss](#loss) | Uniform scalar bounds (4)–(5), repeated factors and both directions of the pair criteria. |
| argument | [Third point](#third) | Both signs, uniform separation and compactness over all permitted patterns. |
| argument | [Attainment](#attainment) | Fixed-list formula (6), scalar approximation in extensions and limiting height in (2). |
| support | [C981 v4 hypotheses](Yin_C_G0981_v4.md#statement) | Selection per conjugate, rational powers and height sum without multiplicities. |
| dependency | [C981 v4 support](Yin_C_G0981_v4.md#support) | Bound at twice the single-factor constant, including radical degrees and the sparse evaluation argument. |
| dependency | [C981 v4 scalar](Yin_C_G0981_v4.md#scalar) | Single-point comparison with the difference mean and finite normalization. |
| dependency | [C904 v282](Yin_C_G0904_v282.md#statement) | Reduced Laurent pair height (1), arbitrary number fields, inversion and monomial factors. |
| dependency | [C904 v287 hypotheses](Yin_C_G0904_v287.md#statement) | Record comparison, inverse pairs, degree stability, finite orders and height inequalities. |
| dependency | [C904 v287 rank](Yin_C_G0904_v287.md#rank) | Supported three-cycle lifts fixing the other occupied roots in (4). |
| dependency | [C904 v287 pairing](Yin_C_G0904_v287.md#pairing) | Calculation of (9) applied occurrence by occurrence to distinct unit factors with multiplicities. |
| dependency | [C904 v287 radial estimate](Yin_C_G0904_v287.md#inverse) | Nonnegative radial remainder, translation continuity and trigonometric approximation. |
| dependency | [C904 v271 phases](Yin_C_G0904_v271.md#phases) | Inequality (3) over the rationals for each fixed character monomial. |
| dependency | [C147 v22](Yin_C_G0147_v22.md#constant) | Folded quantile and product Haar difference integral only. |
| support | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height and total logarithmic measure. |
| dependency | [Con26](../audits/literature/Con26/Yin_U002.md#con26-u002) | Section 3, pp. 4–7, full lattice in every signature and complex weights. |
| review | [R2702](../audits/reviews/Yin_R_G2702_v1.md#finding) | Independent review of the statements and proof including the support input, sharpness by roots of units and the absolute gap above the cost of two zeros. |

## Current assessment

[Selected decision](#decision-quantile)
