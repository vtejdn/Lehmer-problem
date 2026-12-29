---
author: Yin
---

# Derivatives of rational functions with cyclotomic poles at a point of the unit circle

<a id="origin"></a>
## Which phases require a separate test?

In draft D117 I investigated the [repeated zero construction](../strategies/Yin_S_G0049.md#poles) for Sheng Yin on 29 December 2026 UTC as a research delegate under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [arithmetic progression argument](Yin_C_G0963_v4.md#progression) motivates studying the terms on one edge of a Newton polygon.
Several parallel vectors can contribute to the same edge.
The argument below gives a bound for the number of derivatives needed on that edge when the point in question lies on the unit circle.
Only the reduced frequencies of the parallel vectors enter the logarithm in the bound.

<a id="jets"></a>
## A bound for the number of Laurent coefficients

Let \(m\ge1\), let \(1\le n_1<\cdots<n_m\le N\) be integers and let \(\theta\) be real.
Take \(p\ge0\) distinct nonzero complex numbers \(\lambda_1,\ldots,\lambda_p\), with no size restriction.
Consider the \(m+p\) functions
\[
        \cot\big(\pi n_i(y+\theta)\big),\qquad \exp(\lambda_j y).
\]
Write \(H_0\ge1\) for any integer such that every interval of \(H_0\) consecutive integers contains an integer divisible by none of any prescribed set of at most \(m\) primes.
The [elementary sieve below](#sieve) permits \(H_0=(2m)^{3000}\).
Put
\[
 \begin{aligned}
 H&=16H_0,\qquad D=3Hm(p+1),\qquad B=100(D+1)(N+1),\\
 \nu&=100(D+1)\lceil\log_2 B\rceil,\qquad L=\nu+D+p.
 \end{aligned}
\]
The matrix of Laurent coefficients at zero with rows \(1,\ldots,L\) and these functions as columns has rank \(m+p\) over \(\mathbb C\).
In particular, one may discard both the residue and the constant term even when several functions have poles at zero.
One can first divide all the \(n_i\) by their greatest common divisor \(g\), replacing \(y,\theta,\lambda_j\) by \(gy,g\theta,\lambda_j/g\), respectively.

For \(\chi=\exp(2\pi i\theta)\) and \(z=\chi\exp(2\pi i y)\), put \(W_n(z)=(z^n+1)/(z^n-1)\).
The identities
\[
 W_n(z)=-i\cot\big(\pi n(y+\theta)\big),\qquad
 (z^n-1)/(z^n+1)=2W_{2n}(z)-W_n(z)
\]
give the same conclusion for \(r\) signed functions \((z^{a_i}-\epsilon_i)/(z^{a_i}+\epsilon_i)\) and the \(p\) exponentials, with \(a_i\) distinct positive integers and \(\epsilon_i=\pm1\).
Use the union of the frequencies after this substitution, so \(m\le2r\).
The substitution is injective on the coefficients, since the least \(a_i\) with nonzero coefficient contributes at that frequency and cannot be canceled.

### A pole with a large total residue

Suppose a linear combination has all the indicated coefficients zero.
Write \(a_i\) for the residue contributed by its \(i\)-th cotangent at each of the poles \(k/n_i-\theta\), \(k\in\mathbb Z\).
If these residues all vanish, the first \(p\) rows give an invertible Vandermonde matrix times a nonsingular diagonal matrix for the remaining columns.
Otherwise put
\[
        A=\max_i |a_i|n_i^\nu>0,\qquad b_i=\sum_{j:n_i\mid n_j}a_j .
\]
Then \(\max_i |b_i|n_i^\nu\ge 2^{-m} A\).
Indeed, solving for \(a_i\) in decreasing order of \(i\) gives
\[
 |a_i|n_i^\nu\le |b_i|n_i^\nu+\sum_{j>i}|a_j|n_j^\nu .
\]
Induction bounds the left side by \(2^{m-i}\max_j |b_j|n_j^\nu\).

Choose \(i\) attaining the weighted maximum for \(b_i\).
For each \(j\) with \(n_i\nmid n_j\) select one prime divisor of \(n_i/\gcd(n_i,n_j)\).
Choose an integer \(k\) avoiding all these primes and satisfying \(H_0\le k-n_i\theta<2H_0\).
At \(r_* = k/n_i-\theta\) the total residue is exactly \(b_i\), since a column \(j\) contributes if and only if \(n_i/\gcd(n_i,n_j)\mid k\).
In particular,
\[
                 |b_i|\, |r_*|^{-\nu}\ge 2^{-m} A(2H_0)^{-\nu}.             \tag{1}
\]

### A test that isolates this pole

Write \(P(v)=\sum_{d=0}^p P_d v^d\) for a nonzero multiple of \(\prod_j(v-\lambda_j)\) normalized by \(\max_d |P_d|=1\).
Fix \(d_0\) with \(|P_{d_0}|=1\).
Applying \(P(\partial_y)\) removes all the exponentials.
For \(j\ge1\), the Laurent coefficient of order \(j\) of each weighted cotangent equals
\[
                   -\sum_{r=k/n_i-\theta\ne0} a_i\, r^{-j-1}.
\]
Indeed integrate that weighted cotangent times \(y^{-j-1}\) on expanding squares centered at \(-\theta\) of half side \((K+1/2)/n_i\), with \(K\) a positive integer.
The cotangent is uniformly bounded there by its exponential formula and the integrals tend to zero.
The residue at zero is the desired coefficient, including when the cotangent itself has a pole there.
For this contour identity one may remove disjoint small axis-parallel squares around the finitely many singularities.
On the remaining rectangles the integral around the boundary is zero by integration of the Cauchy–Riemann equations in the two coordinates.
On a small square the Laurent terms have primitives except for the power \(-1\), whose integral is \(2\pi i\) by the change of argument on one circuit.
All sums over the other poles converge absolutely.

Take the set \(\mathcal R\) of all distinct nonzero poles \(r=k/n_i-\theta\) with \(|r|\le H/n_i\) for at least one contributing index \(i\).
Its size is at most \(3Hm\).
Set \(X_*=1/r_*\), and define
\[
 V(X)=\prod_{r\in\mathcal R\setminus\{r_*\}}
             \left(\frac{X-1/r}{X_*-1/r}\right)^{p+1}.
\]
Let \(Q\) be \(V\) times the Taylor polynomial through degree \(p\) at \(X_*\) of
\[
           \left(\frac{X_*}{X}\right)^\nu
           \frac{(1/X-r_*)^{d_0}}{V(X)}.
\]
Then \(\deg Q\le D\).
The function \(F(r)=r^{-\nu}Q(1/r)\) vanishes through order \(p\) at every point of \(\mathcal R\setminus\{r_*\}\), and at the selected point
\[
          F(r)=r_*^{-\nu}(r-r_*)^{d_0}+O((r-r_*)^{p+1}).
\]
For each \(0\le l\le D\), the coefficient of order \(\nu-1+l\) after applying \(P(\partial_y)\) is zero by the assumed vanishing, since \(\nu-1+l+p\le L\).
Multiplying by the coefficient of \(X^l\) in \(Q\) and summing gives
\[
   0=\sum_i a_i\sum_{r=k/n_i-\theta\ne0} P(-\partial_r)F(r).                 \tag{2}
\]
Here the derivative identity follows by differentiating \(r^{-\nu-l}\), which gives the same rising factorial as extracting the indicated coefficient after differentiation in \(y\).
The part of (2) from \(\mathcal R\) has modulus \(d_0! |b_i| |r_*|^{-\nu}\) with \(i\) as in (1).

### Bounding the remaining poles

Write \(\ell\) for the sum of absolute coefficients of a polynomial.
For distinct \(r,r_*\) in \(\mathcal R\), the inequality \(|r-r_*|\ge N^{-2}\) gives \(|X_*-1/r|^{-1}\le N^2H^2\le B^4\).
Also \(|X_*|\le N\) and \(|X_*|^{-1}\le H\).
Each linear factor in \(V\) is \(1+(X-X_*)/(X_*-1/r)\) and has length at most \(B^6\), even if \(r\) is arbitrarily close to zero.
Thus \(\ell(V)\le B^{6D}\).

For the Taylor polynomial write \(Z=X-X_*\).
The function being truncated equals
\[
 (-Z)^{d_0}X_*^{-2d_0}(1+Z/X_*)^{-\nu-d_0}
 \prod_{r\in\mathcal R\setminus\{r_*\}}(1+Z/(X_*-1/r))^{-p-1}.
\]
In the inverse linear factors there are at most \(\nu+p+D\) factors counted with multiplicity, each with slope of modulus at most \(B^4\).
The coefficient of degree \(l\le p\) in their product has modulus at most \((\nu+2p+D)^l B^{4l}\) by expanding geometric series.
Since \(\nu\le B^2\), this is at most \(B^{7l}\).
Including the prefactor, adding the \(p+1\) terms and using \(\ell((X-X_*)^l)\le B^l\) gives \(\ell(Q)\le B^{20D}\).

Outside \(\mathcal R\) one has \(|1/r|\le N\).
Termwise differentiation gives
\[
  |P(-\partial_r)F(r)|\le
      |r|^{-\nu}\ell(Q)(p+1)(\nu+D+p)^p N^{D+p}
          \le B^{26D}|r|^{-\nu}.
\]
For each \(i\), comparison with the integral of \(t^{-\nu}\) on \([H,\infty)\) shows
\[
       \sum_{|k-n_i\theta|>H}|k/n_i-\theta|^{-\nu}
               \le 4 n_i^\nu H^{1-\nu}.
\]
The part of (2) outside \(\mathcal R\) is therefore at most \(4mH B^{26D} A H^{-\nu}\) in modulus.
This is strictly smaller than (1), since \(H/(2H_0)=8\) and \(2^m 4mH B^{26D}<8^\nu\).
This contradiction proves the rank assertion.

<a id="sieve"></a>
## An elementary choice of the interval length

The following deliberately coarse estimate uses the [Brun–Hooley method of separate truncations](../audits/literature/For23/readme.md#sieve).
Put \(M=2m\), let \(b\) be least with \(2^b\ge64\log_2 M\) and put \(x=2^{2^b}\).
Then \(M^{64}\le x<M^{128}\) and \(b\le7\log_2 M\).
We count survivors in an interval of \(M^{3000}\) consecutive integers.
First exclude 2 and the prescribed odd primes through \(x\).
Split these odd primes into groups
\[
       2^{2^{b-j-1}}<q\le 2^{2^{b-j}},\qquad 0\le j<b.
\]
Each group has reciprocal sum at most 2.
Indeed the primes in \((2^k,2^{k+1}]\) divide \(\binom{2^{k+1}}{2^k}\le2^{2^{k+1}}\), so their reciprocal sum is at most \(2/k\).
Summing this for \(a\le k<2a\) gives the claimed bound.

Let \(I_j\) be the indicator of avoiding all primes in group \(j\).
Truncating its inclusion–exclusion expansion at the even degree \(t_j=8+2j\) gives an upper bound \(U_j\), and subtracting the sum \(E_j\) of the intersections of size \(t_j+1\) gives a lower bound.
These inequalities follow from the alternating partial sums of binomial coefficients for the number of primes dividing the given integer.
As \(0\le I_j\le U_j\) and \(U_j-I_j\le E_j\), the product of the \(I_j\) is at least
\[
                  \prod_j U_j-\sum_j E_j\prod_{l\ne j}U_l .              \tag{3}
\]
Multiply (3) by the oddness indicator.
Every term now counts multiples of a squarefree integer at most
\[
       2x^{\sum_{j\ge0}(9+2j)2^{-j}}=2x^{22}.
\]
All these integers are distinct, since a term in the sum uses exactly one group above its truncation.
Replacing the count of multiples of each \(d\) by the length of the interval divided by \(d\) costs at most \(2x^{22}\) in total.

In the resulting densities the groups multiply independently by coprimality.
For each group the density corresponding to \(U_j\) is at least \(\prod_q(1-1/q)\ge e^{-4}\), using the reciprocal sum bound and \(\log(1-1/q)\ge-2/q\).
The density of \(E_j\) is at most \(2^{t_j+1}/(t_j+1)!\).
The sum of their ratios to the upper densities is bounded by
\[
        e^4\sum_{j\ge0}\frac{2^{9+2j}}{(9+2j)!}<\tfrac12 ,
\]
since consecutive terms decrease by a factor at most \(4/110\).
Thus (3) with the oddness indicator has density at least \(e^{-4b}/4\ge M^{-43}\).
The remaining prescribed primes exclude at most \(m(M^{3000}/x+1)\) integers.
Since \(M\ge2\), the lower bound \(M^{2957}-2M^{2816}-m(M^{2936}+1)\) is positive.
This proves the stated choice of \(H_0\).

<a id="edges"></a>
## Consequences for two variables

Take vectors \(w_i\in\mathbb Z^2\), \(1\le i\le s\), and \((g,a)\in\mathbb Z^2\) such that the integers \(n_i=(g,a)\cdot w_i\) are positive and distinct.
Set
\[
 Z=(X,Y),\quad M_i=Z^{w_i},\quad T_i=\frac{M_i-\epsilon_i}{M_i+\epsilon_i},
 \qquad \Delta=gX\partial_X+aY\partial_Y,\qquad \epsilon_i=\pm1 .
\]
Consider a nonunit irreducible Laurent polynomial \(Q\) over \(\mathbb C\) dividing none of the denominators.
Suppose the terms of \(Q\) minimizing some primitive integral linear functional on the exponents contain at least two monomials.
Complete the functional to unimodular coordinates \(U,T\) so it gives the \(U\)-exponent.
After multiplication by a unit the polynomial \(Q\) has least \(U\)-exponent zero.
Assume its coefficient at \(U^0\) has a root \(\chi\) on the unit circle.

Orient each vector with nonzero first coordinate in this basis so the first coordinate becomes positive.
Inverting a monomial merely changes the sign of its \(T_i\).
Call the \(r\) vectors with zero first coordinate parallel and put \(p=s-r\).
When \(r>0\), invert \(T\) if necessary so that the parallel monomials are \(T^{a_i}\) with distinct positive integers \(a_i\), and write \(\Delta T=cT\) with \(c>0\).
This is possible since \(ca_i=n_i>0\) for the parallel indices.
Use the [bound \(L\)](#jets) for the signed functions of these exponents, after removing any common divisor.

Then some minor of order \(s\) of
\[
             \big(\Delta^j T_i\big)_{1\le j\le L+1,\ 1\le i\le s}
\]
is nonzero modulo \(Q\), with the entries viewed in the fraction field modulo \(Q\).
For \(r=0\) it suffices to take the first \(s\) rows.
Indeed, for each oriented nonparallel vector write \(M_i=U^{d_i}T^{b_i}\) and \(\Delta M_i=\lambda_i M_i\) with \(\lambda_i=\pm n_i\).
Division by \(M_i\) makes that column regular at \(U=0,T=\chi\), with values \(2\lambda_i^j/\epsilon_i\).
This proves the assertion for \(r=0\) by the Vandermonde determinant.
When \(r>0\), set \(T=\chi e^{2\pi i y}\) locally and multiply row \(j\) by \((2\pi i/c)^j/j!\).
At \(U=0\) the resulting nonparallel columns at the specified point are nonzero constants times the positive Taylor coefficients of \(\exp(2\pi i\lambda_i y/c)\).
The parallel columns are the divided derivatives of the signed functions.
If all are regular there, the rank assertion proves the result.

If some parallel columns have poles, take invertible constant column combinations among the parallel functions so that exactly one has a pole.
All their poles are simple before taking derivatives.
For the remaining \(s-1\) columns the first \(L\) rows at the point have rank \(s-1\) by the same Laurent coefficient assertion.
Multiply the polar column by \((T-\chi)^{L+2}\).
The column now extends regularly to the point and has only its last entry nonzero there, by differentiating a simple pole \(L+1\) times.
Thus an order \(s\) minor after these changes is regular and nonzero there.
All changes are invertible modulo \(Q\), since \(Q\) divides none of the original denominators and \(T-\chi\) divides a polar denominator.
The changed minor cannot vanish modulo \(Q\), as a regular function divisible by \(Q\) must vanish at the point.
More explicitly, after cancellation its denominator is nonzero at the point, so divisibility would force its numerator to vanish there.

### A single determinant

For comparison set \(W=\det(\Delta^j T_i)_{1\le j,i\le s}\) and clear each column by \((M_i+\epsilon_i)^{s+1}\) to form a Laurent polynomial \(W_0\).
After orienting as above, this changes \(W_0\) only by a Laurent unit.
The least \(U\)-coefficient after division by the oriented nonparallel monomials is, up to a nonzero constant and a power of \(T\), the Wronskian in rows \(1,\ldots,s\) of the parallel functions and the nonparallel exponentials, multiplied by all the parallel clearing factors.
Here one uses \(T=\chi e^{2\pi i y}\) for the parallel functions and divides each nonparallel exponential column by its exponential, a local unit.
The row multipliers above are constants.
The order of this coefficient at \(\chi\) is at most
\[
                         sL-\frac{s(s+1)}2+r(s+1).                      \tag{4}
\]
In fact, discard the constant terms of the functions and perform constant column elimination on the Laurent coefficients, starting with exponent \(-1\).
The rank assertion gives distinct leading exponents \(e_i\in\{-1,1,\ldots,L\}\) for a new basis.
The determinant of their derivatives in rows \(1,\ldots,s\) has order \(\sum_i e_i-s(s+1)/2\).
The leading coefficient is nonzero, since removing \(e_i\) from each falling factorial column leaves monic polynomial degrees \(0,\ldots,s-1\) and thus a Vandermonde determinant.
The parallel denominators add order at most \(r(s+1)\), proving (4) and nonvanishing of the least coefficient.
Since least coefficients multiply, (4) bounds the multiplicity of \(Q\) in \(W_0\) when \(r>0\).
For \(r=0\) the least coefficient is a monomial, so \(Q\) cannot divide \(W_0\).

Without a unit circle condition the number of monomials alone gives the bound \(s^s-1\) for the multiplicity of any nonunit irreducible factor of \(W_0\).
Indeed each cleared column is \(M_i\) times a polynomial of degree at most \(s-1\) in \(M_i\), by repeated application of \(M_i\partial_{M_i}\).
The determinant is nonzero by taking a generic integral functional with no parallel vectors.
Restrict all monomials to one parameter by \(X=t^u,Y=t^v\), choosing \(u,v\) to separate all the exponents in \(W_0\) and in the proposed factor.
The latter has a nonzero root, and a Laurent polynomial with at most \(s^s\) terms has order at most \(s^s-1\) at that root by the Vandermonde matrix of logarithmic derivatives.

The polynomial bound in (4) still depends on \(\log(2N)\).
This dependence comes from separating nearby poles in \(V\), even though poles with exactly equal positions have already been combined.
The argument leaves open a bound polynomial in \(s\) alone for unrestricted parallel frequencies.

## Assessment history

### Decision unit-circle-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:35 |
| status | proved |
| reason | I accept the rank estimates after independent review of the interpolation, explicit sieve and edge argument. The bound on the unit circle still includes the logarithm of the largest reduced parallel frequency. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Question](#origin) | Boundary phases on an edge, including the case of poles. |
| statement | [Derivative ranks](#jets) | The Laurent coefficient rank with arbitrary nonzero distinct exponential rates, the signed case and the consequences for the lifted determinants. |
| argument | [Pole separation](#jets) | Triangular inversion, the chosen residue, contour integration, interpolation and the tail bound. |
| argument | [Sieve](#sieve) | An elementary interval length valid for all the prescribed sets of primes. |
| argument | [Edges](#edges) | Regular and polar columns, rank after reduction, the first determinant and the unrestricted bound from the term count. |
| support | [Progressions](Yin_C_G0963_v4.md#progression) | Earlier least coefficient analysis only. |
| support | [Brun and Hooley](../audits/literature/For23/readme.md#sieve) | Method of separate truncations, with all estimates here proved directly. |
| review | [R2546](../audits/reviews/Yin_R_G2546_v1.md#finding) | Isolated independent review including the discarded Laurent coefficients, unrestricted exponential rates, exact pole case and all constants in the sieve. |

## Current assessment

[Selected decision](#decision-unit-circle-coefficients)
