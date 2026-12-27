---
author: Yin
---

# Comparing truncated valuations at an algebraic point and on a fibre of high residue degree

<a id="origin"></a>
## Local information from a coefficient estimate

I developed this comparison on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
For a return of fixed degree we need to compare contacts at the actual conjugates with contacts measured by the content of a polynomial.
The lower bound for heights at [one dependent coordinate](Yin_C_G0944_v8.md#statement) can be reversed using [two strips of monomials](Yin_C_G0345_v929.md#gap).
I apply the resulting equality to a rational rescaling that has negligible cost at infinity.
This recovers a sum over selected primes, even for the maximum contact with any of several moving algebraic centers.

<a id="statement"></a>
## Heights and contacts

Use natural logarithms, the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\) and the [absolute projective coefficient height](Yin_C_G0944_v8.md#statement) \(h_{\rm pr}\).
Normalize \(v_p(p)=1\) and put \(v_p(0)=+\infty\) in \(\overline{\mathbb Q}_p\).

Let \(L\to\infty\).
First let \(G(X,Z)\in\mathbb Q[X,Z]\) be irreducible of bounded partial degrees with \(r=\deg_ZG\ge1\).
Suppose \(G(x,z)=0\) for algebraic numbers with
\[
        [\mathbb Q(x):\mathbb Q]\to\infty,\qquad
                  h(x)=o(L),\qquad h(z)=O(L).
\]
Then
\[
                        h_{\rm pr}(G)=r h(z)+o(L).                      \tag{1}
\]
The polynomial and both coordinates can vary.

For the local assertion take \(F(X,Y)\in\mathbb Z[X,Y]\) primitive and absolutely irreducible of bounded partial degrees with \(n=\deg_YF\ge1\).
Let \(x,y\) be algebraic units satisfying
\[
 F(x,y)=0,\qquad [\mathbb Q(x):\mathbb Q]\to\infty,\qquad
               h(x)=o(L),\qquad h(y)=O(L).
\]
Put \(K=\mathbb Q(x,y)\) and \(d=[K:\mathbb Q]\).
Take a finite Galois extension \(E/\mathbb Q\) of bounded degree, allowed to vary.
Let \(W_1,\ldots,W_b\) be a nonempty list of Laurent polynomials in \(X,Y\) over \(E\), with bounded number of terms, bounded absolute exponents, bounded list size and coefficients of height \(O(L)\).
Assume the list is stable as a multiset under \(\operatorname{Gal}(E/\mathbb Q)\).
This permits, for example, the list \(Y-c\) for all roots \(c\) of a rational polynomial of bounded degree and projective height \(O(L)\).

Take any positive integer \(C\) with \(\log C=O(L)\).
For \(p\mid C\) fix an embedding of \(E\) into \(\overline{\mathbb Q}_p\) and put \(m_p=v_p(C)\).
Choose a unit \(a_p\in\overline{\mathbb Q}_p\) whose residue has degree over \(\mathbb F_p\) tending to infinity uniformly over the primes used.
Let \(Y_{p,1},\ldots,Y_{p,n}\) be the roots of \(F(a_p,Y)\), counted with multiplicity.
They are all defined and nonzero on the tail, as verified below.
For \(s,t\ne0\) in \(\overline{\mathbb Q}_p\) put
\[
       B_p(s,t)=\max_{1\le i\le b}\min\big(m_p,\max(0,v_p(W_i(s,t)))\big).
\]
Then
\[
 \boxed{
 \sum_{p\mid C}\log p\,
 \left|
   \frac1d\sum_{\sigma:K\hookrightarrow\overline{\mathbb Q}_p}
                      B_p(\sigma x,\sigma y)
   -\frac1n\sum_{j=1}^n B_p(a_p,Y_{p,j})
 \right|=o(L).}                                                         \tag{2}
\]
Neither \(a_p\) nor the choices of the embeddings need be compatible at distinct primes.
The same assertion holds with the minimum in place of the outer maximum.
In particular, writing \(F=\sum_{i=0}^n F_i(X)Y^i\), we have
\[
              \log\operatorname{cont}(F_0)+
              \log\operatorname{cont}(F_n)=o(L),                       \tag{3}
\]
where content is the positive integer gcd of the coefficients.

<a id="strips"></a>
## The reverse height estimate

By [C944 v8, (2)](Yin_C_G0944_v8.md#statement), \(h_{\rm pr}(G)\le r h(z)+o(L)\).
Normalize \(G\) to be integral primitive, so \(H=h_{\rm pr}(G)\) is the logarithm of its maximum coefficient modulus.
It suffices to treat a subsequence with \(t=\deg_XG\) and \(r\) fixed.
If \(z=0\) on a subsequence, \(G(X,0)=0\) identically there eventually by the degree of \(x\), hence \(G\) is proportional to \(Z\), giving equality.
We work with \(z\ne0\).

Fix integers \(B\ge2r\) and \(A>t\) large enough for
\[
        k=(A-t)(B-r),\qquad m=A(B-2r),\qquad
                  k-m=Ar-t(B-r)>0 .
\]
Seek a multiple of \(G\) in the box \(0\le i<A,\ 0\le j<B\) with all \(Z\)-levels \(r,\ldots,B-r-1\) vanishing.
A multiplier supported on \(0\le i<A-t,\ 0\le j<B-r\) has \(k\) coefficients, and these are \(m\) integer linear conditions with entries of size at most \(\exp H\).
There is a nonzero integer solution of maximum coefficient modulus at most
\[
                  \exp\left(\frac{mH}{k-m}+O_{A,B}(1)\right).
\]
Indeed use all vectors of entries in \(\{0,\ldots,N\}\).
There are at most \((1+2kN\exp H)^m\) images.
Take \(N\) the ceiling of a sufficiently large constant depending on \(A,B\) times \(\exp(mH/(k-m))\), so this is strictly less than \((N+1)^k\), and subtract two vectors with the same image.

Thus there is a nonzero integral multiple \(U+Z^{B-r}V\) with \(\deg_Z U,\deg_Z V<r\), base degrees below \(A\) and total sum of absolute coefficients at most \(\exp(kH/(k-m)+O_{A,B}(1))\).
Neither strip vanishes at \((x,z)\) for sufficiently late inputs.
Indeed vanishing of one implies that of both, and the [elimination argument in C944 v8](Yin_C_G0944_v8.md#kernel) would make each a multiple of \(G\).
Its required degree bound holds since \(A,B\) are fixed before taking the limit.

At places with \(|z|_\nu>1\) use \(V(x,z)=-z^{-(B-r)}U(x,z)\).
At other places use \(V\) itself.
The product formula applied to this nonzero value, with the coefficient sum only at infinity, gives
\[
   (B-2r+1)h(z)\le (A-1)h(x)+\frac{k}{k-m}H+O_{A,B}(1).
\]
For fixed \(B\), \(k/(k-m)\to(B-r)/r\) as \(A\to\infty\).
First take the upper limit of \((r h(z)-H)/L\) along the sequence at fixed \(A,B\), using \(H=O(L)\) and \(h(x)=o(L)\).
Then let \(A\) and finally \(B\) tend to infinity.
The multiplier of \(H\) on dividing the last display by \((B-2r+1)/r\) tends successively to \((B-r)/(B-2r+1)\) and one.
This proves (1).

<a id="residue"></a>
## Evaluating the generic roots at one prime

For every nonzero \(D(X)\in\mathbb Q[X]\) of bounded degree,
\[
                     v_p(D(a_p))=\min_i v_p([X^i]D)
\]
on the tail, by dividing by a coefficient of minimal valuation and reducing.
Indeed the residue of \(a_p\) cannot be a root of a nonzero polynomial over \(\mathbb F_p\) of smaller degree.
Such choices exist by lifting an element of any sufficiently large residue degree, for instance by taking a root of a monic lift of a residue-irreducible polynomial.
Apply the formula to \(F_n,F_0\).
The latter is nonzero since \(Y\) cannot divide the irreducible equation through \(y\ne0\).

For a nonzero \(D(X,Z)\in\mathbb Q[X,Z]\) of bounded degrees write \(v_p(D)\) for the least coefficient valuation.
The least valuation of the coefficients in \(Z\) of \(D(a_p,Z)\) is exactly \(v_p(D)\), and its degree in \(Z\) is unchanged.
Over \(\overline{\mathbb Q}_p\) the least coefficient valuation adds on products, by normalizing each factor by a coefficient of smallest valuation and multiplying nonzero reductions.
If \(D(a_p,Z)\) has leading coefficient \(\lambda_0\) and roots \(z_j\) with multiplicity, we therefore have
\[
                  -v_p(D)=-v_p(\lambda_0)+
                                       \sum_j(-v_p(z_j))_+.             \tag{4}
\]
Here \(t_+=\max(0,t)\), also with the usual conventions at infinity.

<a id="orbit"></a>
## One expression and all its coefficient conjugates

Consider any single Laurent polynomial \(W\) over \(E\) of the stated complexity, including a possible zero expression.
Write \(e=[E:\mathbb Q]\).
For a rational scalar \(\lambda>0\) of height \(O(L)\), consider the average
\[
           H_\lambda=\frac1e\sum_{\tau\in\operatorname{Gal}(E/\mathbb Q)}
                                     h(\lambda W^\tau(x,y)).
\]
Write \(W=W_0/(X^iY^j)\) with \(i,j\ge0\) bounded and \(W_0\) a polynomial of bounded degrees.
In \(\mathbb Q(X)[Z]\) consider the monic product
\[
 D(X,Z)=\prod_{\tau}\prod_{F(X,y')=0}
                            \big(Z-W^\tau(X,y')\big),
\]
of \(Z\)-degree \(ne\).
This is a power of one monic irreducible polynomial over \(\mathbb Q(X)\).
Indeed \(F\) remains irreducible over \(E(X)\) by absolute irreducibility and Gauss's lemma.
The field \(E(X)[Y]/(F)\) has degree \(ne\) over \(\mathbb Q(X)\), and its embeddings enumerate precisely the pairs \((\tau,y')\).
The images of a single element under these embeddings repeat its distinct conjugates equally often.

Let \(G(X,Z)\) be the primitive polynomial in \(\mathbb Z[X,Z]\) obtained by clearing denominators of the monic irreducible polynomial and removing both the common factor in \(X\) and the integer content.
Write \(r=\deg_ZG\) and \(G_r=[Z^r]G\).
Then \(D=(G/G_r)^{ne/r}\).
All partial degrees of \(G\) are bounded.
In fact, for each \(\tau\) take the Sylvester determinant in \(Y\) for \(F\) and \(Z X^iY^j-W_0^\tau\).
It is nonzero and of bounded partial degrees in \(X,Z\).
Over a splitting field it equals the product of the second polynomial at all roots of \(F\), times the leading coefficient of \(F\) to the degree in \(Y\) of the second polynomial, up to sign.
This formula follows by reducing multiplication by the second polynomial modulo the monic normalization of \(F\).
The determinant on the quotient is the product of the values by evaluation at the distinct roots, and elimination of the leading columns for \(F\) gives the indicated power of its leading coefficient.
The product of the determinants over \(\tau\) is a polynomial over \(\mathbb Q\) equal to \(D\) times a nonzero factor in \(\mathbb Q(X)\).
After removing common factors in \(X\), this product is proportional to \(G^{ne/r}\), proving the degree bound.

At \(x\) on the tail all nonzero rational polynomial factors in \(X\) used in this calculation are nonzero, since their degrees are bounded.
In particular the identity for \(D\) specializes there, and \(G(x,W^\tau(x,y))=0\) for every \(\tau\).
The same identity holds at \(X=a_p\) for \(p\mid C\) by [the residue degree condition](#residue).
Thus the \(ne\) values \(W^\tau(a_p,Y_{p,j})\) form exactly \(ne/r\) copies of the multiset of roots of \(G(a_p,Z)\).

The values at the actual point have height \(O(L)\), by the hypotheses on their coefficients, the fixed numbers of monomials and the local triangle inequalities.
Apply (1) at each such value scaled by \(\lambda\), to the irreducible polynomial
\[
                          G_\lambda(X,Z)=\lambda^r G(X,Z/\lambda).
\]
Its partial degrees are bounded and \(G_\lambda\) has unchanged leading coefficient in \(Z\).
This proves
\[
                        H_\lambda=\frac{h_{\rm pr}(G_\lambda)}r+o(L).
                                                                          \tag{5}
\]
In particular \(h_{\rm pr}(G)=O(L)\).
All the errors hold along every sequence with the indicated bounds, so also for a worst choice in a finite family satisfying the bounds uniformly.

<a id="scaling"></a>
## Detecting any subset of the primes

Take \(P\) to be the product of \(p^{m_p}\) over any subset of the primes dividing \(C\).
Choose an auxiliary prime \(\ell\) not dividing \(C\) or one fixed nonzero integer coefficient of \(G_r\), at which the coefficients of \(W\) are integral in every embedding.
We may require \(\log\ell=o(L)\).
Indeed the selected integer coefficient has log modulus at most \(h_{\rm pr}(G)=O(L)\) by primitivity.
Each coefficient of \(W\) has bounded degree and height \(O(L)\), so the leading coefficient of its primitive minimum has log modulus \(O(L)\) by the [height formula](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Excluding their prime divisors suffices for integrality.
The logarithm of the product of the excluded primes is \(O(L)\).
By [the prime interval estimate in C219 v9](Yin_C_G0219_v9.md#selection), a prime is available between \(L^2\) and a fixed multiple of \(L^2\) eventually.

Let \(Q\) be the least nonnegative power of \(\ell\) with \(Q\ge P\), meaning \(Q=\ell^j\) for the least integer \(j\ge0\) with this property.
Put \(\lambda=Q/P\).
Then \(h(\lambda)=O(L)\) and \(0\le\log\lambda\le\log\ell=o(L)\).
Define
\[
        b_p(t)=\min(m_p,\max(0,v_p(t))),\qquad b_p(0)=m_p .
\]
At \(p\mid P\) the change of local log height from \(t\) to \(\lambda t\), in units of \(\log p\), is
\[
            (-v_p(\lambda t))_+-(-v_p(t))_+=m_p-b_p(t).                 \tag{6}
\]
This holds also for \(t=0\).
The auxiliary prime contributes no change to the actual heights since the coordinates are units and the Laurent coefficients there are integral.
The archimedean change is at most \(\log\lambda\) in absolute value.

The average over \(\tau\) separates the two sets of embeddings even when \(E\) and \(K\) intersect.
Indeed for each embedding of \(EK\) above \(p\), composition of its restriction on \(E\) with \(\tau\) enumerates all the embeddings of \(E\) once.
Each embedding of \(K\) has equally many extensions to \(EK\).
It follows that
\[
 H_\lambda-H_1=
   \sum_{p\mid P}(\log p)
   \left(m_p-\frac1{de}\sum_{\sigma,\tau}
                      b_p(W^\tau(\sigma x,\sigma y))\right)+o(L).
                                                                          \tag{7}
\]
The coefficient height difference on the right of (5) at \(\lambda\) and one is computed with unnormalized rational coefficients, as permitted by the product formula.
At the auxiliary prime the unchanged leading coefficient \(G_r\) has a unit coefficient and all other coefficients remain integral.
At infinity, after division by \(r\), the absolute change is at most \(\log\lambda\).
At \(p\mid P\), apply (4) to both polynomials.
Their leading coefficients are equal and their roots are related by multiplication by \(\lambda\).
Thus the same difference in (5) is
\[
 H_\lambda-H_1=
   \sum_{p\mid P}(\log p)
   \left(m_p-\frac1{ne}\sum_{j,\tau}
                      b_p(W^\tau(a_p,Y_{p,j}))\right)+o(L).              \tag{8}
\]
Here we used the root multiplicities in [the orbit calculation](#orbit).
Comparing (7) and (8) first on the primes where the first average of \(b_p\) exceeds the second and then on the other primes proves (2) for the average over the coefficient conjugates of one expression.
These prime selections depend only on the unscaled values, so they can be made before choosing \(Q\).

<a id="several"></a>
## Maximum contact without counting a cluster twice

For a fixed nonempty sublist with index set \(I\) take
\[
             W=\sum_{i\in I}c_i W_i,
          \qquad c_i\ \text{independent uniform in }\{1,\ldots,A\},
          \qquad A=\lceil L\rceil .
\]
This choice has bounded complexity and coefficient heights \(O(L)\) uniformly over all outcomes.
At any one of the tested points and any coefficient embedding, write \(z_i\) for the corresponding values of \(W_i\).
Then
\[
  0\le \mathbb E b_p\left(\sum_{i\in I}c_i z_i\right)
                    -\min_{i\in I} b_p(z_i)
          \le \frac1{p-1}+\frac{m_p}{A}.                              \tag{9}
\]
For the lower bound in (9) use the ultrametric inequality.
If all \(z_i\) are zero the difference vanishes.
Otherwise let \(v\) be the least of their valuations and fix all coefficients except one at an index attaining \(v\).
For \(s>0\), two possible values of this last coefficient making the sum have valuation at least \(v+s\) differ by a multiple of \(p^{\lceil s\rceil}\).
The conditional probability is at most \(p^{-\lceil s\rceil}+1/A\).
The change in the clipped valuation is at most the increase over \(v\) capped at \(m_p\), even if \(v<0\).
Integrating the tail through \(m_p\) gives (9).

We have
\[
            \sum_{p\mid C}\log p\left(\frac1{p-1}+\frac{m_p}A\right)
                              =o(L).
\]
Indeed the second part is at most \((\log C)/A\).
For any fixed cutoff the first sum over smaller primes is bounded, and the sum over larger primes is bounded by \(\log C\) divided by the cutoff, up to an absolute constant.
We may let the fixed cutoff grow after taking the upper limit divided by \(L\).
Consequently averaging the one-expression comparison and using (9) gives (2) for the mean over \(\tau\) of each sublist minimum.
This includes the minimum over the full list, for which the coefficient action just permutes the entries.

For the maximum use
\[
 \max_i u_i=\sum_{\varnothing\ne I\subseteq\{1,\ldots,b\}}
                           (-1)^{|I|-1}\min_{i\in I}u_i
                   \qquad(0\le u_i\le m_p).
\]
This is inclusion and exclusion on the upper level sets integrated over the threshold.
The sum contains boundedly many terms.
Average it over the coefficient action, which fixes the maximum, and apply the triangle inequality after subtracting the two averages inside (2).
This proves (2) in full.

<a id="ends"></a>
## The contents at both ends

By (1) at \(G=F\), \(h_{\rm pr}(F)=O(L)\).
Since \(F\) is primitive we may take
\[
                C=\operatorname{cont}(F_0)\operatorname{cont}(F_n)
\]
in (2).
At each tested prime the minimum valuation among the coefficients of \(F(a_p,Y)\) is zero.
By (4) and its use on the reversed polynomial,
\[
 \sum_j (-v_p(Y_{p,j}))_+=v_p(\operatorname{cont}(F_n)),\qquad
 \sum_j (v_p(Y_{p,j}))_+=v_p(\operatorname{cont}(F_0)).
\]
Each summand is at most \(m_p\).
For the list \(Y,Y^{-1}\), \(B_p(a_p,Y_{p,j})=|v_p(Y_{p,j})|\), while at every actual embedding \(B_p(\sigma x,\sigma y)=0\) by the unit property.
Equation (2) proves (3) since \(n\) is bounded.

<a id="limits"></a>
## Scope and a degree test

For \(F(X,Y)=Y-1+A(X-1)\) with integers \(A\to\infty\), \(x=y=1\) and \(L=\log A\), the coordinate heights vanish and \(h_{\rm pr}(F)=\log(A+1)\).
This is an absolutely irreducible equation of fixed degrees, but \(x\) has bounded degree.
Taking \(C=A\) and \(W=Y-1\) gives identical clipped values for the actual and tested points at those primes.
Instead take \(C=A+1\).
Then \(W(a_p,Y_{p,1})=-A(a_p-1)\) is a unit at every \(p\mid C\) while \(W(1,1)=0\).
The left side of (2) is \(\log(A+1)\).
Also \(\operatorname{cont}(F_0)=1\) here, so (3) alone would not ensure the full comparison.

The use of bounded degrees permits taking the box limits after the input limit and averaging over the complete coefficient orbit.
The argument supplies no error uniform over unbounded list sizes or degrees.

## Assessment history

### Decision contact-over-a-large-residue-field

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:45 |
| status | proved |
| reason | I accept (1) through (3) after R2380. I checked the reverse height estimate, the specialized root multiplicities and the two averages that separate the coefficient embeddings from the point embeddings even for intersecting fields. The prime selection precedes the auxiliary scaling and the estimate for a random linear combination gives both extrema after averaging. The conclusion compares the averaged clipped contacts at each prime and allows a discrepancy between the individual roots. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C944 v9](#statement) | The two-sided height comparison and the sum of absolute differences for clipped valuations of a bounded list, including endpoint contents. |
| argument | [Reverse estimate](#strips) | The two strips obtained by counting integral coefficients. |
| argument | [Local parameter](#residue) | The coefficient norm after evaluation at high residue degree. |
| argument | [Conjugate list](#orbit) | The equation of one expression over all coefficient conjugates. |
| argument | [Selected primes](#scaling) | Transfer of the average by changing one rational scale. |
| argument | [Extrema](#several) | The cancellation estimate and inclusion and exclusion over sublists. |
| argument | [Endpoint contents](#ends) | The charges for generic roots of nonzero valuation. |
| argument | [Degree condition](#limits) | The failure at a fixed base point. |
| dependency | [C944 v8](Yin_C_G0944_v8.md#statement) | The height lower bound for a dependent coordinate. |
| dependency | [C944 v8](Yin_C_G0944_v8.md#kernel) | The degree bound excluding additional equations. |
| dependency | [C345 v929](Yin_C_G0345_v929.md#gap) | The method of the two end strips. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height and the integer denominator bound. |
| dependency | [C219 v9](Yin_C_G0219_v9.md#selection) | A small prime outside a set of bounded logarithmic weight. |
| support | [R2374](../audits/reviews/Yin_R_G2374_v1.md#finding) | Review of the coefficient height input. |
| review | [R2380](../audits/reviews/Yin_R_G2380_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-contact-over-a-large-residue-field)
