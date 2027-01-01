---
author: Yin
---

# Orders of roots of unity from values on intervening arcs

<a id="origin"></a>
## Can deleting entire orbits keep all the maxima large?

I developed this argument on 1 January 2027 UTC for Sheng Yin in the [spatial entry test](../strategies/Yin_S_G0084.md#bounds) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate who developed [C1020 v4](Yin_C_G1020_v4.md#deletion) proposed retaining the first positive angle of a complete Chebyshev grid while reducing its degree by deleting other orbits.
This would require a uniform positive lower bound for the maximum on every interval between consecutive zeros.
I compare the losses from removing divisors of one order with the derivatives at the retained roots.
The prime argument starts from that order and randomizes its prime components in decreasing order.
It also gives a bound for the discriminant without hypotheses on the maxima.

<a id="statement"></a>
## Order, degree and the logarithmic loss

Let \(W\in\mathbb Z[z]\) be monic of degree \(d\ge1\) and have all its roots on the unit circle.
By [Kronecker's criterion](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) its roots are roots of unity.
Write \(M\) for the order of **any** one of these roots.
Use natural logarithms, probability arclength \(\nu\), and \(\log^- t=\max\{0,-\log t\}\) for \(t>0\).
For \(W\) squarefree we have the unconditional inequality
\[
 \boxed{\quad \frac{M}{d}
        \ll 1+\log d-\frac1d\log|\operatorname{disc}W|.\quad}        \tag{1}
\]
The right hand side is at least one before multiplication by the implied constant, by the volume bound for the matrix of powers of the \(d\) distinct roots, each column of norm \(\sqrt d\).
Its squared absolute determinant is the absolute discriminant by [Mat96, Lemma 4 with all multiplicities one](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface).

Now allow arbitrary multiplicities.
Take a nonempty finite set of points of the circle at which \(|W|\ge\delta>0\).
Suppose each intervening open arc contains at most \(k\) roots counting multiplicity, \(k\ge1\).
For a single point take one arc of length \(2\pi\).
With absolute constants we have
\[
 \boxed{\qquad
       \int\log^- |W|\,d\nu\le \log^-\delta+O(k),\qquad
       \frac Md\ll \log^-\delta + k\log(2k).
      \qquad}                                                      \tag{2}
\]
Orders of other roots need not divide \(M\).
In particular no bound on the least common multiple of the orders is assumed.

<a id="applications"></a>
## Consequences for Chebyshev grids and the trace construction

Put \(x=z+z^{-1}\), \(Q^\sharp=z^{\deg Q}Q(x)\) for \(Q\ne0\), and
\[
                  V_N(2\cos t)=\frac{\sin(Nt)}{\sin t}.
\]
Take \(N\ge2\) and let \(Q\) be any monic integral divisor of \(V_N\) of degree \(m\) containing \(2\cos(\pi/N)\) as a root.
Let \(I\) run over the open intervals between consecutive zeros of \(\sin t\,Q(2\cos t)\) on \([0,\pi]\), including the two endpoints among the zeros.
There are absolute \(c,C>0\) such that
\[
                 \min_I\max_{t\in I}|\sin t\,Q(2\cos t)|
                                \le C e^{-c N/(m+1)} .               \tag{3}
\]
Thus the [proposed positive lower bound in C1020 v4](Yin_C_G1020_v4.md#statement) for \(m=o(N)\) is impossible.

For the [Gross and McMullen trace construction](../audits/literature/GM02/readme.md#trace) take an arbitrary monic integral \(B\) of even degree \(b\ge0\), all its roots in \((-2,2)\), and an integer \(a\ge3\).
Put
\[
 \begin{split}
       F(y)&=(4-y^2)(a-y)B(y),\qquad R(y)=F(y)-1,\\
       S(z)&=z^{b+3}R(z+z^{-1}),\qquad W(z)=(1-z^2)^2B^\sharp(z).
 \end{split}                                                       \tag{4}
\]
Suppose \(R\) has \(b+2\) distinct roots in \((-2,2)\).
There is no assumption that \(B\) is a product of complete grids.
Every order \(M\) in \(W\) satisfies \(M\ll (b+2)\log(2a)\), and
\[
               \int\log^+|W|\,d\nu\le\log(a+2)+O(1).               \tag{5}
\]
Here \(\log^+ t=\log\max(1,t)\).
For \(a\le A\) both \(W\) and \(S\) have multiples by a common product of cyclotomic polynomials whose numbers of terms are bounded in terms of \(A\) only.
In fact the total sums of absolute coefficients of the multiples admit such a bound.
Thus when \(S\) is a Salem polynomial with exterior root \(\lambda\le\Lambda\), [C1020 v4, (2)](Yin_C_G1020_v4.md#statement) gives
\[
         |\theta|\gg_\Lambda (2b+6)^{-1}
                  \quad(S(e^{i\theta})=0,\ -\pi\le\theta\le\pi),
             \qquad |S(x_0)|\gg_{\Lambda,x_0}1
                   \quad(0<x_0<1/\Lambda).                          \tag{6}
\]
In this application \(a\) is bounded by \(\Lambda+\Lambda^{-1}\), as is also seen below.
Either a smaller angle scale or loss of the interior lower bound in the [direct cycle test](Yin_C_G1020_v3.md#statement) would therefore require leaving this entire construction.

<a id="primes"></a>
## The loss on the divisors of one order

Write \(\mu_M=\{\alpha:\alpha^M=1\}\) and \(m_\alpha=\operatorname{ord}_\alpha W\), taking zero at missing points.
The multiplicity is constant on every primitive order by [cyclotomic irreducibility](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree).
Denote it at order \(e\mid M\) by \(m(e)\).
Use the absolute [cyclotomic resultant formula](../audits/literature/Lou97/Yin_U001.md#lou97-u001), including index one.
Define
\[
  \mathcal L_M
    =\sum_{\substack{e<f\\ e,f\mid M}}
       (m(e)-m(f))^2\log|\operatorname{Res}(\Phi_e,\Phi_f)| .
\]
Each summand is nonnegative, and if \(f/e\) is a positive power of \(p\) its logarithmic weight is \(\varphi(e)\log p\).
We claim
\[
                         \mathcal L_M\ge c_0(M-d)                  \tag{7}
\]
for an absolute \(c_0>0\).

Choose a uniform member of \(\mu_M\).
Its order is a random divisor of \(M\) with probabilities \(\varphi(e)/M\).
The exponents for different primes are independent by the product formula for \(\varphi\), with distribution
\(\pi_p(i)=\varphi(p^i)/p^{h_p}\) at \(0\le i\le h_p=\operatorname{ord}_p M\).
Start with the divisor \(M\) itself and replace the exponents by these random choices, in decreasing order of primes.
The initial multiplicity is at least one.
The final multiplicity is zero with probability at least \(1-d/M\).
On that event a step changes it.
Write \(q_p\) for the probability of a change at the step for \(p\).
Thus \(\sum_p q_p\ge1-d/M\), also for \(M=1\).

At the step for \(p\), all smaller prime exponents are still maximal and the larger ones have their final distribution.
For each change from \(f\) to \(e\), \(f/e\) is a positive power of \(p\).
The square of the difference of the integer multiplicities is at least one.
The probability of this particular change times
\[
                    \log p\prod_{\substack{q\mid M\\q<p}}
                                          (1-1/q)
\]
is \(\varphi(e)\log p/M\), since \(q\) here runs over primes and the displayed factors restore the probabilities of the smaller maximal exponents.
No divisor pair can occur at two different steps.
The multiplier is bounded below by an absolute positive constant.
This is the lower bound part of [Mertens' product estimate as used in For23](../audits/literature/For23/readme.md#primes) after taking the product over all primes below \(p\).
For clarity we give a direct verification of the required bound.

For \(n\ge2\) the sum of \(\log p\) over \(p\le n\) is \(O(n)\) since every prime in \((2^{j-1},2^j]\) divides \(\binom{2^j}{2^{j-1}}\le 2^{2^j}\).
Also \(\sum_{p\le n}\lfloor n/p\rfloor\log p\le\log n!\le n\log n\).
Thus \(\sum_{p\le n}(\log p)/p\le\log n+O(1)\).
Partial summation with \(1/\log t\) gives
\(\sum_{p\le n}1/p\le\log\log n+O(1)\), since the integral of the main term is \(\int_2^n dt/(t\log t)\) and the bounded error has integrable weight \(1/(t\log^2t)\).
Finally \(-\log(1-1/p)=1/p+O(1/p^2)\).
This proves the assertion about the multiplier.
Summing the contributions yields (7).

<a id="local"></a>
## Contributions at the roots and from outside the chosen group

Let \(W_0\) contain just the roots of \(W\) in \(\mu_M\) with all their multiplicities, and set \(W_1=W/W_0\), \(d_i=\deg W_i\).
Take both factors monic.
For \(m_\alpha>0\) let
\[
             W_{[\alpha]}(z)=W(z)/(z-\alpha)^{m_\alpha},
    \qquad
             S_M=\sum_{\substack{\alpha\in\mu_M\\m_\alpha>0}}
                      m_\alpha\log|W_{[\alpha]}(\alpha)|.
\]
For \(k\ge\max_\alpha m_\alpha\) we have
\[
 S_M=\sum_{\alpha\in\mu_M}m_\alpha^2\log M-\mathcal L_M
                     +\log|\operatorname{Res}(W_0,W_1)|,\qquad
 0\le \log|\operatorname{Res}(W_0,W_1)|\le k d_1\log2 .              \tag{8}
\]
Indeed the product of \(|\alpha-\beta|\) over all \(\beta\in\mu_M\) different from \(\alpha\) is \(M\), by the derivative at \(\alpha\).
Subtract from the resulting sum weighted by \(m_\alpha^2\) the contribution to \(S_M\) internal to \(\mu_M\).
For each unordered pair one obtains \((m_\alpha-m_\beta)^2\log|\alpha-\beta|\).
Grouping by distinct orders gives \(\mathcal L_M\), and the remaining cross contribution is the resultant in (8).

The polynomial \(W_0\) divides \((z^M-1)^k\) over the integers and \(W_1\) is coprime to this power.
All nonvanishing absolute resultants of the monic integral factors are at least one, since the products are nonzero rational algebraic integers by invariance.
Consequently
\[
  \log|\operatorname{Res}(W_0,W_1)|
   \le k\log|\operatorname{Res}(z^M-1,W_1)|
   = k\sum_{W_1(\beta)=0}\log|1-\beta^M|
   \le k d_1\log2 .
\]
In particular
\[
                 \sum_{W_1(\beta)=0}\log^-|1-\beta^M|
                                  \le d_1\log2 .                     \tag{9}
\]
These sums count roots with multiplicities.

For squarefree \(W\) use \(k=1\).
The internal contribution is \(\log|\operatorname{disc}W_0|\) by the root product.
The other discriminant is at most \(d_1^{d_1}\) by the same column volume bound, using one for an empty list.
Expanding the product of all pairwise distances yields
\[
 \log|\operatorname{disc}W|
      \le d_0\log M-\mathcal L_M+d_1\log d+2d_1\log2 .
\]
Thus for \(M\ge d\), putting \(y=M/d\) gives
\[
              \log d-d^{-1}\log|\operatorname{disc}W|
                      \ge c_0(y-1)-\log y-2\log2 .
\]
This proves (1), including \(M<d\) by nonnegativity of the deficit.

<a id="arcs"></a>
## Logarithmic concavity between the samples

Write \(\ell_I\) for the angle length in radians of an open arc between samples, and \(k_I\le k\) for its number of roots with multiplicity.
Divide out every factor from that arc to obtain \(W_I\).
At both endpoints
\[
                \log|W_I|\ge\log\delta-k_I\log\ell_I,
\]
because the chord to any removed root has length at most \(\ell_I\).
Each remaining log factor on the arc is concave as a function of angle, since it is a translate of \(\log|2\sin(t/2)|\) without a zero there or at either endpoint.
The same lower bound therefore holds throughout the arc.
For \(z\) there we get
\[
        \log^-|W(z)|\le
           \log^-\delta+\sum_{\beta\in I}
                          \log\frac{\ell_I}{|z-\beta|},              \tag{10}
\]
where the sum uses roots with multiplicities.
For fixed \(\beta\in I\) the angular integral of that term over \(I\) is \(O(\ell_I)\), since the angular length with \(|z-\beta|<\ell_I e^{-t}\) is at most \(C\ell_I e^{-t}\) for \(t\ge0\), by the chord formula.
Integrating the measures of these level sets and summing the arcs proves the first assertion of (2).

To compare at a root \(\alpha\in I\cap\mu_M\) use \(|\alpha-\beta|\ge 1/M\) at other distinct points of \(\mu_M\).
For \(\beta\notin\mu_M\) the difference of \(M\)-th powers gives
\(M|\alpha-\beta|\ge|1-\beta^M|\).
From the bound for \(W_I\) and restoring all factors in the arc except those at \(\alpha\) we obtain
\[
 \log|W_{[\alpha]}(\alpha)|
   \ge m_\alpha\log M+\log\delta-k_I\log(M\ell_I)
        -\sum_{\substack{\beta\in I\\W_1(\beta)=0}}
                                   \log^- |1-\beta^M| .
\]
After multiplication by \(m_\alpha\), each term in the last sum is used with total weight at most \(k\) in its own arc.
For the lengths, concavity of the logarithm and \(\sum k_I\ell_I\le 2\pi k\) give
\[
          \sum_I k_I\log(1+M\ell_I)
                    \le d\log(1+2\pi k M/d).
\]
Using \(k_I\le k\) and (9) yields
\[
     S_M\ge\sum_{\alpha\in\mu_M}m_\alpha^2\log M
                    -d\log^-\delta-kd\log(1+2\pi k M/d)-kd\log2 .
\]
Combine (7) and (8) to obtain
\[
          c_0(y-1)\le\log^-\delta+k\log(1+2\pi k y)+2k\log2 .
\]
Use \(1+2\pi k y\le(1+2\pi k^2)(1+y/k)\) and
\(\log(1+u)\le c_0 u/2+O_{c_0}(1)\) for \(u\ge0\).
Absorbing \(c_0y/2\) proves the second assertion of (2).

<a id="grid"></a>
## The surviving primitive orbit

The polynomial \(V_N\) is monic integral of degree \(N-1\) by its sine recurrence, with simple zeros \(2\cos(j\pi/N)\) for \(1\le j<N\).
Apply (2) to \((z^2-1)Q^\sharp\) of degree \(2m+2\).
It is squarefree with all roots on the circle, including the point \(e^{i\pi/N}\) of order \(2N\).
On that circle its modulus is \(2|\sin t\,Q(2\cos t)|\).
Choose a maximum in each interval and use also the reflected maxima on the other semicircle.
Between successive samples there is exactly one zero, including across each endpoint of the original semicircle.
Thus with \(L\) denoting the left side of (3),
\[
                       N/(m+1)\ll 1+\log^-(2L).
\]
For a uniform bound when \(N/(m+1)\) is bounded we also need \(L\ll1\).
This follows by retaining \(\log(2L)\), with its sign, in the lower bound for \(\log|W_I|\).
Integrating the restored factors as for (10) gives
\(\int\log|W|\,d\nu\ge\log(2L)-O(1)\) for this polynomial.
The mean is zero by monicity and the [circle root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope).
These two estimates give (3).

<a id="trace"></a>
## Positive intervals for the trace polynomial

For (4) use the [positive interval count](Yin_C_G1020_v4.md#intervals), whose initial argument needs only the indicated real roots of \(B\).
We give the count to specify the samples.
On a component of \(F>0\) in \((-2,2)\) the second derivative of \(\log F\) is strictly negative by the real linear factors.
Thus there are at most two solutions of \(F=1\) on each component.
Each endpoint of \([-2,2]\) is a simple zero of \(F\).
An interior simple zero is incident with exactly one positive component, while an interior multiple zero is incident with at most two.
The total number of incidences is therefore at most \(b+2\).
The assumed root count forces equality, two distinct solutions in every positive component, and every zero of \(F\) in this interval counted as often as its multiplicity.
In particular the multiplicities are at most two and any double root has positive components on both sides.

Choose one solution per positive component and take both of its lifts on the circle as samples.
At such a point \(z\),
\[
                  |W(z)|=(4-x^2)|B(x)|=1/(a-x)\ge1/(a+2).
\]
On each open semicircle, between successive samples there is a double zero or a pair of simple zeros.
Indeed a negative interval between the positive components has a simple zero at each end and no other zero, since every interior zero meets a positive component.
Across each endpoint of the semicircle there is just the double zero of \((1-z^2)^2\) there.
These assertions include \(b=0\).
Now \(W\) is monic integral with all roots on the circle and degree \(2b+4\).
Apply (2) with \(k=2\).
Since \(W\) has log mean zero, the means of its positive and negative logarithms agree.
This proves the order bound and (5).

<a id="completion"></a>
## Bounded numbers of terms in a common multiple

Here is the precise conversion used for (6).
A monic integral polynomial \(W\) with all roots on the circle and
\(\int\log^+|W|\,d\nu\le H\) has an expression
\[
                        W=U/V                                      \tag{11}
\]
where \(U,V\) are monic integral products of cyclotomic polynomials, with coefficient lengths bounded in terms of \(H\).
Here length denotes the sum of absolute coefficients.

First use [the sparse presentation in C904 v284, (2)](Yin_C_G0904_v284.md#statement) over the rationals for \(W,1\).
The joint torus height is exactly the displayed integral by the [integral and finite convention there](Yin_C_G0904_v284.md#statement).
It gives \(W=U_0/V_0\) for nonzero rational Laurent polynomials each of at most \(s=s(H)\) terms.
After common monomial multiplication make these ordinary polynomials.
Comparing torsion orders of vanishing in this equality gives \(W=C_{U_0}/C_{V_0}\), with \(C_Y\) the monic product of the cyclotomic factors with their full multiplicities.
Indeed every zero of \(W\) is torsion and there is no scalar ambiguity for the monic products.

For completeness, [the torsion cosets](Yin_C_G0345_v330.md#cosets) and [multiplicity layers](Yin_C_G0345_v330.md#multiplicity) of C345 v330 give a **quotient of products of binomials** for each \(C_Y\).
Here are the coefficient and field details.
The torsion zeros of any nonzero rational polynomial of at most \(s\) terms form a union of a bounded number of sets \(z^g=\xi\), with bounds depending only on \(s\).
The constants \(\xi\) can be taken to have orders dividing \(p_s=\prod_{p\le s}p\) over primes.
In fact the equations (6) there have right sides in \(\mu_{p_s}\), and taking an integer linear combination of the exponents giving their gcd keeps the right side in this group.
This reasoning applies to any nonempty intersection as well.

The multiplicity is at most \(s-1\).
At each level \(j\le s-1\) take the intersection of the torsion zero sets of the first \(j\) Euler derivatives starting at order zero.
Identically zero derivatives impose no restriction.
Thus the set at that level is a union of boundedly many such cosets.
Inclusion and exclusion represents its indicator as a sum of signed coset indicators with a bounded number of summands.
Summing the levels yields the multiplicity function.
Average this representation over the automorphisms of \(\mathbb Q(\mu_{p_s})\) acting on the right sides, since the original multiplicities are rationally invariant.
One may lift each such automorphism to a cyclotomic field containing all the finitely many roots involved, by [cyclotomic irreducibility](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree), since sending a primitive root to any primitive root of the same order then gives an automorphism.
Equivalently lift a unit modulo \(p_s\) to a unit modulo a common multiple by prescribing residue one at each additional prime.
The resulting average of the indicator of \(z^g=\xi\) is \(1/\varphi(h)\) times the indicator that \(z^g\) has order \(h\), where \(h\mid p_s\) is the order of \(\xi\).
This last indicator is a bounded signed sum of indicators of \(z^{g j}=1\), \(j\mid h\), by inclusion and exclusion over the primes dividing \(h\).
Collect equal exponents, obtaining a representation by \(\sum_m c_m{\bf1}_{z^m=1}\) with rational coefficients and \(\sum_m|c_m|\) bounded in terms of \(s\).
All \(c_m\) are integers.
Indeed descending through the finitely many indices, evaluation at a primitive \(m\)-th root gives the integer multiplicity as \(c_m\) plus the already treated coefficients at strict multiples of \(m\).
Consequently \(C_Y=\prod_m(z^m-1)^{c_m}\) by monicity, giving (11) upon collecting the positive and negative powers for the ratio.
Each binomial has coefficient length two and lengths are submultiplicative by convolution.
This argument uses the complete torsion parts and does not assume a sparse representation of a chosen subproduct of them.

For \(W\) in (4), use (11) at the bound (5).
Then \(W V=U\) and
\[
                 S V=(z^2-a z+1)U-z^{b+3}V
\]
since \(4-x^2=-(z-z^{-1})^2\).
Both lengths are bounded for bounded \(a\).
If \(S\) is Salem with \(1<\lambda\le\Lambda\), the trace \(\lambda+\lambda^{-1}\) is greater than \(a\).
Indeed \(F(a)=0\), \(F(a+1)>1\) and the compact roots leave only one further root.
Thus \(a<\Lambda+\Lambda^{-1}\), and the multiple \(S V\) satisfies the hypotheses of [C1020 v4, (1) and (2)](Yin_C_G1020_v4.md#statement) with exponent one.
This proves (6).

The estimates preclude the selective deletion test and its extension (4) as a way to violate the two spectral necessities.
They give no presentation of an arbitrary Salem polynomial by (4) and no upper bound for the spatial entries of its integral isometry.

## Assessment history

### Decision orders-and-maxima

| Field | Value |
| --- | --- |
| date | 2027-01-01T02:43 |
| status | proved |
| reason | I accept (1) through (11) after R3138 and R3139. The prime steps pay for a missing final order, and (9) pays for a close neighbor even if its order does not divide the one under test. The squarefree deletion hypothesis of v4 cannot hold. For a varying trace polynomial the incidence count bounds the complete torsion contribution and the binomial representation preserves all multiplicities. This settles the two stated spectral tests on that construction only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1020 v5](#statement) | An order estimate from a squarefree discriminant or from samples on arcs with bounded zero counts. |
| argument | [Grid and trace consequences](#applications) | The exponential estimate and the full trace construction with the actual compact root count. |
| argument | [Prime steps](#primes) | The lower bound for changes of multiplicity on the divisors of one order. |
| argument | [Resultants](#local) | The contributions at the roots and from outside the group. |
| argument | [Arc estimate](#arcs) | The two sided endpoint test and the weighted sum of losses. |
| argument | [Deleted orbits](#grid) | The exponential bound including the range where the degree ratio stays bounded. |
| argument | [Trace roots](#trace) | The positive intervals and the samples on both semicircles. |
| argument | [Cyclotomic factors](#completion) | The exact quotient of products of binomials and the bounded term multiple. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker’s criterion for the integral polynomials. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Irreducibility and the Galois action on a primitive orbit. |
| dependency | [Lou97](../audits/literature/Lou97/Yin_U001.md#lou97-u001) | The absolute cyclotomic resultant including index one. |
| dependency | [Mat96](../audits/literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | The determinant of powers for distinct roots. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The formula at unit roots and its boundary convention. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | The sparse presentation over the rational numbers. |
| dependency | [C345 v330](Yin_C_G0345_v330.md#cosets) | The exact torsion zero patterns with their phase orders. |
| dependency | [C345 v330](Yin_C_G0345_v330.md#multiplicity) | All layers of roots with multiplicity. |
| dependency | [C1020 v4](Yin_C_G1020_v4.md#statement) | The conditional grid test and the two spectral estimates for bounded term multiples. |
| dependency | [C1020 v4](Yin_C_G1020_v4.md#intervals) | The original positive interval argument extended to arbitrary trace factors. |
| support | [C1020 v3](Yin_C_G1020_v3.md#statement) | The actual input test with a direct negative cycle. |
| support | [C1020 v4](Yin_C_G1020_v4.md#deletion) | The proposed angle construction. |
| support | [For23](../audits/literature/For23/readme.md#primes) | The comparison for the elementary prime product bound. |
| support | [GM02](../audits/literature/GM02/readme.md#trace) | The source construction and its dependence on the parameter. |
| review | [R3138](../audits/reviews/Yin_R_G3138_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3139](../audits/reviews/Yin_R_G3139_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-orders-and-maxima)
