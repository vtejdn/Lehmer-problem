---
author: Yin
---

# Rigidity of algebraically integral moments at a small spectral expansion

<a id="origin"></a>
## One probability measure at every embedding

I developed this argument on 1 January 2027 UTC for Sheng Yin in [S104](../strategies/Yin_S_G0104.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
[C917 v221](Yin_C_G0917_v221.md#operator) gives a gap from one vector with rational integer moments.
Taking a field trace in [C1039 v1](Yin_C_G1039_v1.md#field) incurs a cost depending on the degree.
The [one-deletion example](Yin_C_G1039_v1.md#deletions) indicates why the conclusion must change with algebraically integral moments.
A delegate testing two deletions used the integral Chebyshev polynomials on full matrices to control entries.
I use only moments at one coordinate and their variances.
I examine the Fourier coefficients on moving intervals at the first small increase caused by the exterior spectrum.
No bound on the number of atoms, the smallest weight or the field degree is used.

<a id="statement"></a>
## A uniform alternative for positive measures

There exists an absolute \(\delta>0\) with the following property.
Let \(K\) be a number field and let \(c_0=1,c_1,c_2,\ldots\in\mathcal O_K\).
At each embedding \(\sigma:K\to\mathbb C\), suppose there is a positive probability measure \(\mu_\sigma\) on \([-2,2+\delta]\) with
\[
                        \int x^j\,d\mu_\sigma(x)=\sigma c_j
                                      \qquad(j\ge0).                 \tag{1}
\]
If at least one of these measures has positive mass on \((2,2+\delta]\), then
\[
                \boxed{\quad c_2=c_1^2,\qquad
                   \mu_\sigma=\delta_{\sigma c_1}
                          \quad\text{for every }\sigma .\quad}        \tag{2}
\]
Here the subscript denotes a point mass.
In the symmetric interval \([-2-\delta',2+\delta']\), for some absolute \(\delta'>0\), positive mass outside \([-2,2]\) at any embedding forces the law of \(x^2\) to be a point mass at every embedding.

In particular, let \(A\) be a square algebraic matrix Hermitian at every embedding of its entry field.
Set \(R(A)=\max_\sigma\|\sigma A\|_{\rm op}\).
Assume the moments \((A^j)_{ii}\) are algebraic integers for \(j\ge0\) at **one** coordinate \(i\).
If \(R(A)\le2+\delta'\) and at some embedding that coordinate has nonzero projection onto an eigenspace with \(|\lambda|>2\), then
\[
                           A^2e_i=(A^2)_{ii} e_i .                  \tag{3}
\]
If the graph with edges at nonzero off-diagonal entries is connected, has at least two vertices, and the moment hypothesis holds at every coordinate, then for some absolute \(\delta_0>0\),
\[
 \boxed{\quad
  2<R(A)\le2+\delta_0
    \ \Longrightarrow\
    A^2=rI,\qquad a_{ii}=0\ \text{for every }i,\qquad
    \chi_A(X)=(X^2-r)^{n/2}.
 \quad}                                                             \tag{4}
\]
Here \(n\) is the order of the matrix, necessarily even, \(r\) is a totally positive algebraic integer and \(\chi_A(X)=\det(XI-A)\).
The hypothesis on all coordinates holds if \(\chi_A\) and all characteristic polynomials after a single principal deletion have algebraic integer coefficients.
It makes no requirement on the individual off-diagonal entries or their squared moduli.

For connected \(n\ge3\) the alternative in (4) is excluded if even one eigenvalue is simple, or if any one nonzero entry has algebraically integral squared modulus.
It is also excluded for the one-deletion class if one pair of adjacent vertices can be deleted together leaving an integral characteristic polynomial.
For the [complete norm polynomial of C1039 v1](Yin_C_G1039_v1.md#statement), when \(\chi_A\) is integral and the alternative is excluded, we obtain the same measure dichotomy with the absolute constant \(\delta_0\).
Here and below integral means algebraically integral unless rational integrality is specified.

<a id="short"></a>
## A finite set of values for the first moments

If the one-sided assertion fails, take a sequence of counterexamples to (2) with support in \([-2,2+\varepsilon]\), \(\varepsilon\to0^+\).
All varying data have an implicit sequence index.
The nonzero variance \(c_2-c_1^2\) is strictly positive at every embedding by (1).
In particular a measure seeing expansion is not a point mass.
Put \(g=\operatorname{arcosh}(1+\varepsilon/2)\).
Use the integer polynomials
\[
        Q_0=2,\qquad Q_1=X,\qquad Q_{k+1}=XQ_k-Q_{k-1},
        \qquad Q_k(z+z^{-1})=z^k+z^{-k}
\]
as in [C917 v221](Yin_C_G0917_v221.md#spectral).
Denote the corresponding integrals by \(\sigma b_k=\int Q_k(x)\,d\mu_\sigma(x)\).
The \(b_k\) are algebraic integers by (1).
For \(k\ge1\) every image has \(|Q_k(x)|\le2\cosh(kg)\) on its support.
The polynomials \(Q_k\) and \(Q_k^2\) have strictly positive variance at the embedding seeing expansion.
Indeed \(Q_k>2\) is strictly increasing above two, with \(|Q_k|\le2\) on \([-2,2]\), and the same separation holds for the square with threshold four.

We claim that along the tail of the sequence there is one finite set \(\mathcal E\) of totally real algebraic integers containing all \(b_k\) for \(1\le k\le g^{-1/2}\), with \(2,-2\notin\mathcal E\).
Consider any such indices, allowing them to vary.
Write \(x=b_k^2\), let \(y\) be the variance of \(Q_k\) as an element of \(K\) and put \(h=4-x-y\).
All three are algebraic integers, with
\[
          \sigma y>0,\quad \sigma h\ge-\eta,\qquad
                      \eta=4\cosh^2(\sqrt g)-4=o(1).
\]
If \(h=0\), the variance of \(Q_k^2\) is an algebraic integer which is positive at the expanding embedding and is bounded above at every embedding by
\((4+\eta)4-16=4\eta\), using \(\int Q_k^2=4\).
This is impossible by the nonzero integer norm.
Similarly \(b_k=\pm2\) would give \(0<\sigma y\le\eta\) everywhere.

If the degrees of the \(b_k\) are unbounded, take a subsequence with degree tending to infinity.
Apply [C1039 v1, (4)](Yin_C_G1039_v1.md#means) to \(x-2\), whose degree also tends to infinity and whose conjugates lie in \([-2,2+\eta]\).
For the average over embeddings we have
\[
          \mathbb E\sigma x=2+o(1),\qquad
          \mathbb E(\sigma x-2)^2=2+o(1).
\]
Each of \(\mathbb E\sigma y,\mathbb E|\sigma h|\) is at least one by the norm and the arithmetic-geometric mean inequality.
Their sum is at most \(4-\mathbb E\sigma x+2\eta=2+o(1)\).
As in [the row estimate there](Yin_C_G1039_v1.md#rows), for \(0<u\le5\) use
\((u-1)^2\le50(u-1-\log u)\) and the nonnegative averages of \(\log|\sigma y|,\log|\sigma h|\).
Both \(\sigma y\) and \(|\sigma h|\) converge to one in mean square.
Since \(0\le|\sigma h|-\sigma h\le2\eta\), this forces \(\sigma x\) to converge to two in mean square, a contradiction.
The degree bound and bounded conjugate moduli give finiteness by bounding the integer coefficients of the minimal polynomials.
This proves the claim without any common field hypothesis on the counterexamples.

<a id="limit"></a>
## The limiting measures on the circle

Pass by a diagonal subsequence to fixed eventual values \(b_k^*\in\mathcal E\) for each \(k\ge1\).
Let \(F\) be the number field generated by \(\mathcal E\).
At each stage extend the embedding index to the compositum \(KF\), giving an embedding the same measure as its restriction to \(K\).
Every embedding of \(F\) occurs, and all images of every element are still counted with equal multiplicity by [the extension argument in C1039 v1](Yin_C_G1039_v1.md#norm).
Write \(\tau=\sigma|_F\).

Map \(x=2\cos\theta\in[-2,2]\) to the two conjugate points \(e^{\pm i\theta}\) with equal weights, and map \(x>2\) to one on the circle.
Call the resulting probability measure \(\nu_\sigma\).
For a circle measure \(\nu\) write \(\widehat\nu(k)=\int z^k\,d\nu(z)\).
Then
\[
   \sigma b_k=2\widehat\nu_\sigma(k)+
                2\int_{x>2}(\cosh(ku(x))-1)\,d\mu_\sigma(x),
        \qquad u(x)=\operatorname{arcosh}(x/2)\le g \quad(x>2).     \tag{5}
\]
For each fixed \(k\ge1\) the last term tends to zero uniformly.
The moments of \(\nu_\sigma\) therefore converge to those of a symmetric probability measure \(\nu_\tau^*\) with
\[
                       2\widehat\nu_\tau^*(k)=\tau b_k^*
                                           \quad(k\ge1).             \tag{6}
\]
Here symmetric means invariant under complex conjugation.
Convergence against each continuous function is uniform among the embeddings with given \(\tau\).

For detail, from any sequence of the circle probabilities one can extract a weakly convergent subsequence.
Lift them to arguments in \([0,2\pi]\), and use the nondecreasing quantile functions on \((0,1)\) given by the least argument at which the cumulative mass reaches the parameter.
Pushing uniform measure forward by the quantile gives the original law since the preimage of \([0,t]\) has length the cumulative mass through \(t\).
Extract convergence on rational parameters by diagonal selection.
Monotonicity then gives convergence at each continuity point of the limiting monotone function defined by left suprema, hence off a countable set, since disjoint jump intervals of positive length are countable.
Bounded convergence of continuous test functions gives the asserted subsequence.
Any two limits with the same moments at all integer indices agree on continuous functions.
Indeed convolution with the trigonometric polynomials
\[
                \frac1N\left|\sum_{j=0}^{N-1}z^j\right|^2
\]
using uniform probability arclength approximates each continuous function uniformly.
These nonnegative kernels have integral one and tend uniformly to zero off any fixed neighborhood of one by the geometric sum, so this follows from uniform continuity.
Negative moments are conjugates of the positive ones.
Uniqueness of the integrals on continuous functions gives the claimed uniformity, since any contrary subsequence of embeddings of the same type would have a further convergent subsequence with the prescribed moments.
It also determines the measures, for instance by approximating indicators of closed arcs from above with continuous functions.

<a id="atoms"></a>
## The atomic mass is zero or one half

For each of the finitely many \(\tau\), decompose \(\nu_\tau^*=P_\tau+C_\tau\) into its point masses and its atomless remainder.
We give the mean square observation needed twice below.
For any positive finite circle measure \(\omega\), any interval \(I\) of \(M\) consecutive integers and any \(h>0\),
\[
 \frac1M\sum_{n\in I}|\widehat\omega(n)|^2
       \le \iint\min\left(1,\frac2{M|z-w|}\right)\,d\omega(z)d\omega(w)
       \le \|\omega\|\sup_z\omega(\{|w-z|\le h\})
                       +\frac{2\|\omega\|^2}{Mh},                    \tag{7}
\]
using value one on the diagonal and total mass \(\|\omega\|\).
Expand the square and sum the geometric progression for \(z/w\).
For an atomless measure the supremum tends to zero with \(h\), since a convergent subsequence of centers of shrinking balls of mass bounded below would give an atom at the limit.
Hence the left side tends to zero uniformly in the initial index.

There exist \(n_j\to\infty\) such that at every atom \(z\) of any \(P_\tau\) one has \(z^{n_j}\to1\), and \(\widehat C_\tau(n_j+k)\to0\) for every fixed \(k\ge0\) and every \(\tau\).
Indeed the atoms are countable.
For any finite list of them and any tolerance, the good positive return times have positive lower density.
Cover the sequence of nonnegative powers of the tuple by finitely many balls of the given radius centered at powers from the sequence, using compactness with half that radius first.
Subtracting the center exponent from any sufficiently large index gives a good return within bounded distance behind the index.
For finitely many \(k,\tau\), the indices where a designated continuous-part moment exceeds the tolerance in absolute value have density zero by (7).
Take successively larger finite lists and tolerances tending to zero.

For every fixed \(k\ge0\), (6) now gives
\[
                    \tau b_{n_j+k}^*\longrightarrow
                                      2\widehat P_\tau(k).
\]
In the atomic sum the passage to the limit follows by discarding a tail of arbitrarily small mass.
Since the left sides come from the same finite set \(\mathcal E\), there is an algebraic integer \(a_k\in\mathcal E\) with all images \(\tau a_k=2\widehat P_\tau(k)\).
Every conjugate of \(a_0\) lies in \([0,2]\).
If \(a_0\ne1\), the nonzero integer norm of \(a_0-1\) forces all conjugates of that difference to have modulus one.
Thus \(a_0\) is zero or two in this case, and two is excluded from \(\mathcal E\).
Consequently
\[
            P_\tau(\mathbb T)=w\in\{0,1/2\}
                       \quad\text{with the same }w\text{ for all }\tau. \tag{8}
\]
In the case \(w=1/2\), the atomic moments \(2\widehat P_\tau(n_j)\) tend to one for every \(\tau\), again by the returns.
They are images of the \(a_{n_j}\) in a finite set and hence equal one for some common positive \(l=n_j\).
Equality in the real-part bound implies \(z^l=1\) at every atom of every \(P_\tau\).
In the case \(w=0\) take \(l=1\).

<a id="windows"></a>
## The contribution near one and the remaining Fourier coefficients

Push the varying measures \(\nu_\sigma\) forward by \(z\mapsto z^l\) and call the results \(\omega_\sigma\).
Their limits for given \(\tau\) are \(w\delta_1+C'_\tau\), with \(C'_\tau\) atomless since every fiber is finite.
Choose symmetric arcs around one shrinking sufficiently slowly that the restrictions \(\kappa_\sigma\) of \(\omega_\sigma\) to these arcs have mass \(w+o(1)\) uniformly over all embeddings.
Indeed each fixed sufficiently small closed arc centered at one has boundary null for each limiting measure, so its mass converges uniformly by continuous upper and lower approximations.
Take successively smaller arcs after the corresponding uniform errors have become arbitrarily small.
The complementary measures \(\lambda_\sigma=\omega_\sigma-\kappa_\sigma\) converge to \(C'_\tau\) against continuous functions uniformly for each \(\tau\).

For every choice of interval lengths tending to infinity, (7) now gives
\[
                  \sup_{\sigma,I}
                 \frac1{|I|}\sum_{n\in I}|\widehat\lambda_\sigma(n)|^2
                          \longrightarrow0                           \tag{9}
\]
where the intervals have the chosen lengths.
For otherwise the small-ball term would give a subsequence of measures with shrinking balls of mass bounded below.
More explicitly, take \(h=|I|^{-1/2}\) in (7).
Pass to one \(\tau\) and converging centers.
Testing with continuous functions equal to one near their limit and supported on arbitrarily small neighborhoods gives an atom of \(C'_\tau\), which is impossible.

Write for real \(t\ge0\) and integral \(n\ge0\)
\[
 \begin{aligned}
     F_\sigma(t)&=2\int_{x>2}(\cosh(ltu(x))-1)\,d\mu_\sigma(x),\\
     A_\sigma(n)&=2\widehat\kappa_\sigma(n),\qquad
     f_\sigma(n)=A_\sigma(n)+F_\sigma(n),\\
     \sigma b_{ln}&=f_\sigma(n)+2\widehat\lambda_\sigma(n) .
 \end{aligned}                                                       \tag{10}
\]
All values in (10) are real by symmetry.
Uniformly in \(\sigma,n\), we have \(|A_\sigma(n)|\le2w+o(1)\) and \(|A_\sigma(n+1)-A_\sigma(n)|=o(1)\) by the shrinking arcs.
By positivity and \(u\le g\),
\[
  F_\sigma(0)=0,\qquad
  0\le F_\sigma'(t)\le lg(F_\sigma(t)+2),\qquad
                      F_\sigma(2t)\ge4F_\sigma(t).                  \tag{11}
\]
The last inequality uses \(\cosh(2y)-1=2(\cosh y-1)(\cosh y+1)\).

<a id="crossing"></a>
## The first increase by one tenth

Let \(N\) be the first integer at which \(\max_\sigma F_\sigma(N)\ge1/10\).
It exists because some \(\mu_\sigma\) has positive mass at \(u\) bounded away from zero at each stage, with the bound allowed to depend on that stage.
As \(lg\to0\), \(N\to\infty\), and (11) gives
\[
            \max_\sigma F_\sigma(N)=1/10+o(1),\qquad
            -1-o(1)\le f_\sigma(n)\le 11/10+o(1)
                                    \quad(0\le n\le N).
\]
Indeed \(F_\sigma(t)+2\) can grow by a factor at most \(e^{lg}\) in one step and each \(F_\sigma\) is nondecreasing.
The maximum one-step change of \(f_\sigma\) through \(N\) tends to zero.
Choose \(M\to\infty\), \(M\le N\), so slowly that on every interval of \(M\) consecutive indices in \([0,N]\), the oscillation of every \(f_\sigma\) tends uniformly to zero.

We show
\[
              \sup_{\sigma,\,0\le n\le N}
                      |f_\sigma(n)-2w|\longrightarrow0 .             \tag{12}
\]
To prove this fix any \(\sigma_0,n\) and an interval as above containing \(n\), including at either endpoint.
By (9) there is an index \(k\) in this interval for which
\[
              |\widehat\lambda_{\sigma_0}(k)|^2+
                        \mathbb E_\sigma|\widehat\lambda_\sigma(k)|^2=o(1).
\]
The bound is uniform in the chosen embedding and index, by averaging the left side over the interval before the choice.
The polynomial \(D(X)=X(X^2-1)\) satisfies
\[
                 \sup_{-1\le x\le11/10}|D(x)|<1/2
\]
by checking the endpoints and the critical points \(\pm1/\sqrt3\).
Every \(\sigma b_{lk}\) is bounded by three in absolute value for large stages by (5).
Thus the bounded derivative of \(D\) there, (10) and the mean square estimate give
\[
               \mathbb E_\sigma |D(\sigma b_{lk})|
                                 \le1/2+o(1)<1 .
\]
Since \(D(b_{lk})\) is an algebraic integer, the nonzero integer norm would give mean modulus at least one.
Hence \(b_{lk}\in\{0,1,-1\}\).
At the particular \(\sigma_0\), (10) and the oscillation bound show that \(f_{\sigma_0}(n)\) has distance \(o(1)\) from this same three-element set.
This holds uniformly.
Since \(f_\sigma(0)=2w+o(1)\) and the one-step changes tend uniformly to zero, the nearest element cannot change anywhere through \(N\).
This proves (12).

Take a maximizing embedding at \(N\) and suppress its index.
If \(w=0\), then \(A(N)=o(1)\) so \(f(N)=1/10+o(1)\), contrary to (12).
If \(w=1/2\), let \(k=\lfloor N/2\rfloor\).
By (11) and the bound on one-step changes, \(F(2k)=1/10+o(1)\), \(F(k)\le1/40+o(1)\).
Equation (12) then gives
\[
                    A(2k)=9/10+o(1),\qquad A(k)\ge39/40-o(1).
\]
Yet the double angle identity and the nonnegative variance of \(\Re z^k\) for the normalized measure on the arc give
\[
               A(2k)\ge\frac{2 A(k)^2}{A(0)}-A(0)
                     \ge 2(39/40)^2-1-o(1)
                     =\frac{721}{800}-o(1),
\]
since \(A(0)=1+o(1)\).
This contradicts \(9/10=720/800\).
The one-sided assertion (2) follows.

<a id="coordinate"></a>
## A visible coordinate

Take \(\delta'>0\) small enough that \((2+\delta')^2-2\le2+\delta\).
Pushing (1) on the symmetric interval forward by \(x\mapsto x^2-2\) preserves the moment condition by the integer polynomial substitution and maps the exterior into \((2,2+\delta]\).
Apply (2) to this image to obtain concentration of \(x^2\).

For a coordinate as in (3), take its spectral probability measure at every embedding, giving each eigenvalue the squared length of the orthogonal projection of \(e_i\) onto its eigenspace.
Use the [Hermitian spectral facts in C1039 v1](Yin_C_G1039_v1.md#norm), based on [Bin22](../audits/literature/Bin22/Yin_U001.md#bin22-u001).
Its moments are precisely \(\sigma((A^j)_{ii})\).
Concentration of \(x^2\) is equivalent by the spectral decomposition to (3).

If the full and single-deletion characteristic polynomials are integral, the diagonal moments are integral since
\[
       ((XI-A)^{-1})_{ii}
             =\frac{\chi_{A\setminus i}(X)}{\chi_A(X)}
             =\sum_{j\ge0}(A^j)_{ii}X^{-j-1} .
\]
Use the diagonal cofactor for the first equality and the geometric series for the second.
Formal division uses only ring operations since the denominator is monic.
This is the same [cofactor calculation](Yin_C_G1039_v1.md#deletions) with general entries.

Now suppose the graph is connected, with at least two vertices, and all diagonal moments are integral.
At an expanding embedding take an eigenvector at an eigenvalue of maximal absolute value there.
Choose a coordinate \(i\) where it is nonzero.
By (3), \(A^2e_i=r e_i\), with \(r=(A^2)_{ii}\) having image greater than four at that embedding.
As \(A\) commutes with \(A^2\), \(Ae_i\) belongs to its \(r\)-eigenspace.
Each neighbor \(j\) therefore has nonzero projection onto this eigenspace at the same embedding.
One of the two eigenvalues of \(A\) with square \(\sigma r\) must be visible there at \(j\).
Applying (3) at \(j\) and taking the nonzero projection gives \(A^2e_j=r e_j\).
Equality at one embedding implies the same algebraic equality.
Propagation on the connected graph gives \(A^2=rI\).
All embeddings have \(\sigma r>0\) since it is a nonzero squared row norm.

<a id="split"></a>
## When a squared row norm can split into integral terms

For sufficiently small absolute \(\delta_0\le\delta'\), in the situation just reached with \(2<R(A)\le2+\delta_0\), the number \(r\) cannot be written as a sum of two totally positive algebraic integers in the entry field.
Indeed otherwise take such examples with \(R(A)\to2\) from above.
The degrees of \(r\) tend to infinity by bounded conjugates, integrality, finiteness at bounded degree and \(\max_\sigma\sigma r=R(A)^2>4\).
The [moment estimate](Yin_C_G1039_v1.md#means) for \(r-2\) gives
\[
               \mathbb E\sigma r=2+o(1),\qquad
               \mathbb E(\sigma r-2)^2=2+o(1).
\]
Both summands in a splitting have means at least one and conjugates bounded by five.
As in [the variance argument](#short), each would converge to one in mean square, a contradiction.

In particular \(a_{ii}\) must vanish.
Otherwise its square is integral by the first moment, and the sum of the other squared moduli in its row is \(r-a_{ii}^2\), integral and strictly positive everywhere by connectedness.
Thus \(\operatorname{tr}A=0\), and the two eigenvalues \(\pm\sqrt r\) have equal multiplicity by \(A^2=rI\).
This proves (4).
For \(n\ge3\) neither is simple.
At least one endpoint of every edge then has another neighbor.
An integral squared edge modulus would split \(r\) at that endpoint and is impossible.

For clarity, in the single-deletion class a further integral deletion of two adjacent vertices \(i,j\) does give such an integral squared modulus.
Write \(d_2(B)\) for the coefficient of order two from the top of \(\chi_B\), zero in size below two.
It is the sum of all principal minors of order two by determinant expansion.
Thus
\[
   d_2(A)-d_2(A\setminus i)-d_2(A\setminus j)
                 +d_2(A\setminus\{i,j\})=a_{ii}a_{jj}-a_{ij}a_{ji}.
\]
The diagonals are integral, giving the conclusion for the edge.
No general complementary-minor identity is needed.

<a id="limits"></a>
## The measure and the exceptional case

When \(\chi_A\) is integral, use the [complete coefficient norm argument](Yin_C_G1039_v1.md#norm) with this hypothesis supplying integrality directly.
For any number field containing the coefficients of \(\chi_A\) the norm polynomial is monic reciprocal in \(\mathbb Z[z]\).
Every embedding of the coefficient field extends to the compositum with the entries, and all spectra in that calculation are real.
For the [natural logarithmic measure with probability arclength](Yin_C_G1039_v1.md#statement), summing the one-variable formula over the conjugates and multiplicities gives zero when \(R(A)\le2\).
When (4) is excluded and \(R(A)>2\), at least one contribution is at least \(\operatorname{arcosh}(1+\delta_0/2)\).
There is no degree normalization.

The family in [C1039 v1](Yin_C_G1039_v1.md#deletions) has exactly the structure in (4), with a single trace \(t=r-2\) and a repeated power substitution.
Its possible expansion near two is conditional on the corresponding trace problem.
For large connected matrices the statement leaves this exception when no further integrality, simplicity or other restriction excludes it.
Using (1) for an arbitrary small integer polynomial would require a positive moment representation at all embeddings, with a nontrivial distribution at an expanding embedding.
The result supplies no such representation and makes no deduction for unrestricted nonreal trace spectra.

## Assessment history

### Decision one-coordinate-and-the-scalar-square-exception

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:12 |
| status | proved |
| reason | I accept (1) through (12) and the matrix and measure consequences after R3458 and R3459. Two integral variances force a common finite set at short indices. Simultaneous returns recover the atomic masses in that same set at all the limiting embeddings. The mean square estimate for the remaining measure is uniform in the starting index and therefore applies at the first increase by one tenth. Choosing one index for the embedding average and the maximizing embedding is essential. The double angle comparison leaves the strict difference of one over eight hundred. The connected case then propagates the scalar square, and the norm bound excludes a splitting of that scalar into two totally positive integral terms. I checked the separate compactness, Fejér and Wiener attributions below following the two reviews. They identify classical steps proved here. The original Tao09b HTML could be read online but could not be retained locally. No representation of arbitrary small inputs is assumed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1039 v4](#statement) | An expanding probability measure with algebraically integral moments at all embeddings near the one-sided interval is a point mass. In the symmetric case its square is constant. Connected Hermitian matrices with integral diagonal moments have the stated repeated-eigenvalue exception. |
| argument | [Bounded degrees](#short) | Variance at small powers. |
| argument | [Circle limits](#limit) | Uniformity over embeddings of a fixed auxiliary field. |
| argument | [Point masses](#atoms) | Simultaneous approximation and atomic mass. |
| argument | [Moving intervals](#windows) | Uniform control of the remaining Fourier coefficients. |
| argument | [First increase](#crossing) | Joint choice of index and double angle test. |
| argument | [Operators](#coordinate) | One coordinate, cofactor and propagation. |
| argument | [Positive summands](#split) | Exclusion by the first two moments. |
| argument | [Scope](#limits) | Cost of the norm and exceptional examples. |
| dependency | [C917 v221](Yin_C_G0917_v221.md#spectral) | Integer trace polynomials. |
| dependency | [C1039 v1](Yin_C_G1039_v1.md#means) | Phase estimate and first two moments. |
| dependency | [C1039 v1](Yin_C_G1039_v1.md#rows) | Variance comparison and integral norms. |
| dependency | [C1039 v1](Yin_C_G1039_v1.md#norm) | Embeddings, spectral measures and the complete coefficient norm. |
| dependency | [C1039 v1](Yin_C_G1039_v1.md#statement) | Measure normalization. |
| dependency | [Bin22](../audits/literature/Bin22/Yin_U001.md#bin22-u001) | Finite spectral decomposition. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#bounded-convergence) | Dominated convergence with a bounded integrand on a probability space. |
| support | [C917 v221](Yin_C_G0917_v221.md#operator) | Earlier rational-integer moment result. |
| support | [C1039 v1](Yin_C_G1039_v1.md#field) | Cost of taking a field trace. |
| support | [C1039 v1](Yin_C_G1039_v1.md#deletions) | Conditional scalar-square examples. |
| support | [Tao09b](../audits/literature/Tao09b/readme.md#compact) | Corollary 50 for sequential compactness, attribution only. |
| support | [Tao09](../audits/literature/Tao09/readme.md#fejer) | Exercise 26 for qualitative uniform approximation, attribution only. |
| support | [CEF19](../audits/literature/CEF19/readme.md#wiener) | Theorem 1.1 at atomless measures on the original interval, attribution only. |
| review | [R3458](../audits/reviews/Yin_R_G3458_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3459](../audits/reviews/Yin_R_G3459_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-one-coordinate-and-the-scalar-square-exception)
