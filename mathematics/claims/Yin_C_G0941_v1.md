---
author: Yin
---

# The cost of changing a few coefficients of an integer polynomial of small Mahler measure

<a id="origin"></a>
## Question and method

I proposed this argument as a strategy delegate for Sheng Yin on 27 December 2026 UTC and developed the proof in a separate assignment beginning at 2026-12-27T17:52 UTC.
The question comes from [S1](../strategies/Yin_S_G0001.md#adaptive-allocation) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
Can a change at a few exponents take a strict record of very small positive measure to another polynomial of bounded measure?

The [perturbation estimate in C345 v900, (3)](Yin_C_G0345_v900.md#gap) allows arbitrary coefficient heights under fixed bounds on the span of the change and the number of nonzero roots of the original polynomial off the circle.
Here the exponents of the change can be arbitrarily far apart and the original polynomial can have any number of roots off the circle.
We assume coprimality and charge for the measure of the original polynomial and the coefficient length of the primitive part of the change.
The [Taylor estimate in C917 v240, (1)](Yin_C_G0917_v240.md#statement) counts occupied positions in an initial interval of a series.
Our estimate counts the positions where two polynomials differ, even when both have many common nonzero coefficients.

We use the [normalized derivatives in C345 v902, (5)–(6)](Yin_C_G0345_v902.md#derivatives) to bound the effect of cancellation on the circle.
At each nonzero root of the difference we recover an integral prefix of that difference by interpolation on its exponents.
We choose the prefix separately on each rational conjugacy class, then select one linear combination of derivatives for all the roots.

<a id="statement"></a>
## Two polynomials with a sparse difference

Use natural logarithms and probability arclength \(d\nu=dt/(2\pi)\) on \(z=e^{it}\).
Write \(\log^+u=\max(0,\log u)\) and \(\log^-u=\max(0,-\log u)\) for \(u>0\), with \(\log^+0=0\).
For a nonzero complex polynomial \(T\) use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) and the quantities
\[
 \begin{aligned}
 m(T)&=\int\log|T|\,d\nu
      =\log|\operatorname{lc}T|+\sum_{T(\alpha)=0}\log^+|\alpha|,\\
 H(T)&=\int\log^+|T|\,d\nu,\qquad
 \ell(T)=\sum_j|[z^j]T|.
 \end{aligned}
\]
We also put \(\ell(0)=0\) and \(\deg0=-\infty\) for use in interpolation.
All root sums and products count multiplicities unless we specify distinct roots.
All circle logarithms of nonzero polynomials are integrable, including at circle roots.

Let \(P,Q\in\mathbb Z[z]\) be nonzero and coprime over \(\mathbb Q\), with \(P(0)=1\), \(\deg P\ge1\) and \(Q\ne P\).
Write
\[
 Q-P=cC,\qquad c=\operatorname{cont}(Q-P)>0,\qquad
 C\in\mathbb Z[z]\ \text{primitive},\qquad s=\#\operatorname{supp}C .
\]
Then
\[
 \boxed{\quad H(P)\le m(P)+m(Q)+5\log\ell(C)+13s\log(2s).\quad}       \tag{1}
\]
The estimate is uniform in both degrees and in the content \(c\).

Call a monic integer polynomial \(R\) of degree \(d\ge1\) a [strict record](Yin_C_G0933_v35.md#records) if \(m(R)\) is the smallest positive total logarithmic Mahler measure through degree \(d\) and is strictly smaller than the corresponding minimum through degree \(d-1\).
Along any sequence of strict records with \(\mu=m(R)\to0^+\), there is an absolute \(\kappa>0\) such that eventually, simultaneously for every integer \(a\ge1\) and every nonzero \(Q\in\mathbb Z[z]\) with \(R(z^a)\nmid Q\),
\[
 \boxed{\quad m(Q)+5\log\ell(C)+13s\log(2s)\ge\kappa\mu^{-1/3},
         \qquad P(z)=R(z^a).\quad}                                   \tag{2}
\]
Here \(C,c,s\) refer to \(Q-P\) as in (1).
In particular, for \(m(Q)\) bounded by a fixed constant we have
\[
                  s\log(2s)+\log\ell(C)\gg\mu^{-1/3}.                \tag{3}
\]
For a change at a single exponent, (2) gives
\[
                 m\big(R(z^a)+u z^b\big)\gg\mu^{-1/3}               \tag{4}
\]
uniformly for integers \(a\ge1\), \(b\ge0\) and \(u\ne0\).

<a id="derivatives"></a>
## An upper bound from three pairs of polynomials

Put \(d_P=\deg P\), \(D=\max(d_P,\deg C)\), \(L=D^{-1}z\,d/dz\) and \(r=\max(1,s-1)\).
All three polynomials \(P,Q,C\) have degree at most \(D\).
For a nonzero polynomial \(T\) of degree at most \(D\) put
\[
               M_T=\max_{0\le j\le r}\frac{|L^j T|}{|T|}.
\]
The [boundary calculation in C345 v901, (10)](Yin_C_G0345_v901.md#boundary) gives \(\int\log^+|LT/T|\,d\nu\le\log 6\).
Indeed the two sums there each contribute at most \(\log 2\) and the remaining factor is \(3/2\).
For nonconstant \(T\) every \(L^iT\) is nonzero and has degree at most \(D\).
Factoring \(L^jT/T\) into successive ratios as in [C345 v902, (6)](Yin_C_G0345_v902.md#derivatives) and summing their positive logarithms gives
\[
                      \int\log M_T\,d\nu\le r\log 6 .                \tag{5}
\]
For constant \(T\) we have \(M_T=1\).

For \(1\le j\le r\) define
\[
 W_j=P L^j C-C L^j P
     =Q L^j C-C L^j Q
     =c^{-1}(P L^j Q-Q L^j P).
\]
The equalities use linearity and \(Q=P+cC\).
Take any \(W=\sum_{j=1}^r\eta_j W_j\ne0\) with \(|\eta_j|\le1\).
At almost every point on the circle, choose a polynomial of maximal modulus among \(P,Q,C\).
Use the expression for \(W_j\) in the other two polynomials.
Since \(c\ge1\) and \(M_T\ge1\), we obtain
\[
       |W|\max(|P|,|Q|,|C|)\le 2r\,|PQC|\,M_P M_Q M_C .
\]
Also \(\log^+|P|\le\log\max(|P|,|Q|,|C|)+\log^-|C|\).
Integration, (5) and \(m(C)+\int\log^-|C|\,d\nu=H(C)\) give
\[
            H(P)\le m(P)+m(Q)+H(C)+\log(2r)+3r\log 6-m(W).         \tag{6}
\]
We will choose \(W\) with a lower bound for \(m(W)\) independent of \(D\).

<a id="gaps"></a>
## Extreme coefficients and the choice of a gap

Write \(C=\sum_{i=1}^s c_i z^{a_i}\) with \(c_i\ne0\) and \(0\le a_1<\cdots<a_s\le D\).
Let \(n=a_s-a_1\).
If \(n\le D/2\), then \(\max(a_1,|d_P-a_s|)\ge D/4\).
Indeed if \(D=a_s\) then \(a_1\ge D/2\), and if \(D=d_P\) then \(a_1+d_P-a_s=D-n\).
The coefficients of \(W_1\) at \(a_1\) and \(d_P+a_s\) are respectively
\[
        \frac{a_1 c_1}{D},\qquad
        \frac{(a_s-d_P)c_s\operatorname{lc}P}{D}.
\]
They occur at the two ends of the possible support because \(P(0)=1\).
At least one has modulus at least \(1/4\) by integrality.
The root formula bounds \(m(W_1)\) below by the logarithm of either nonzero extreme coefficient, using reversal and removal of an initial monomial for the lower end.
Thus we can take \(W=W_1\) with \(m(W)\ge-\log4\), including when \(C\) is a monomial.

Suppose henceforth that \(n>D/2\), so \(s\ge2\).
Put \(T=z^{-a_1}C\) and let \(\alpha\) run over its \(n\) roots, all nonzero.
For \(1\le i<s\) set
\[
 C_i=\sum_{h=1}^i c_h z^{a_h},\qquad
 g_i=\frac{a_{i+1}-a_i}{D}.
\]
Choose \(i(\alpha)\) to maximize \(g_i\) among indices with \(C_i(\alpha)\ne0\), taking the least index at a tie, and write \(g(\alpha)=g_{i(\alpha)}\).
The first prefix is nonzero at every such root.
All the \(C_i\) have rational coefficients, so \(i(\alpha)\) is constant on each rational conjugacy class.
For example, when \(C=(1+z)(1-z^N)\) with even \(N\ge4\), the prefix before the largest gap vanishes at the double root \(-1\).
The choice at that root uses a smaller gap.

Every nonzero root of \(C\) has multiplicity at most \(s-1\).
Otherwise evaluating \((z\,d/dz)^j C\) at that root for \(0\le j<s\) would give a homogeneous Vandermonde system on the distinct \(a_i\) with nonzero solution \((c_i\alpha^{a_i})_i\).
For \(0<x\le1\), if there is a gap \(g_i\ge x\), take the first such \(i\).
Every root with \(g(\alpha)<x\) is a zero of \(z^{-a_1}C_i\), whose degree is at most \((i-1)Dx\) by the choice of \(i\).
Counting distinct zeros of this prefix and allowing multiplicity at most \(s-1\) in \(T\) gives
\[
       N(x)=\sum_{T(\alpha)=0}\mathbf 1_{\{g(\alpha)<x\}}
              \le\min(n,s^2Dx).
\]
If all gaps are smaller than \(x\), then \(n\le(s-1)Dx\), which gives the same bound.
Split the following integral at \(t=\log(s^2D/n)\) to obtain
\[
 \sum_\alpha\log\frac1{g(\alpha)}
   =\int_0^\infty N(e^{-t})\,dt
   \le n\left(1+\log\frac{s^2D}{n}\right)
   \le n\big(1+\log(2s^2)\big).                                      \tag{7}
\]

<a id="prefix"></a>
## Recovering the prefix from the derivatives

Fix \(1\le i<s\) and set \(x_h=a_h/D\) for \(1\le h\le s\).
We need a polynomial \(p_i\) taking value one at the first \(i\) nodes and zero at all the others, with
\[
            \deg p_i\le s-1,\qquad \ell(p_i)\le (4/g_i)^{s-1}.       \tag{8}
\]
On a consecutive block \(x_u,\ldots,x_v\) lying entirely on one side of the cut use the required constant polynomial \(p_{u,v}\).
When \(u\le i<v\), define recursively
\[
 p_{u,v}(X)=
 \frac{(x_v-X)p_{u,v-1}(X)+(X-x_u)p_{u+1,v}(X)}{x_v-x_u}.
\]
At either endpoint this gives the value from the shorter block containing it.
At each interior node the two shorter polynomials agree and the weights sum to one.
The denominator is at least \(g_i\), and each linear factor in the numerator has coefficient length at most two.
Submultiplicativity of coefficient length and induction give \(\deg p_{u,v}\le v-u\) and \(\ell(p_{u,v})\le (4/g_i)^{v-u}\), with the zero polynomial allowed.
Taking \(p_i=p_{1,s}\) proves (8).

The identity \(Lz^{a_h}=x_hz^{a_h}\) gives \(p_i(L)C=C_i\).
At a root \(\alpha\) of \(T\), the constant term of \(p_i\) multiplies \(C(\alpha)=0\), and \(W_j(\alpha)=P(\alpha)(L^j C)(\alpha)\).
Here \(P(\alpha)\ne0\) since a common root of \(P,C\) would be a common root of \(P,Q\).
Taking \(i=i(\alpha)\) in (8) gives
\[
  0<|P(\alpha)C_{i(\alpha)}(\alpha)|
    \le (4/g(\alpha))^{s-1}\max_{1\le j\le r}|W_j(\alpha)|.
\]
By (7) the sum of the logarithms of these interpolation factors is at most \(nE_s\), where
\[
             E_s=(s-1)\big(\log4+1+\log(2s^2)\big).
\]

<a id="norms"></a>
## Integral resultants on the separate conjugacy classes

Write \(A=|\operatorname{lc}T|=|\operatorname{lc}C|\).
By primitivity, \(T=\pm\prod_\lambda F_\lambda^{e_\lambda}\) with distinct primitive irreducible integer polynomials \(F_\lambda\) of positive leading coefficients \(A_\lambda\).
Thus \(A=\prod_\lambda A_\lambda^{e_\lambda}\).
Let \(i_\lambda\) be the common choice of prefix on the roots of \(F_\lambda\).
Each polynomial \(P C_{i_\lambda}\) has degree at most \(2D\) and is nonzero on that class.
The [resultant product formula](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) gives
\[
 \prod_{F_\lambda(\alpha)=0}|P(\alpha)C_{i_\lambda}(\alpha)|
   =\frac{|\operatorname{Res}(F_\lambda,P C_{i_\lambda})|}
           {A_\lambda^{\deg(P C_{i_\lambda})}}
   \ge A_\lambda^{-2D},
\]
since the numerator is a nonzero integer by the Sylvester determinant.
Raise this inequality to \(e_\lambda\) and multiply over the classes.
The preceding interpolation estimate now gives
\[
             A^{2D}\prod_\alpha\max_{1\le j\le r}|W_j(\alpha)|
                    \ge e^{-nE_s}.                                 \tag{9}
\]

<a id="phases"></a>
## One linear combination for all roots

Let the \(\eta_j\) be independent and uniform on the unit circle.
For each fixed \(\alpha\) choose a coordinate attaining the positive maximum in (9).
Condition on the other coordinates, so \(W(\alpha)=u\eta_j+v\) with \(|u|=\max_j|W_j(\alpha)|>0\).
The [circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
  \int\log|u\eta_j+v|\,d\nu(\eta_j)
       =\log\max(|u|,|v|)\ge\log|u|.
\]
For \(v=0\) the modulus is constant.
When \(|v|=|u|\), the zero on the integration circle gives an integrable logarithm.
The positive part is bounded uniformly in the phases for each root, so the lower bound also gives integrability over all phases.
Sum the expectations over the finite root list and use (9).
There is therefore one choice of phases for which
\[
                 A^{2D}\prod_\alpha|W(\alpha)|\ge e^{-nE_s}.         \tag{10}
\]
In particular \(W\) is nonzero and has no common root with \(T\).

Let \(d_W=\deg W\le2D\) and \(w=\operatorname{lc}W\).
Reversing the order of the two arguments in the absolute resultant gives
\[
 \begin{aligned}
 A^{2D}\prod_\alpha|W(\alpha)|
    &=A^{2D-d_W}|\operatorname{Res}(T,W)|\\
    &=A^{2D-d_W}|w|^n\prod_{W(\beta)=0}|T(\beta)|\\
    &\le \ell(C)^{2D}\exp\big(nm(W)\big).
 \end{aligned}                                                       \tag{11}
\]
Indeed \(A\le\ell(T)=\ell(C)\) and \(|T(\beta)|\le\ell(C)\max(1,|\beta|)^n\).
The factor \(A^{2D-d_W}\) allows the degree to drop in the linear combination, including \(d_W=0\).
Only the resultants in the [separate classes](#norms) require integrality.

By (10)–(11) and \(n>D/2\),
\[
                  m(W)\ge-E_s-4\log\ell(C).
\]
For \(s\ge2\) one has \(E_s\le4s\log(2s)\), since \(\log4+1+\log(2s^2)=2\log(2s)+1+\log2\le4\log(2s)\).
The [shorter span](#gaps) gave \(m(W)\ge-\log4\), which also implies \(m(W)\ge-4s\log(2s)-4\log\ell(C)\).
Now use \(H(C)\le\log\ell(C)\), \(\log(2r)\le s\log(2s)\) and \(3r\log6\le8s\log(2s)\) in (6).
This proves (1).

<a id="records"></a>
## Strict records and power substitutions

By the [record reduction in C933 v35](Yin_C_G0933_v35.md#records), eventually \(R\) is monic, irreducible and reciprocal with \(R(0)=1\), and every positive power of each root has degree \(d\).
Apply [C933 v183, (18)](Yin_C_G0933_v183.md#separation) to \(R\) with the constant polynomial \(F=1\) and degree parameter one.
This integral nonmultiple has span zero and resultant of absolute value one.
The even integer parameter there is asymptotic to \((2/\mu)^{1/3}\), so
\[
                H(R)-\mu=\int\log^-|R|\,d\nu\gg\mu^{-1/3}.           \tag{12}
\]
The map \(z\mapsto z^a\) preserves Haar probability for every integer \(a\ge1\).
Thus \(P(z)=R(z^a)\) satisfies \(H(P)=H(R)\) and \(m(P)=\mu\) even for \(a\) growing with the record.

To justify the nondivisibility hypothesis in (2), let \(\alpha\) be a root of \(R\) and \(K=\mathbb Q(\alpha)\).
Distinct conjugates have nontorsion quotient by preservation of degree under powers.
The unit class of \(\alpha\) modulo roots of unity in \(K\) is primitive by [C147 v270](Yin_C_G0147_v270.md#radicals).
Indeed \(\alpha=\xi y^j\) for a root of unity \(\xi\in K\), a unit \(y\in K\) and \(j>1\) would give \(0<m(y)=\mu/(j[K:\mathbb Q(y)])<\mu\) in degree at most \(d\), where \(m(y)\) denotes the measure of its minimal polynomial.
For any \(\beta^a=\alpha\), apply the [untwisted case of C345 v336, (1)](Yin_C_G0345_v336.md#norm) with numerator one, denominator \(a\) and twist one.
It gives \([\mathbb Q(\beta):K]=a\), so the degree \(ad\) polynomial \(P\) is irreducible.
Hence \(P\nmid Q\) suffices for coprimality.

Substituting (12) in (1) gives (2) with an absolute constant independent of \(a\) and \(Q\).
For a fixed ceiling on \(m(Q)\), absorb that ceiling into half the right side of (2) on a sufficiently late tail to obtain (3).
In (4) the difference \(u z^b\) has no common root with \(P\), since \(P(0)=1\).
Its primitive part is \(\pm z^b\), so \(s=\ell(C)=1\).
Equation (2) now gives (4) after absorbing \(13\log2\).

<a id="limits"></a>
## Scope of the obstruction

The conclusion for strict records is conditional on a sequence with positive measures tending to zero.
It controls the total measure of \(Q\), with every factor and the leading coefficient included.
A bound for one specified factor would also require control of the measure contributed by the remaining factors.
If \(P\) and \(Q\) have a common root, the nonvanishing needed for (9) can fail.
The estimate leaves open changes with sufficiently many occupied positions or sufficiently large primitive coefficient length.

## Assessment history

### Decision sparse-difference

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:16 |
| status | proved |
| reason | I accept (1) through (4) after R2349.
The adaptive choice of the cut controls the total loss with multiplicities, and the same combination of derivatives works on every root after averaging the phase parameters.
I checked the constants, the leading coefficient charge and the norm argument for all substitutions.
The comparison with C345 v900 retains its threshold on the number of circle roots.
I use the current boundary calculation checked directly in R2349 without inferring byte identity from R1490. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C941 v1](#statement) | Cost of a coprime change and uniform consequences on shrinking records. |
| argument | [Upper estimate](#derivatives) | The normalized derivatives and the three choices of pair. |
| argument | [Admissible cuts](#gaps) | Extreme terms for short span and counting the loss over the other roots. |
| argument | [Interpolation](#prefix) | Recovering an integral prefix from normalized derivatives. |
| argument | [Resultants](#norms) | Using a separate nonzero prefix on each rational conjugacy class. |
| argument | [One combination](#phases) | Averaging, the reversed resultant and the explicit numerical constants. |
| argument | [Strict records](#records) | The lower integral estimate and irreducibility for every substitution. |
| argument | [Scope](#limits) | The coprimality and complexity restrictions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The logarithmic measure including the leading coefficient. |
| dependency | [C345 v901](Yin_C_G0345_v901.md#boundary) | The first derivative estimate with the constant six. |
| dependency | [C345 v902](Yin_C_G0345_v902.md#derivatives) | The product of consecutive logarithmic derivative bounds. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The resultant convention for integer inputs. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen averaging for a single linear combination. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The strict minimum and power preservation. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#separation) | The growing negative integral on a shrinking strict record. |
| dependency | [C147 v270](Yin_C_G0147_v270.md#radicals) | Primitivity in the unit group and the radical degree. |
| dependency | [C345 v336](Yin_C_G0345_v336.md#norm) | The norm calculation for power substitutions. |
| support | [C345 v900](Yin_C_G0345_v900.md#gap) | A comparison under the earlier span, root count and threshold hypotheses. |
| support | [C917 v240](Yin_C_G0917_v240.md#statement) | The distinct Taylor position count. |
| review | [R2349](../audits/reviews/Yin_R_G2349_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sparse-difference)
