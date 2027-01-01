---
author: Yin
---

# Nonreal roots after adding a polynomial to the trace of a strict record

<a id="origin"></a>
## Comparing two polynomials with the same leading terms

I developed this argument on 1 January 2027 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [critical level test](../strategies/Yin_S_G0083.md#inverse) concerns repeated roots.
The [interval comparison for real traces](Yin_C_G0917_v140.md#statement) uses small extrema of both signs when the original trace has all its roots real and simple.
I allow an arbitrary signature at the original polynomial.
The question is how few roots off the real line the new polynomial can have.
The degree of the change and its number of distinct roots will play different roles.

<a id="statement"></a>
## A uniform estimate for the quotient and its arithmetic consequences

Use natural logarithms and the [probability convention](../audits/literature/Den09/Yin_U001.md#mahler-measure) for the total logarithmic Mahler measure.
For \(x=z+z^{-1}\), \(Q^\sharp(z)=z^{\deg Q}Q(x)\) and probability arclength \(\nu\), use the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [centered Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
         m(P)=\int\log|P|\,d\nu=\log|a|+\sum_j\log^+|\alpha_j|,
      \qquad P=a\prod_j(z-\alpha_j)\ne0,\quad\log^+v=\log\max(1,v).
\]
Use \(\omega\) for the law of \(2\cos t\) under \(dt/(2\pi)\), so its density on \((-2,2)\) is \(1/(\pi\sqrt{4-x^2})\).
Poles and zeros of nonzero polynomials on the integration interval have measure zero.

Take \(Q\) monic integral of degree \(N\ge2\), \(P=Q^\sharp\), \(\mu=m(P)\le 1/4096\), and \(l\) the maximum root multiplicity in \(P\).
Take any nonzero real polynomial \(B\) of degree \(b<N\) and put \(F=Q+B\).
Let \(\mathcal E\) list the nonreal roots of \(F\) and all the roots of \(B\), keeping repetitions even at common roots.
For its distinct entries \(u\) write \(m_u\) for their multiplicities in this list, and put
\[
          K=1+\#\{u:m_u>0\},\qquad W=\sum_u\sqrt{m_u}.
\]
There are absolute \(c,C>0\) such that, if
\[
                 K\le c\sqrt{N/(l\log(2N))},\qquad N-b\ge 100K,
                                                                    \tag{1}
\]
then
\[
 \boxed{\quad \int\log^+|B/Q|\,d\omega
         \le C\left(1+K\log(2N)
                      \min\left\{1,\sqrt{W/\sqrt N}\right\}\right).\quad}  \tag{2}
\]
In fact the integrand is \(\log^-|1-F/B|\), where \(\log^-v=\max(0,-\log v)\).
The bound is independent of the coefficients of \(B\), including its scale.

Here are two consequences with \(B\in\mathbb Z[X]\).
Write \(h\) for the number of nonreal roots of \(F\) with multiplicity.
For any fixed \(A>0\) there is a uniform positive lower bound for \(m(P)\) if
\[
    0<m(P),\qquad l\le N^{2/3},\qquad
                  b+h\le A\,\frac{N^{1/6}}{\log^{2/3}(2N)}            \tag{3}
\]
and \(P\) has at least one root off the unit circle at which \(B^\sharp\) does not vanish.
The bound may depend on \(A\).
No initial upper bound on the positive measure is needed for this assertion.

On any sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) \(P=Q^\sharp\), put \(d=2N\) and
\[
           G=\frac1d\log\det(V^*V)-2\mu,\qquad
          V=(P,zP,\ldots,z^{d-1}P)
\]
with coefficient columns of length \(2d\).
Simultaneously for all \(0\ne B\in\mathbb Z[X]\) with \(b<N\),
\[
 \boxed{\qquad
      b+h+1\gg N^{1/6}\left(\frac{G}{\log(2N)}\right)^{2/3}
                \gg\frac{N^{1/6}}{\mu^{2/9}\log^{2/3}(2N)}.
       \qquad}                                                      \tag{4}
\]
In particular these bounds for \(1+h\) hold at every nonzero integer constant shift, regardless of the initial number of real roots of \(Q\).
There is also a version for the number \(K-1\) of distinct exceptional points as stated [below](#integrality).

<a id="moments"></a>
## A real quadratic form from the unmarked traces

Let \(L=16K\).
Let \(q_i\) be the \(N\) roots of \(Q\).
For each trace use the larger logarithmic modulus \(\rho_i\ge0\) of its two lifts, whose product is one.
Mark the indices with \(\rho_i>1/L\).
Since \(\sum_i\rho_i=\mu\), there are at most \(\mu L\) marked indices.
The list is stable under complex conjugation.

We first prove, for every real polynomial \(J\) of degree at most \(L\) vanishing on the marked traces and the nonreal zeros of \(F\), and for \(q(x)=1,4-x^2,9-x^2\),
\[
 \left|
   \sum_{\substack{F(y)=0\\y\in\mathbb R}} q(y)J(y)^2
                  - N\int q J^2\,d\omega
 \right|\le \frac{N}{8}\int J^2\,d\omega.                           \tag{5}
\]
All root sums here include multiplicities.
Indeed, power sums for \(F\) and \(Q\) are identical through degree \(N-b-1\).
Their reversed polynomials with constant term one agree modulo \(z^{N-b}\), so their logarithmic derivatives multiplied by \(z\) agree to the same order and the degrees give the constant sums.
Since \(2L+2<N-b\), the sum in (5) equals the sum of \(q(q_i)J(q_i)^2\) over unmarked indices.

Use \(C_j(2\cos t)=2\cos(jt)\), obtained from \(C_0=2,C_1=X,C_{j+1}=XC_j-C_{j-1}\).
Write \(p_j=\sum_\beta(\beta/\max(1,|\beta|)^2)^j\) over the roots \(\beta\) of \(P\), which are exactly its reciprocal roots as a list.
By the [squarefree layer computation in C1019 v5, (6)](Yin_C_G1019_v5.md#coefficients),
\[
                           \sum_{j=1}^{2N}|p_j|^2/j
                                    \ll l N\log(2N).
\]
For \(1\le j\le 2L+2\) one has
\[
          \left|\sum_{i\ {\rm unmarked}} C_j(q_i)-p_j\right|
                                 \ll\mu L.
\]
The deleted folded powers cost at most \(2\mu L\).
For the rest the difference for one exterior lift is at most \(2j\rho_i e^{j/L}\), which sums to \(O(\mu L)\).
The constant sum differs by at most \(\mu L\).

In the expansion of \(qJ^2\) in \(1,C_1,\ldots,C_{2L+2}\), every coefficient has modulus at most \(9\int J^2\,d\omega\) by integrating against the corresponding complex exponential.
Also \(\sum_{j\le 2L+2}|p_j|\ll L\sqrt{l N\log(2N)}\) by Cauchy–Schwarz.
These bounds give (5) after choosing the absolute constant \(c\) in (1) small enough to make
\(O(L\sqrt{lN\log(2N)}+\mu L^2)\le N/8\).

<a id="real"></a>
## Real roots and the polynomial that removes the exceptional poles

In the real polynomial space of degree at most \(L\), with norm in \(L^2(\omega)\), the vanishing conditions in (5) have codimension at most \(K+\mu L\).
Indeed the required nodes are conjugation invariant, and one nonreal pair gives at most two real conditions.
The orthonormal basis \(1,C_j/\sqrt2\), \(1\le j\le L\), has sum of squared values at most \(1+2L\) on the segment.
Its sum of integrals of the squares against \((4-x^2)d\omega\) is \(2(L+1)-1\), by the cosine identities.
Both sums are unchanged under an orthogonal basis change.
Complete an orthonormal basis of the vanishing subspace to the full space.
Discarding the extra basis members decreases the second sum by at most \(4(K+\mu L)\).
Apply (5) with \(4-x^2\) to each remaining member and sum.
The total of the real root sums is at least \(NL\) by the choice of \(L,\mu\).
Every real root outside the segment contributes a nonpositive quantity, and each inside contributes at most \(4(1+2L)\).
Consequently at least \(c_1 N\) real roots of \(F\) lie in \([-2,2]\) for some absolute \(c_1>0\).

Now form a real polynomial \(T\) having once each distinct entry of \(\mathcal E\) and each distinct marked trace as roots, without duplicating overlaps.
For each such root \(u\) use the factor \((X-u)/\max(1,|u|)\).
An empty product gives \(T=1\).
Put \(m=\deg T\le K+\mu L\).
On \([-2,2]\), \(|T|\le 3^m\) and \(\int T^2\,d\omega\ge 4^{-2m}\).
Indeed for \(|u|\le4\) the log mean of \(|x-u|\) is the measure of the monic lift and is nonnegative, and for \(|u|>4\) the normalized factor has modulus at least \(1/2\).
Use \(\log v\le v-1\) for \(v=T^2/\int T^2\,d\omega\) off the finite zeros and integrate to obtain the bound.
Use (5) with \(9-x^2\) to get
\[
          \sum_{\substack{F(y)=0\\y\in[-3,3]}} T(y)^2
                              \ge c_2 N 4^{-2m}                    \tag{6}
\]
with an absolute \(c_2>0\).
Here \(9-x^2\ge5\) on the original segment, is at most nine everywhere on the real axis and is nonpositive outside \([-3,3]\).

<a id="sublevel"></a>
## A small value bound even near exceptional roots

On intervals of the real line avoiding the real roots of \(F B\), write
\[
             v=\log|F/B|,\qquad D_0=T^2 v'.
\]
Every logarithmic derivative has simple poles with residues given by multiplicities.
By the choice of \(T\), polynomial division leaves
\[
        D_0(x)=D_1(x)+\sum_{\substack{F(y)=0\\y\in\mathbb R}}
                                      \frac{T(y)^2}{x-y}
\]
for a polynomial \(D_1\) of degree at most \(2m-1\), possibly zero.
This includes common roots, at which \(T(y)=0\).
For \(p=2m+1\) we therefore have on \([-2,2]\) off the poles and excluded points
\[
           -D_0^{(p)}(x)=p!\sum_{\substack{F(y)=0\\ y\in\mathbb R}}
                                 \frac{T(y)^2}{(x-y)^{p+1}}
                             \ge p! N C_0^{-p}                      \tag{7}
\]
for an absolute \(C_0>1\), by restricting to (6), where \(|x-y|\le5\).

For \(0<\epsilon\le1/2\) consider the set
\[
               E_\epsilon=\{x\in[-2,2]: |1-F(x)/B(x)|<\epsilon\},
\]
omitting real zeros of \(F B\).
On it \(|v|\le2\epsilon\).
Its components outside endpoints number \(O(N)\), since the boundaries lie among the endpoints and the zeros of \(F B\) and \(F-(1\pm\epsilon)B\).
Inside any component the function \(D_0\) has at most \(p\) distinct zeros by (7) and repeated Rolle.
Take an interval of length \(u\) in the component on which \(D_0\) has constant sign.
Since \(v'\) then has constant sign off the finite zeros of \(T\), and is continuous there as well, we get
\[
                         \int |D_0|\,dx\le 4\cdot 9^m\epsilon
\]
on the interval.
For a lower bound use step \(a=u/(p+1)\) and the \(p\)-th forward difference of \(D_0\) starting on the first subinterval of length \(a\).
It is the integral of the \(p\)-th derivative over \(p\) successive steps, by iterating the fundamental theorem of calculus.
Its modulus is at least \(p! N (a/C_0)^p\) since the derivative has fixed sign.
Integrating the starting point over this first subinterval gives at most \(2^p\int |D_0|\,dx\) by the binomial expansion of the difference.
One can first take closed subintervals inside the open component and pass to the supremum of possible lengths.
Thus \(u\le C_3 (p+1)\epsilon^{1/(p+1)}\), where we have even dropped the factors \(p!,N\) in the lower bound.
Splitting each component at its at most \(p\) internal zeros gives
\[
           |E_\epsilon|\ll N (p+1)^2\epsilon^{1/(p+1)},\qquad
           \omega(E_\epsilon)\ll N^2\epsilon^{1/(C_4 K)},             \tag{8}
\]
for absolute constants, with \(|\cdot|\) denoting ordinary length.
We used \(p+1\ll K\), \(K\le\sqrt N\) and \(\omega(E)\ll\sqrt{|E|}\) for any measurable subset of the segment.
For the latter estimate integrate the density within distance \(|E|\) of the endpoints and bound the density by \(O(|E|^{-1/2})\) elsewhere, with the null case given by absolute continuity.

<a id="curvature"></a>
## The part where the real roots control curvature

Let \(a_0=c_1/16\) with \(c_1\) from the real root count.
Outside the real zeros of \(F B\) put
\[
          L(x)=\sum_{\substack{F(y)=0\\y\in\mathbb R}} |x-y|^{-2},
              \qquad D_2(x)=\sum_{u}\frac{m_u}{|x-u|^2}.
\]
Thus \(L(x)\ge a_0N\) on the segment and \(v''(x)\le-L(x)+D_2(x)\).
The latter estimate uses the real parts of inverse squares for the nonreal conjugate pairs and allows every term from \(B\) at its absolute value.
Define
\[
                           E=\{D_2>a_0N/2\}.
\]
Use the rational formula for \(D_2\) on the whole segment, assigning \(+\infty\) at its real poles.
Then
\[
            |E|\ll W/\sqrt N,\qquad
            \omega(E)\ll\min\{1,\sqrt{W/\sqrt N}\}.                  \tag{9}
\]
Indeed integrate the sum of \(\min(1,2m_u/(a_0N|x-u|^2))\), which is at least one on \(E\).
For each summand the integral on the real line is \(O(\sqrt{m_u/N})\) by using \(|x-\Re u|\) in the denominator and splitting at that scale.
The equation \(D_2=a_0N/2\) has \(O(K)\) roots by multiplying through by the quadratic denominators, since the rational function tends to zero at infinity.
This includes the case of an empty exceptional list.

On the complement of \(E\) we have \(v''\le-L(x)/2\).
Divide the segment first at real zeros of \(F\).
On each resulting interval of length \(\ell\) the distance to at least one real root of \(F\) is at most \(\ell\), since there is a real root in the segment.
This remains true on the two end intervals.
Thus off \(E\) on that interval
\[
             v''\le -c_3\max(N,\ell^{-2})
\]
for an absolute \(c_3>0\).
Deleting \(E\) splits the intervals into pieces with at most \(O(K)\) additional pieces in total.
All real roots of \(B\) are deleted.
On a piece where \(v''\le-\lambda<0\), the length of the part with \(|v|\le2\epsilon\) is \(O(\sqrt{\epsilon/\lambda})\).
Indeed the set with \(|v'|\le\sqrt{\lambda\epsilon}\) has length at most \(2\sqrt{\epsilon/\lambda}\), and on each remaining monotone part use the lower bound for \(|v'|\).
For one piece per original interval use the bound \(O(\ell\sqrt\epsilon)\), and for all additional pieces use \(O(\sqrt{\epsilon/N})\).
It follows from (1) that
\[
               |E_\epsilon\setminus E|\ll\sqrt\epsilon,
                     \qquad \omega(E_\epsilon\setminus E)\ll\epsilon^{1/4}.
                                                                    \tag{10}
\]

Now integrate the distribution of \(\log^-|1-F/B|\) using
\(\int_0^\infty\omega(E_{\exp(-t)})\,dt\), interpreting the same sublevel definition for the bounded initial interval.
This is nonnegative integration as in [Tao11, Theorem 1.7.15](../audits/literature/Tao11/Yin_U001.md#fubini).
Outside \(E\), (10) gives an absolute bound after integrating from \(\log 2\).
Inside \(E\) use (9) through \(t=4 C_4 K\log(2N)\) and (8) thereafter, increasing \(C_4\) if necessary.
The latter tail is \(O(K/N^2)\).
This proves (2).

<a id="integrality"></a>
## A polynomial change at every embedding of the input

Take \(B\) integral and use the [pair height](Yin_C_G0904_v309.md#statement) of \(B^\sharp,P\).
The finite coefficient maximum is one at each prime since \(P\) is monic integral.
The archimedean contribution is
\[
                  H=\mu+\int\log^+|B/Q|\,d\omega .
\]
Under (3), \(K\le 1+b+h,\ W\le b+h\), so both bounds (1) hold for large \(N\).
Indeed \(N^{1/6}/\log^{2/3}(2N)=o(\sqrt{N/(l\log(2N))})\) for the stated range of \(l\).
Under the small measure assumption, (2) gives \(H=O_A(1)\).
A surviving root off the unit circle is a nontorsion pole of \(B^\sharp/P\).
All pole orders are rationally invariant.
Take in [C904 v309, (7)](Yin_C_G0904_v309.md#orders) the product of the primitive polynomials of all nonempty classes of positive orders, once each.
It has positive degree, divides \(P\), and has measure \(\gg (1+H)^3 e^{-36H}\).
This gives the positive gap in (3) by additivity and nonnegativity on integer polynomials.
The complementary range \(\mu>1/4096\) already has an absolute gap.
Bounded \(N\) gives a positive minimum by the [coefficient bound at fixed degree](Yin_C_G0933_v35.md#records).

For (4) the [strict record reduction](Yin_C_G0933_v35.md#records) and the [trace conversion](Yin_C_G1019_v1.md#records) give \(l=1\) and no cancellation at any root of \(P\), since \(\deg B^\sharp=2b<2N\) and \(P\) is irreducible.
By [C904 v333 for a short numerator](Yin_C_G0904_v333.md#statement), with its numerator \(B^\sharp\), span at most \(d\) and full surviving set, and by [C933 v226, (3)](Yin_C_G0933_v226.md#records),
\[
             \int\log^+|B/Q|\,d\omega\gg G\gg\mu^{-1/3}.
\]
We also have \(G\ll\log(2N)\).
Indeed the \(2d\) by \(d\) coefficient shifts in \(V\) have complementary minors equal in modulus to the corresponding minors of the \(d\) by \(2d\) matrix of powers of the roots divided by their Vandermonde determinant.
We verify this bound below.
Thus when (1) fails, \(b+h+1\ge K\) and either \(K\gg\sqrt{N/\log(2N)}\) or \(N\le b+100K\), both more than sufficient for (4).

When (1) holds, (2) implies the more detailed bound
\[
               K\min\{1,\sqrt{W/\sqrt N}\}
                           \gg \frac{G}{\log(2N)},                  \tag{11}
\]
since \(G\to\infty\).
Inserting \(W\le b+h\) yields (4).
Also \(W\le\sqrt{K(b+h)}\) by Cauchy–Schwarz.
These estimates refer to the polynomial after the change, apart from the roots counted for \(B\) itself.
They give no reason for the existence of an admissible shift with few nonreal roots.

<a id="gram"></a>
## The short determinant from above

Write \(A\) for the matrix of powers 0 through \(2d-1\) in rows indexed by the roots of \(P\), and \(A_0\) for the first \(d\) columns.
By the [power determinant identity](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) with multiplicities one,
\(|\det A_0|^2=|\operatorname{disc}P|\ge1\).
The last \(d\) rows of \(V\) form a triangular block \(V_1\) with diagonal entries one.
Write \(A_0^{-1}A=(I,C)\).
Since \(AV=0\), we have \(V=\binom{-C}{I}V_1\), where the binomial denotes vertical stacking.
For any selection of \(d\) rows in \(\binom{-C}{I}\), expansion on the identity rows gives up to sign the same minor of \(C\) as expansion on the identity columns of the complementary selection in \((I,C)\).
This verifies the complementary minor assertion.
Also
\[
        \det(V^*V)=\det(I+C^* C)=\det(I+C C^*)
                    =\frac{\det(A A^*)}{|\det A_0|^2} .
\]
The two middle determinants agree because the squared singular values of \(C\) are the same in both products.
The squared volume of the rows of \(A\) is at most the product of their squared norms by successive orthogonal projections.
The norm at \(\beta\) is at most \(\sqrt{2d}\max(1,|\beta|)^{2d-1}\).
This gives \(G\le\log(2d)+2\mu\) as needed.

## Assessment history

### Decision nonreal-shifts

| Field | Value |
| --- | --- |
| date | 2027-01-01T03:00 |
| status | proved |
| reason | I accept (1) through (11) after R3140 and R3141. The marked traces are excluded from the moment calculation before taking the real quadratic form. Removing the exceptional logarithmic poles leaves a high derivative of fixed sign, so even the part lost to angular concentration is controlled. This covers nonconstant changes with unbounded coefficients and preserves the distinct point restriction. The earlier real constant level estimate may be stronger for that special case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1019 v7](#statement) | A quantitative integral estimate, the uniform gap with a surviving exterior root and the nonreal count for every nonzero integral change of degree below the trace degree. |
| argument | [Real quadratic form](#moments) | Use of the same low moments on the two lists after marking exterior lifts. |
| argument | [Removing poles](#real) | Real root mass and the auxiliary polynomial retaining the mass in a bounded interval. |
| argument | [Small values](#sublevel) | A bound uniform in coefficients even near exceptional roots. |
| argument | [Curvature](#curvature) | The complement of the exceptional set and loss under the arcsine measure. |
| argument | [Arithmetic consequences](#integrality) | The finite contribution, the surviving root condition and the two forms of the nonreal count. |
| argument | [Upper bound](#gram) | Complementary determinants and the dependence on the degree. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure convention. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The logarithmic integral for a trace lift. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula including the boundary. |
| dependency | [C1019 v5](Yin_C_G1019_v5.md#coefficients) | The layer estimate with the maximum multiplicity retained. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#fubini) | Nonnegative integration for the distribution bound. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#statement) | Joint height at the given integral pair. |
| dependency | [C904 v309](Yin_C_G0904_v309.md#orders) | A lower bound for the full classes of nontorsion poles. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The record reduction and fixed degree finiteness. |
| dependency | [C1019 v1](Yin_C_G1019_v1.md#records) | The trace conversion. |
| dependency | [C904 v333](Yin_C_G0904_v333.md#statement) | The height for the short numerator without cancellation. |
| dependency | [C933 v226](Yin_C_G0933_v226.md#records) | The short determinant lower bound. |
| dependency | [Mat96](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | The simple power determinant and discriminant. |
| support | [C917 v140](Yin_C_G0917_v140.md#statement) | The previous small extrema test on real traces. |
| support | [C345 v955](Yin_C_G0345_v955.md#statement) | The earlier comparison with the number of real level intersections for a constant shift. |
| review | [R3140](../audits/reviews/Yin_R_G3140_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3141](../audits/reviews/Yin_R_G3141_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-nonreal-shifts)
