---
author: Yin
---

# Algebraic unit-circle completions and the cost of agreement at zero

<a id="origin"></a>
## From real spectra to algebraic coefficients

On 30 December 2026 UTC I investigated the [common averages of C993 v1](Yin_C_G0993_v1.md#statement) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate observed that the [comparison of two coprime polynomials](Yin_C_G0933_v192.md#pair) can be averaged after removing the common roots at every embedding.
The delegate proposed the exact coefficient estimate using the averaged logarithm and the finite places of the reduced resultant.
I give the proof with a Taylor error and extend it to common signed averages with exponentially small errors.
The latter estimate keeps the degree of the field at the chosen embedding and allows it to grow.

<a id="statement"></a>
## A lower estimate with arbitrary common roots

Consider a sequence of monic irreducible reciprocal integer polynomials \(P\) of degree \(d\) with \(P(0)=1\) and positive total logarithmic Mahler measure \(\mu=m(P)\to0\).
Suppose \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for a root \(\alpha\) of \(P\) and every \(n\ge1\).
This holds eventually for the [shrinking strict records of C933 v35, (9)](Yin_C_G0933_v35.md#records).
Use natural logarithms and probability arclength \(\nu\).
Write
\[
  G=d^{-1}\log D_{2d}(P)-2\mu,
\]
where \(D_{2d}(P)\) is the Gram determinant of the \(d\) coefficient columns of \(z^jP\), \(0\le j<d\), in length \(2d\).
By [C933 v186, (1)](Yin_C_G0933_v186.md#statement),
\[
                \mu^{-1/3}\ll G\ll \log(2d).                         \tag{1}
\]
In particular \(G\to\infty\) and \(d\to\infty\).

Take any algebraic polynomial \(Q\ne P\) of degree at most \(d\) with \(Q(0)=1\).
For a number field \(K\) of definition write \(D=[K:\mathbb Q]\) and take the uniform average over its \(D\) embeddings into \(\mathbb C\).
Use the [absolute logarithmic Mahler height of C904 v285, (1)](Yin_C_G0904_v285.md#statement),
\[
\begin{aligned}
 \mathfrak m(Q)&=\mathfrak m_\infty(Q)+\mathfrak m_f(Q),\\
 \mathfrak m_\infty(Q)&=\mathbb E_\sigma\,m(Q^\sigma),
         \qquad m(F)=\int\log|F|\,d\nu,\\
 \mathfrak m_f(Q)&=D^{-1}\sum_{\mathfrak p}
               \log\max_j |[z^j]Q|_{\mathfrak p},\qquad
 |u|_{\mathfrak p}=(\mathrm N\mathfrak p)^{-\operatorname{ord}_{\mathfrak p}(u)}
                                                \quad (u\ne0).
\end{aligned}
\]
Here \(\mathfrak p\) runs through the nonzero prime ideals of the ring of integers and \(|0|_{\mathfrak p}=0\).
Both costs are nonnegative by the constant term and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
We count complex conjugate embeddings separately and use the [integer valuation convention](../audits/literature/BGH21/Yin_U001.md#normalization).

Put \(r=d-\deg\gcd(P,Q)\), so \(1\le r\le d\), and for an integer \(1\le N\le r\) define
\[
       \mathcal E_N=\mathbb E_\sigma \sum_{1\le j<N}
                     j\left|[z^j]\log(P/Q^\sigma)\right|^2
\]
using logarithms vanishing at zero.
Uniformly for all these data on sufficiently late inputs one has
\[
 \boxed{\quad \frac Nd G\ll
    1+\mu+\mathfrak m_\infty(Q)+\frac Nr\mathfrak m_f(Q)
                    +\frac N{r^2}\mathcal E_N .\quad}                \tag{2}
\]
In particular the first degree \(j(Q)=\operatorname{ord}_0(P-Q)\) with unequal coefficients satisfies
\[
                  j(Q)\le r,\qquad
                  j(Q)\ll\frac dG(1+\mathfrak m(Q)).                 \tag{3}
\]
This estimate has no dependence on the degree of the coefficient field.
For a rational polynomial of degree \(d\) with all roots on the unit circle and least common positive coefficient denominator \(a\), it forces \(\log a\gg_\eta G\) when \(j(Q)\ge\eta d\) for fixed \(\eta>0\).
Indeed \(m(Q)=0\) by the unit constant and the finite cost is \(\log a\).

<a id="averages"></a>
## Positive weights, negative mass and the choice of embeddings

Fix \(0<\kappa<1/2\), let \(\kappa d\le k\le d\) be an integer and put \(l=\lfloor k/2\rfloor\).
Take any finite family of polynomials \(Q_i\in K_i[z]\) of degree \(d\) with constant one, over number fields of degrees \(D_i\).
At each embedding \(\sigma\) of each field take a real weight \(w_{i,\sigma}\), with total sum one.
Require every entry \(Q_i^\sigma\) of nonzero weight to be real and reciprocal with all roots on the unit circle.
The zero weights permit the use of just one embedding of each field.

Write \(F_{[2]}(z^2)=F(z)F(-z)\), which defines the polynomial of squared roots for monic reciprocal \(F\) of even degree and constant one.
Put \(E_j(F)=\max_{0\le a\le j}|[z^a]F|\).
The two errors and the negative mass have maximum
\[
 \mathcal B=\max\left\{
    E_k\left(\sum_{i,\sigma} w_{i,\sigma}Q_i^\sigma-P\right),
    E_l\left(\sum_{i,\sigma} w_{i,\sigma}(Q_i^\sigma)_{[2]}-P_{[2]}\right),
    \sum_{i,\sigma}(-w_{i,\sigma})_+
       \right\},
       \qquad y_+=\max(y,0).
\]
In each sum omit entries of zero weight.
If \(\mathcal B=0\), every index receiving positive weight satisfies
\[
                         \mathfrak m(Q_i)\gg_\kappa G .               \tag{4}
\]
For \(\mathcal B\le\exp(-cd)\) with fixed \(c>0\), put
\[
 W_i=\sum_\sigma (w_{i,\sigma})_+,\qquad
 B_i=\frac{D_i}{W_i}\max_\sigma(w_{i,\sigma})_+\quad(W_i>0).
\]
Thus \(1\le B_i\le D_i\), and \(B_i=1\) for equal positive weights on every embedding.
There exist \(\eta,\tau>0\) depending only on \(c,\kappa\) such that eventually
\[
 \boxed{\quad
     \sum_{\substack{i: W_i>0\\
             B_i\log(2B_i)(1+\mathfrak m(Q_i))\le\eta G}}
            W_i\le \exp(-\tau d) .\quad}                             \tag{5}
\]
In (5) one can replace \(B_i\) by \(D_i\) as a weaker necessary condition.
In particular, when \(B_i\) are uniformly bounded, all but exponentially little positive weight must be on indices of global height at least a constant times \(G\).
These conclusions require no compatibility of the number fields and no bounds on their absolute degrees.
The height in (4) and (5) includes all embeddings, regardless of the weights assigned to them.

<a id="resultant"></a>
## The finite cost after common division

Normalize \(U=\gcd(P,Q)\) by \(U(0)=1\) and put \(X=P/U,\ Y=Q/U\).
If \(P\) divided \(Q\), the degrees and constant terms would give equality.
Thus \(r=\deg X\ge1,\ \deg Y\le r\), and \(j(Q)=\operatorname{ord}_0(X-Y)\le r\).
At every embedding the polynomials \(X^\sigma,Y^\sigma\) are still coprime by a polynomial Bézout identity.
They have constant one and nonnegative measures.
So does \(U^\sigma\), giving
\[
               m(X^\sigma)\le\mu,\qquad m(Y^\sigma)\le m(Q^\sigma).
\]

Each root of \(P\) and its inverse are algebraic integers by the two unit endpoints.
Consequently \(X,U\) have algebraic integer coefficients and unit leading coefficients by their factorizations with constant one.
Write \(\|F\|_{\mathfrak p}\) for the maximum absolute value of a coefficient at a finite prime.
We have
\(\|X\|_{\mathfrak p}=\|U\|_{\mathfrak p}=1\)
and \(\|Y\|_{\mathfrak p}=\|Q\|_{\mathfrak p}\) by [multiplicativity of the Gauss norm](Yin_C_G0904_v285.md#statement).
Let \(R=\operatorname{Res}(X,Y)\in K^\times\).
In the determinant for the [resultant](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) each nonzero term has \(r\) coefficients of \(Y\) and \(\deg Y\) of \(X\).
Equivalently evaluate \(Y\) at the \(r\) roots of \(X\), all algebraic units, and include the unit leading factor.
Thus \(\log|R|_{\mathfrak p}\le r\log\|Q\|_{\mathfrak p}\), also for constant \(Y=1\).
The [product formula with this normalization](Yin_C_G0904_v279.md#statement) gives
\[
                \mathbb E_\sigma\log|\sigma R|
                                   \ge-r\mathfrak m_f(Q).             \tag{6}
\]

<a id="transfer"></a>
## Averaging the reduced numerator

For a polynomial \(F\) write \(L_F=\log|F|\) on the circle.
Use [C933 v192, (2)](Yin_C_G0933_v192.md#statement) with both weighted families empty, both auxiliary polynomials one and fixed degree and measure parameters one.
Thus
\[
  \mathcal I_d(L_P)\gg G,\qquad
  \mathcal I_b(f)=\inf_v\left(\|f-v\|_1+
          \frac4b\sum_{j\ge1}j|\widehat v(j)|^2\right),
       \qquad \widehat v(j)=\int\bar z^j v(z)\,d\nu(z),
\]
where \(v\) ranges over real \(L^2(\nu)\) functions with finite sum.
Taking \(2d\) in the denominator keeps at least half the lower bound.
This functional is convex in \(f\), since a convex combination of trials has at most the convex combination of the costs by convexity of both terms.
Use trials arbitrarily close to their infima to pass to the infimum.
Rescaling all trials bijectively by \(u>0\) gives \(\mathcal I_{ub}(uf)=u\mathcal I_b(f)\).

Take a finite Galois extension of \(\mathbb Q\) containing \(K\) and the roots of \(P\).
The uniform automorphism restricts to a uniform embedding of \(K\), by the equal orders of the fibers, and sends each specified root of \(P\) uniformly over all \(d\) roots by irreducibility.
These are the [finite splitting field facts](../audits/literature/Mil22/readme.md#finite-splitting-field) in characteristic zero.
Write \(X(z)=\prod_{\alpha:X(\alpha)=0}(1-z/\alpha)\).
With the same constant normalization for \(P\), this gives
\[
       \mathbb E_\sigma L_{X^\sigma}=(r/d)L_P,\qquad
       \mathbb E_\sigma\mathcal I_{2r}(L_{X^\sigma})
          \ge (r/d)\mathcal I_{2d}(L_P)\gg (r/d)G.                  \tag{7}
\]
The root contributions are integrable even for roots of modulus one.

Apply [C933 v192, (7)](Yin_C_G0933_v192.md#pair) and [its estimate (9)](Yin_C_G0933_v192.md#taylor) to \(X^\sigma,Y^\sigma\) with \(n=2r\) and both auxiliary polynomials one.
We have \(n\ge\deg X+\deg Y\).
Their quotient is \(P/Q^\sigma\), including when the common roots vary with the embedding.
The sum over distinct interior zeros and poles in (9) is at most \(m(X^\sigma)+m(Y^\sigma)\) by Jensen with constant one.
The weighted Taylor sum there is the summand \(\mathcal E_{N,\sigma}\) of \(\mathcal E_N\).
For \(S_\sigma\) the sum of the two displacement energies there we get
\[
\begin{aligned}
 \mathcal I_{2r}(L_{X^\sigma})&\le4S_\sigma,\\
 \tfrac12 S_\sigma+\frac{\log|\sigma R|}r
    &\le C_0\left(\mu+m(Q^\sigma)+\frac{\mathcal E_{N,\sigma}}{2r}
                  +\frac{2r}{N}(1+\mu+m(Q^\sigma))\right).
\end{aligned}
\]
Here \(C_0\) is absolute and the logarithm on the left keeps its sign.
Average and use (6) and (7).
Multiplication by \(N/r\le1\) proves (2).
For \(N=j(Q)\) every lower coefficient agrees at every embedding, since the coefficients of \(P\) are rational.
This gives \(\mathcal E_N=0\) and proves (3).

<a id="exact"></a>
## A common law with zero error

Suppose first \(\mathcal B=0\).
Let \(C\) be the random entry at a positive weight.
Write \(V=C-P\).
Then \(\mathbb E V=0\bmod z^{k+1}\) and
\[
           \mathbb E[V(z)V(-z)]=0\bmod z^{2l+1},
\]
by expanding the product, since \(2l\le k\) and \(C(z)C(-z)=C_{[2]}(z^2)\).
The constant of \(V\) vanishes.
If every coefficient below \(j\le l\) vanishes almost surely, the coefficient at \(2j\) in this expectation is \((-1)^j\mathbb E\bigl(([z^j]V)^2\bigr)\).
The coefficients are real, so induction gives \(C=P\bmod z^{l+1}\) for every occurrence of positive weight.
No such polynomial equals \(P\), since \(P\) has an exterior root.
An embedding sending \(Q_i\) to \(C\) fixes all rational coefficients, so \(j(Q_i)\ge l+1\ge\kappa d/2\).
Equation (3) proves (4).

<a id="weights"></a>
## Exponentially accurate averages

Let \(\mathcal B\le\exp(-cd)\).
Use the imaginary axis calculation of [C993 v1, (14)](Yin_C_G0993_v1.md#errors).
Choose \(0<a<1\) depending only on \(c,\kappa\), with
\[
             2\log(1+a)<c/2,\qquad
             \kappa\log(1/a)>c+2\log 2 .
\]
Take \(z=\mathrm i at\) for \(-1\le t\le1\).
Let \(R_1,R_2\) be the two differences in the definition of \(\mathcal B\).
Then
\[
 \max(|R_1(z)|,|R_2(z^2)|)
    \le \frac{\exp(-cd)}{1-a}+
                   (1+2\exp(-cd)+\exp(2\mu))\,2^d a^{k+1}.
\]
Indeed an entry \(C\) of nonzero weight and its square transform have coefficients bounded in modulus by the corresponding binomial coefficients because all roots lie on the circle.
For \(P,P_{[2]}\) include a factor at most \(\exp(2\mu)\) from products of roots.
The sum of absolute weights is at most \(1+2\exp(-cd)\), and \(2(l+1)\ge k+1\).

At the specified points \(C(-z)=\overline{C(z)}\), with the same identity for \(P\).
The weighted sum of \(|C(z)-P(z)|^2\) is
\(R_2(z^2)-2\operatorname{Re}(\overline{P(z)}R_1(z))\).
Replacing weights by their positive parts adds at most
\(\exp(-cd)(1+\exp(\mu))^2(1+a)^{2d}\).
Using \(|P(z)|\le \exp(\mu)(1+a)^d\), our choice of \(a\) gives
\[
   \sum_{i,\sigma}(w_{i,\sigma})_+
       \|Q_i^\sigma(\mathrm i a\,\cdot)-P(\mathrm i a\,\cdot)\|_{L^2(\omega)}^2
       \ll_{c,\kappa}\exp(-cd/2),\qquad
         d\omega(t)=\frac2\pi\sqrt{1-t^2}\,dt .                    \tag{8}
\]
As before, the zero weights need no condition.

For \(W_i>0\), \(Q_i\ne P\) by the unit-circle requirement at a positive weight.
Write \(j=j(Q_i)\), \(\Delta=[z^j](Q_i-P)\ne0\) and \(m_i=\mathfrak m(Q_i)\).
The product formula gives
\[
      D_i^{-1}\sum_\sigma\log^-|\sigma\Delta|
            \le m_i+\mu+\log 2+\log\binom dj ,                       \tag{9}
\]
where \(\log^-y=\max(0,-\log y)\).
Indeed at a finite place \(|\Delta|_{\mathfrak p}\le\|Q_i\|_{\mathfrak p}\) because \(P\) is integral and the maximum includes one.
At each complex embedding the two relevant coefficients are bounded by \(\binom dj\) times \(\exp(m(Q_i^\sigma))\) and \(\exp(\mu)\), respectively.
This follows by expanding the constant-normalized products and using the sum of depths of roots inside the disk.
The negative archimedean logarithms are bounded in total by the positive ones plus the finite cost.
For a fixed \(i\), the weights \((w_{i,\sigma})_+/W_i\) are each at most \(B_i/D_i\).
Thus the average of \(\log^-|\sigma\Delta|\) under these weights is at most \(B_i\) times the right side of (9).

Suppose \(B_i\log(2B_i)(1+m_i)\le\eta G\).
By (3),
\[
       j/d\le y_i=\frac{C_1\eta}{B_i\log(2B_i)}
\]
for an absolute \(C_1\).
Choose \(\eta\) small enough that \(y_i\le1/2\).
Use \(\log\binom dj\le j\log(ed/j)\) from \(j!\ge(j/e)^j\), with \(e\) the base of natural logarithms.
The function \(u\log(e/u)\) is increasing on \((0,1)\), so uniformly in \(B_i\ge1\)
\[
 \frac{B_i}d\log\binom dj\le B_i y_i\log(e/y_i)
                                    \ll \eta\log(2/\eta).
\]
Here \(\log(B_i\log(2B_i))/\log(2B_i)\) is bounded above.
Also \(B_i(1+m_i)\ll\eta G=o(d)\) by (1).
Decreasing \(\eta\) depending on \(c,\kappa\), we may ensure on a tail that the weighted average of \(\log^-|\sigma\Delta|\) is at most \(cd/64\) and
\[
              \log(d+1)+j\log(2/a)+\log\binom dj\le cd/32.
\]
At least half the positive weight on this index therefore has \(\log^-|\sigma\Delta|\le cd/32\).
For these embeddings apply [C993 v1, (12)](Yin_C_G0993_v1.md#coefficient) at order \(j\) to \(Q_i^\sigma(\mathrm i at)-P(\mathrm i at)\), as a polynomial in \(t\).
The norm in (8) before squaring is at least
\[
                   \frac{(a/2)^j|\sigma\Delta|}{(d+1)\binom dj}
                                    \ge\exp(-cd/16).
\]
Summing the squared lower bounds with these positive weights and using (8) gives the bound in (5), for instance with \(\tau=c/4\) on a sufficiently late tail.

The estimate permits high global heights or concentration on very few embeddings.
It neither excludes a common law on arbitrary real spectra nor supplies one on the algebraic spectra from the original coefficients.

## Assessment history

### Decision all-places-and-common-roots

| Field | Value |
| --- | --- |
| date | 2026-12-30T08:44 |
| status | proved |
| reason | I adopt (1) through (5) after R2835. I checked the signed logarithm of the reduced resultant, the scaling of the infimum under averaging the reduced numerator, and the factor measuring concentration on a subset of the embeddings. In the exact statement the lower bound is independent of the field degree. Exponential accuracy allows concentration on few embeddings or large global height. This does not construct the required law. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C993 v2](#statement) | A bound on agreement of an algebraic polynomial with the input after arbitrary common division, with a term for the mean Taylor error. |
| argument | [Common laws](#averages) | Separate claims for exact and exponentially accurate signed averages. |
| argument | [Finite places](#resultant) | Height of the reduced denominator and the product formula. |
| argument | [Archimedean places](#transfer) | Convexity, scaling and lower bound after averaging conjugate root lists. |
| argument | [Exact matching](#exact) | Variance at the first possible disagreement. |
| argument | [Approximate matching](#weights) | Embedding weights, arithmetic size of a differing coefficient and the norm on the imaginary axis. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and power degrees. |
| dependency | [C933 v186](Yin_C_G0933_v186.md#statement) | Growth of the normalized Gram determinant. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#statement) | Approximation functional and lower bound without corrections. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#pair) | Finite comparison after removing the changing list of common roots. |
| dependency | [C933 v192](Yin_C_G0933_v192.md#taylor) | Taylor energy and signed resultant in (9). |
| dependency | [C904 v285](Yin_C_G0904_v285.md#statement) | Absolute height and multiplicativity at finite places. |
| dependency | [C904 v279](Yin_C_G0904_v279.md#statement) | Product formula in the normalization of the height. |
| dependency | [C993 v1](Yin_C_G0993_v1.md#coefficient) | Coefficient estimate for a complex polynomial on the imaginary axis. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite valuations. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula for polynomials with unit constant coefficient. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant with the leading coefficient included. |
| dependency | [Mil22](../audits/literature/Mil22/readme.md#finite-splitting-field) | Finite Galois action on the embeddings. |
| support | [C993 v1](Yin_C_G0993_v1.md#statement) | Original common average over cyclotomic inputs. |
| support | [C993 v1](Yin_C_G0993_v1.md#errors) | Earlier bound on the signed variance. |
| support | [R2323](../audits/reviews/Yin_R_G2323_v1.md#finding) | Review of the two comparison inequalities. |
| support | [R2309](../audits/reviews/Yin_R_G2309_v1.md#finding) | Review of the determinant bound. |
| support | [R2831](../audits/reviews/Yin_R_G2831_v1.md#finding) | Review of the common weight obstruction. |
| review | [R2835](../audits/reviews/Yin_R_G2835_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-all-places-and-common-roots)
